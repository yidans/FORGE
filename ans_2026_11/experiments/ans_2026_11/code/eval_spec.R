#!/usr/bin/env Rscript
# One complete evaluation of one ERGM specification:
#   fit (exact MPLE for dyad-independent models, otherwise SA with warm restarts)
#   -> convergence diagnostic -> MPLE pseudo-BIC -> density check -> simulation GOF.
# Everything is written to OUT_DIR/result.json; the file is rewritten after every
# stage so that a wall-clock kill still leaves a record of the stage reached.
# No fitted object is saved (disk), only per-bin GOF summaries and raw simulated bins.

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 2L) stop("Usage: eval_spec.R INPUT_JSON OUT_DIR")
input_path <- args[[1L]]
out_dir <- args[[2L]]
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

suppressPackageStartupMessages({
  library(ergm)
  library(network)
  library(jsonlite)
})

inp <- fromJSON(input_path, simplifyVector = FALSE)
result_path <- file.path(out_dir, "result.json")
t_start <- Sys.time()
elapsed <- function(since = t_start) as.numeric(difftime(Sys.time(), since, units = "secs"))

warnings_seen <- character()
last_error <- NULL
cap <- function(expr) {
  last_error <<- NULL
  tryCatch(
    withCallingHandlers(
      expr,
      warning = function(w) {
        warnings_seen <<- c(warnings_seen, conditionMessage(w))
        invokeRestart("muffleWarning")
      },
      message = function(m) invokeRestart("muffleMessage")
    ),
    error = function(e) {
      last_error <<- conditionMessage(e)
      NULL
    }
  )
}

num_list <- function(x) {
  if (is.null(x) || !length(x)) return(setNames(list(), character()))
  as.list(setNames(as.numeric(x), names(x)))
}

res <- list(
  schema = "ans-eval-1",
  terms = inp$terms,
  stage = "start",
  fit = NULL,
  pbic = NULL,
  likelihood = NULL,
  density = NULL,
  gof = list(),
  timing = list(),
  warnings = list(),
  error = NULL,
  ergm_version = as.character(packageVersion("ergm"))
)
write_res <- function() {
  res$warnings <<- as.list(unique(warnings_seen))
  res$timing$total <<- elapsed()
  tmp <- paste0(result_path, ".tmp")
  write_json(res, tmp, auto_unbox = TRUE, null = "null", na = "null", digits = NA, pretty = FALSE)
  file.rename(tmp, result_path)
}
finish <- function(stage, error = NULL) {
  res$stage <<- stage
  res$error <<- error
  write_res()
  quit(status = 0L)
}

# ---------------------------------------------------------------- setup
net <- readRDS(inp$network_rds)
terms <- unlist(inp$terms, use.names = FALSE)
env <- new.env(parent = globalenv())
env$net <- net
form <- as.formula(paste("net ~", paste(terms, collapse = " + ")), env = env)

observed <- cap(summary(form))
if (is.null(observed)) finish("init_error", last_error)
n_par <- length(observed)
dyad_indep <- isTRUE(cap(is.dyad.independent(form)))

# ---------------------------------------------------------------- density-runaway guard
# Active only when the input carries `density_guard` (evaluation version S_eval-L); otherwise nothing
# below changes.  Threshold = ergm's own default for MCMLE (control.ergm: MCMLE.density.guard = exp(3),
# MCMLE.density.guard.min = 10000): a chain whose edge count passes max(min_edges, factor * observed edges)
# is treated as having run away.  ergm applies this guard in MCMLE but not in stochastic approximation.
guard <- inp$density_guard
guard_on <- !is.null(guard)
guard_edges <- if (guard_on) max(as.numeric(guard$min_edges), ceiling(as.numeric(guard$factor) * network.edgecount(net))) else Inf
res$density_guard <- if (guard_on) list(max_edges = guard_edges, probes = list()) else NULL
# Run the chain SA phase 1 is about to run (from the observed network, at the SA starting value, for
# burn-in + phase1_n * interval proposals) in chunks, and stop as soon as the edge count passes the guard.
runaway_probe <- function(theta, steps, seed, label, chunks = 16L) {
  t_p <- Sys.time()
  cur <- net; per <- ceiling(steps / chunks); path <- numeric(); hit <- FALSE; err <- NULL
  for (i in seq_len(chunks)) {
    nxt <- cap(simulate(form, coef = theta, nsim = 1L, basis = cur, output = "network", seed = as.integer(seed) + i,
                        control = control.simulate.formula(MCMC.burnin = as.integer(per), MCMC.interval = 1L,
                                                           MCMC.maxedges = guard_edges)))
    if (is.null(nxt)) { hit <- TRUE; err <- last_error; break }   # ergm stops the chain once the guard is passed
    cur <- nxt
    path <- c(path, network.edgecount(cur))
    if (network.edgecount(cur) > guard_edges) { hit <- TRUE; break }
  }
  rec <- list(at = label, runaway = hit, steps_per_chunk = per, chunks_completed = length(path),
              edge_path = as.list(path), error = err, seconds = elapsed(t_p))
  res$density_guard$probes[[length(res$density_guard$probes) + 1L]] <<- rec
  hit
}
# ergm draws the SA starting value itself (an MPLE from a random case-control sample of dyads), so the value
# is only known inside the call.  The hook below runs at entry of ergm's SA routine, probes the chain from the
# actual starting value, leaves the random-number stream exactly as it found it, and aborts the attempt if
# the chain runs away.  Attempts that do not trigger it are numerically identical to attempts without it.
probe_ctx <- NULL
.forge_sa_start_hook <- function(theta) {
  if (!guard_on || is.null(probe_ctx) || !length(theta) || !all(is.finite(theta))) return(invisible())
  had <- exists(".Random.seed", envir = globalenv())
  old <- if (had) get(".Random.seed", envir = globalenv()) else NULL
  hit <- runaway_probe(theta, probe_ctx$steps, probe_ctx$seed, probe_ctx$label)
  if (had) assign(".Random.seed", old, envir = globalenv())
  if (hit) stop("FORGE_DENSITY_RUNAWAY: simulated edge count passed the density guard at the SA starting value")
  invisible()
}
if (guard_on) suppressMessages(trace("ergm.stocapprox", tracer = quote(.forge_sa_start_hook(init)),
                                     where = asNamespace("ergm"), print = FALSE))

# ---------------------------------------------------------------- fit
t_fit <- Sys.time()
sa <- inp$sa
thr <- as.numeric(sa$convergence_t_ratio_threshold)
fit <- NULL
fit_info <- list(
  estimator = NULL, dyad_independent = dyad_indep, n_parameters = n_par,
  sa_runs = list(), max_abs_t = NULL, converged = FALSE
)

t_ratios <- function(f) {
  if (is.null(f$sample) || !length(f$sample)) return(NULL)
  m <- tryCatch(do.call(rbind, lapply(f$sample, as.matrix)), error = function(e) NULL)
  if (is.null(m) || !nrow(m)) return(NULL)
  s <- apply(m, 2L, sd)
  colMeans(m) / s
}
coef_ok <- function(f) {
  if (is.null(f) || !inherits(f, "ergm") || isTRUE(f$failure)) return(FALSE)
  co <- tryCatch(coef(f), error = function(e) numeric())
  length(co) > 0L && all(is.finite(co))
}

if (dyad_indep) {
  fit_info$estimator <- "MPLE (exact MLE; dyad-independent)"
  fit <- cap(ergm(form, estimate = "MLE", eval.loglik = FALSE,
                  control = control.ergm(seed = as.integer(inp$fit_seed)), verbose = FALSE))
  if (!coef_ok(fit)) {
    res$fit <- fit_info
    res$timing$fit <- elapsed(t_fit)
    finish("fit_failed", if (is.null(last_error)) "non-finite or missing coefficients" else last_error)
  }
  fit_info$converged <- TRUE
} else {
  fit_info$estimator <- "Stochastic approximation"
  init <- NULL
  best_t <- Inf
  gain <- as.numeric(sa$initial_gain)
  phase1_n <- max(as.integer(sa$phase1_n_minimum),
                  as.integer(sa$phase1_n_intercept) + as.integer(sa$phase1_n_per_parameter) * n_par)
  for (run in seq_len(1L + as.integer(sa$max_restarts))) {
    probe_ctx <- list(steps = as.numeric(sa$burnin) + phase1_n * as.numeric(sa$interval),
                      seed = as.integer(inp$fit_seed) + 7000L + 100L * run, label = paste0("sa_start_run", run))
    ctrl <- control.ergm(
      main.method = "Stochastic-Approximation",
      seed = as.integer(inp$fit_seed) + run - 1L,
      init = init,
      SA.phase1_n = max(as.integer(sa$phase1_n_minimum),
                        as.integer(sa$phase1_n_intercept) + as.integer(sa$phase1_n_per_parameter) * n_par),
      SA.initial_gain = gain,
      SA.nsubphases = as.integer(sa$nsubphases),
      SA.min_iterations = as.integer(sa$min_iterations_intercept) + n_par,
      SA.max_iterations = as.integer(sa$max_iterations_intercept) + n_par,
      SA.phase3_n = as.integer(sa$phase3_n),
      SA.interval = as.integer(sa$interval),
      SA.burnin = as.integer(sa$burnin),
      SA.samplesize = as.integer(sa$samplesize)
    )
    t_run <- Sys.time()
    f <- cap(ergm(form, estimate = "MLE", eval.loglik = FALSE, control = ctrl, verbose = FALSE))
    run_rec <- list(run = run, gain = gain, seconds = elapsed(t_run), ok = coef_ok(f),
                    max_abs_t = NULL, error = last_error)
    if (!coef_ok(f)) {
      fit_info$sa_runs[[length(fit_info$sa_runs) + 1L]] <- run_rec
      if (guard_on && is.null(fit) && !is.null(last_error) && grepl("^FORGE_DENSITY_RUNAWAY", last_error)) {
        res$fit <- fit_info          # no earlier attempt to fall back on
        res$timing$fit <- elapsed(t_fit)
        finish("density_runaway", last_error)
      }
      break                          # any failed attempt ends the loop; the best earlier attempt is kept
    }
    tr <- t_ratios(f)
    finite_t <- if (is.null(tr)) numeric() else tr[is.finite(tr)]
    mt <- if (length(finite_t)) max(abs(finite_t)) else NA_real_
    run_rec$max_abs_t <- if (is.finite(mt)) mt else NULL
    fit_info$sa_runs[[length(fit_info$sa_runs) + 1L]] <- run_rec
    if (is.null(fit) || (is.finite(mt) && mt < best_t)) {
      fit <- f
      best_t <- if (is.finite(mt)) mt else best_t
      fit_info$t_ratios <- num_list(tr)
    }
    if (is.finite(mt) && mt <= thr) break
    init <- coef(f)
    gain <- gain / 2
  }
  if (is.null(fit)) {
    res$fit <- fit_info
    res$timing$fit <- elapsed(t_fit)
    finish("fit_failed", if (is.null(last_error)) "SA returned no finite coefficients" else last_error)
  }
  fit_info$max_abs_t <- if (is.finite(best_t)) best_t else NULL
  fit_info$converged <- is.finite(best_t) && best_t <= thr
}
fit_info$coefficients <- num_list(coef(fit))
se <- cap(sqrt(diag(vcov(fit))))
if (!is.null(se)) {
  names(se) <- names(coef(fit))
  fit_info$standard_errors <- num_list(se)
}
res$fit <- fit_info
res$timing$fit <- elapsed(t_fit)
res$stage <- "fit_done"
write_res()

# ---------------------------------------------------------------- log-likelihood and BIC
# Exact for dyad-independent models; bridge sampling from the fitted coefficients otherwise.
if (isTRUE(inp$compute_bic)) {
  t_l <- Sys.time()
  ll <- cap(as.numeric(logLik(fit, eval.loglik = TRUE, control = control.logLik.ergm(seed = as.integer(inp$fit_seed)))))
  n_dyads <- network.dyadcount(net)
  if (!is.null(ll) && length(ll) == 1L && is.finite(ll)) {
    res$likelihood <- list(loglik = ll, n_parameters = n_par, n_dyads = n_dyads,
                           bic = -2 * ll + n_par * log(n_dyads), aic = -2 * ll + 2 * n_par,
                           method = if (dyad_indep) "exact" else "bridge sampling")
  } else {
    res$likelihood <- list(loglik = NULL, error = last_error)
  }
  res$timing$loglik <- elapsed(t_l)
  write_res()
}

# ---------------------------------------------------------------- MPLE pseudo-BIC (secondary)
if (isTRUE(inp$compute_pbic)) {
  t_p <- Sys.time()
  mple <- cap(ergm(form, estimate = "MPLE", control = control.ergm(seed = as.integer(inp$fit_seed))))
  if (!is.null(mple)) {
    pb <- cap(as.numeric(BIC(mple)))
    if (!is.null(pb) && is.finite(pb)) res$pbic <- pb
  }
  res$timing$pbic <- elapsed(t_p)
}

# ---------------------------------------------------------------- density check
t_d <- Sys.time()
den <- inp$density
sims <- cap(simulate(
  fit, nsim = as.integer(den$nsim), monitor = ~edges, output = "stats",
  seed = as.integer(den$seed),
  control = control.simulate.ergm(MCMC.burnin = as.integer(den$burnin),
                                  MCMC.interval = as.integer(den$interval), MCMC.maxedges = guard_edges)
))
res$timing$density <- elapsed(t_d)
if (is.null(sims)) {
  sim_error <- last_error
  # With the guard on, a failed simulation is most likely the guard stopping the chain; confirm it.
  if (guard_on && runaway_probe(coef(fit), as.numeric(den$burnin), as.integer(den$seed) + 9000L, "density_check"))
    finish("density_runaway", "simulated edge count passed the density guard at the fitted coefficients")
  finish("density_sim_failed", sim_error)
}
sims <- as.matrix(sims)
edge_col <- which(colnames(sims) == "edges")
if (!length(edge_col)) edge_col <- 1L
sim_edges <- as.numeric(sims[, edge_col[[1L]]])
obs_edges <- network.edgecount(net)
if (!length(sim_edges) || any(!is.finite(sim_edges))) finish("density_sim_failed", "non-finite simulated edge counts")
rel_err <- (mean(sim_edges) - obs_edges) / obs_edges
res$density <- list(
  observed_edges = obs_edges, mean_simulated_edges = mean(sim_edges), sd_simulated_edges = sd(sim_edges),
  relative_error = rel_err, abs_relative_error = abs(rel_err),
  pass = is.finite(rel_err) && abs(rel_err) <= as.numeric(den$tolerance)
)
res$stage <- "density_done"
write_res()
if (!isTRUE(res$density$pass) && !isTRUE(inp$gof_even_if_density_fails)) finish("density_reject")

# ---------------------------------------------------------------- simulation GOF
directed <- is.directed(net)
gof_formula <- if (directed) ~idegree + odegree + espartners + distance else ~degree + espartners + distance
prefixes <- if (directed) c("ideg", "odeg", "espart", "dist") else c("deg", "espart", "dist")
g <- inp$gof
raw <- list()
for (seed in unlist(g$seeds)) {
  t_g <- Sys.time()
  go <- cap(gof(fit, GOF = gof_formula, verbose = FALSE,
                control = control.gof.ergm(nsim = as.integer(g$nsim), seed = as.integer(seed),
                                           MCMC.burnin = as.numeric(g$burnin),
                                           MCMC.interval = as.numeric(g$interval),
                                           MCMC.maxedges = guard_edges, parallel = 0)))
  if (is.null(go)) {
    res$gof[[length(res$gof) + 1L]] <- list(seed = seed, ok = FALSE, error = last_error, seconds = elapsed(t_g))
    write_res()
    next
  }
  comps <- list()
  raw_seed <- list()
  all_obs <- numeric(); all_sim <- NULL
  for (p in prefixes) {
    obs <- go[[paste0("obs.", p)]]
    sim <- go[[paste0("sim.", p)]]
    if (is.null(obs) || is.null(sim)) next
    sim <- as.matrix(sim)
    labels <- names(obs)
    if (is.null(labels)) labels <- colnames(sim)
    if (is.null(labels)) labels <- as.character(seq_along(obs))
    obs <- as.numeric(obs)
    keep <- (obs != 0) | (colSums(sim != 0) > 0)
    if (!any(keep)) next
    s <- sim[, keep, drop = FALSE]
    comps[[p]] <- list(
      labels = as.list(labels[keep]), obs = as.list(obs[keep]),
      mean = as.list(as.numeric(colMeans(s))), sd = as.list(as.numeric(apply(s, 2L, sd))),
      n_bins_total = length(obs)
    )
    storage.mode(s) <- "integer"
    colnames(s) <- labels[keep]
    raw_seed[[p]] <- list(obs = obs[keep], sim = s)
    all_obs <- c(all_obs, obs[keep]); all_sim <- cbind(all_sim, s)
  }
  # Monte Carlo test of the max statistic: how extreme is the observed max |z| compared with
  # the max |z| of each simulated network, scored against the remaining simulations?
  calib <- NULL
  if (!is.null(all_sim) && nrow(all_sim) > 2L) {
    eps <- as.numeric(g$sd_regularizer); n_s <- nrow(all_sim)
    m <- colMeans(all_sim); v <- apply(all_sim, 2L, var)
    q_obs <- max(abs(all_obs - m) / sqrt(v + eps^2))
    tot <- colSums(all_sim); tot2 <- colSums(all_sim^2)
    q_sim <- vapply(seq_len(n_s), function(i) {
      mi <- (tot - all_sim[i, ]) / (n_s - 1)
      vi <- pmax((tot2 - all_sim[i, ]^2 - (n_s - 1) * mi^2) / (n_s - 2), 0)
      max(abs(all_sim[i, ] - mi) / sqrt(vi + eps^2))
    }, numeric(1))
    calib <- list(q_obs = q_obs, p_value = (1 + sum(q_sim >= q_obs)) / (n_s + 1),
                  q_sim_median = median(q_sim), q_sim_q95 = as.numeric(quantile(q_sim, 0.95)))
  }
  res$gof[[length(res$gof) + 1L]] <- list(seed = seed, ok = TRUE, nsim = as.integer(g$nsim),
                                         components = comps, calibration = calib, seconds = elapsed(t_g))
  raw[[as.character(seed)]] <- raw_seed
  write_res()
}
if (length(raw)) saveRDS(raw, file.path(out_dir, "gof_sims.rds"), compress = "xz")
finish("done")

#!/usr/bin/env Rscript
# PBIC of the reported models (PROTOCOL change log 2026-11-26, entry "补算 PBIC"; rules written before this ran).
#
#   Rscript code/pbic_reported.R MODELS_JSON OUT_JSONL [CORES]
#
# MODELS_JSON: list of {network, spec_hash, terms, network_rds}.  One line per model is appended to OUT_JSONL:
# pbic = BIC(ergm(net ~ terms, estimate = "MPLE")), the definition of code/eval_spec.R (section "MPLE pseudo-BIC"),
# i.e. -2 log pseudo-likelihood at the maximum pseudo-likelihood estimate + k log(dyads).  No MCMC, no simulation.
# Models already in OUT_JSONL are skipped, so the script can be restarted.

suppressPackageStartupMessages({library(ergm); library(network); library(jsonlite); library(parallel)})
args <- commandArgs(trailingOnly = TRUE)
models <- fromJSON(args[[1L]], simplifyVector = FALSE)
out_path <- args[[2L]]
cores <- if (length(args) >= 3L) as.integer(args[[3L]]) else 4L

done <- character()
if (file.exists(out_path)) {
  for (line in readLines(out_path)) if (nzchar(line)) { r <- fromJSON(line); done <- c(done, paste(r$network, r$spec_hash)) }
}
models <- Filter(function(m) !(paste(m$network, m$spec_hash) %in% done), models)
cat(length(done), "already done,", length(models), "to compute\n")

one <- function(m) {
  t0 <- Sys.time()
  res <- list(network = m$network, spec_hash = m$spec_hash, terms = m$terms, pbic = NULL, pseudo_loglik = NULL,
              n_parameters = NULL, dyads = NULL, error = NULL, ergm_version = as.character(packageVersion("ergm")))
  err <- NULL
  fit <- tryCatch(suppressWarnings(suppressMessages({
    net <- readRDS(m$network_rds)
    env <- new.env(parent = globalenv()); env$net <- net
    form <- as.formula(paste("net ~", paste(unlist(m$terms), collapse = " + ")), env = env)
    res$dyads <- network.dyadcount(net)
    ergm(form, estimate = "MPLE")
  })), error = function(e) { err <<- conditionMessage(e); NULL })
  if (!is.null(fit)) {
    val <- tryCatch(suppressWarnings(suppressMessages({
      ll <- logLik(fit)
      list(pbic = as.numeric(BIC(fit)), ll = as.numeric(ll), k = as.integer(attr(ll, "df")))
    })), error = function(e) { err <<- conditionMessage(e); NULL })
    if (!is.null(val)) {
      if (is.finite(val$pbic)) res$pbic <- val$pbic
      if (is.finite(val$ll)) res$pseudo_loglik <- val$ll
      res$n_parameters <- val$k
    }
  }
  res$error <- err
  res$seconds <- as.numeric(difftime(Sys.time(), t0, units = "secs"))
  toJSON(res, auto_unbox = TRUE, null = "null", na = "null", digits = NA)
}

# largest networks last, so the short ones are written first
lines <- mclapply(models, one, mc.cores = cores, mc.preschedule = FALSE)
con <- file(out_path, open = "a")
for (l in lines) if (is.character(l) || inherits(l, "json")) writeLines(as.character(l), con) else cat("FAILED WORKER:", format(l), "\n")
close(con)
cat("wrote", length(lines), "lines\n")

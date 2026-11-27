#!/usr/bin/env Rscript
# Diagnosis only (no model is fitted, nothing in Forge is changed).
#
# Question: on the two dense directed e-mail networks, are the geometrically weighted terms with
# decay <= 1 saturated, and are they close to a linear function of the edge count?
#
# Part 1 uses the simulated networks that already exist in the cache (the GOF simulations of every
# evaluated model that passed the density check). From the simulated in-/out-degree and edgewise
# shared-partner distributions the GW statistics are recomputed exactly:
#   gwesp(a)     = exp(a) * sum_i (1 - (1 - exp(-a))^i) * ESP_i          (OTP shared partners if directed)
#   gw[io]degree = exp(a) * sum_k (1 - (1 - exp(-a))^k) * D_k
#   edges        = sum_k k * D_k
# Part 2 computes the same quantities on every observed small network.
#
# Usage: Rscript code/diagnose_dense.R

suppressPackageStartupMessages({library(network); library(ergm); library(jsonlite)})
args <- commandArgs(FALSE)
here <- dirname(normalizePath(sub("^--file=", "", args[grep("^--file=", args)])))
exp_dir <- dirname(here)
out_dir <- file.path(exp_dir, "analysis", "dense_diagnosis")
decays <- c(0.25, 0.5, 1)

gw <- function(counts, values, a) {          # counts: sims x bins, values: integer value of each bin
  w <- exp(a) * (1 - (1 - exp(-a))^values)
  w[values == 0] <- 0
  as.numeric(counts %*% w)
}
bin_values <- function(labels) as.integer(sub("^[^0-9]*", "", labels))

# ---------------------------------------------------------------- part 1: existing simulations
rows <- list()
for (net in basename(list.dirs(file.path(out_dir, "sims"), recursive = FALSE))) {   # directed networks only
  cells <- list.dirs(file.path(out_dir, "sims", net), recursive = FALSE)
  for (cell in cells) {
    f <- file.path(cell, "gof_sims.rds")
    if (!file.exists(f)) next
    res <- fromJSON(file.path(cell, "result.json"), simplifyVector = FALSE)
    terms <- unlist(res$terms)
    t_max <- res$fit$max_abs_t
    conv <- isTRUE(res$fit$dyad_independent) && isTRUE(res$fit$converged) ||
      (!is.null(t_max) && is.finite(t_max) && t_max <= 0.3)
    raw <- readRDS(f)[[1]]
    od <- raw$odeg$sim; id <- raw$ideg$sim; es <- raw$espart$sim
    if (is.null(od) || is.null(id) || is.null(es)) next
    edges <- as.numeric(od %*% bin_values(colnames(od)))
    n_nodes <- sum(od[1, ])
    if (sd(edges) == 0) next
    for (a in decays) {
      stats <- list(gwesp = gw(es, bin_values(colnames(es)), a),
                    gwidegree = gw(id, bin_values(colnames(id)), a),
                    gwodegree = gw(od, bin_values(colnames(od)), a))
      for (s in names(stats)) {
        x <- stats[[s]]
        ceiling_value <- exp(a) * if (s == "gwesp") mean(edges) else n_nodes
        rows[[length(rows) + 1L]] <- data.frame(
          network = net, spec_hash = basename(cell), model = paste(terms, collapse = " + "),
          n_terms = length(terms), converged = conv, statistic = s, decay = a,
          model_has_this_family = any(grepl(paste0("^d?", s, "\\("), terms)),
          cor_with_edges = if (sd(x) > 0) cor(x, edges) else NA_real_,
          mean = mean(x), sd = sd(x), cv = sd(x) / mean(x),
          sd_edges = sd(edges), mean_edges = mean(edges),
          share_of_ceiling = mean(x) / ceiling_value,
          # sd of the part of the statistic that is not a linear function of edges
          residual_sd = if (sd(x) > 0) sd(resid(lm(x ~ edges))) else 0,
          stringsAsFactors = FALSE)
      }
    }
  }
}
sim_tab <- do.call(rbind, rows)
write.csv(sim_tab, file.path(out_dir, "collinearity_by_model.csv"), row.names = FALSE)

# ---------------------------------------------------------------- part 2: observed networks
cfg <- fromJSON(file.path(exp_dir, "config.json"), simplifyVector = FALSE)
obs_rows <- list()
for (net in names(cfg$networks)) {
  if (!identical(cfg$networks[[net]]$class, "small")) next
  f <- file.path(exp_dir, "data", "networks_p2", paste0(net, ".rds"))
  if (!file.exists(f)) next
  g <- readRDS(f)
  n <- network.size(g); e <- network.edgecount(g); directed <- network::is.directed(g)
  esp <- summary(g ~ esp(0:(n - 2)))
  esp_values <- 0:(n - 2)
  row <- data.frame(network = net, set = if (net %in% unlist(cfg$dev_networks)) "development" else "test",
                    nodes = n, edges = e, directed = directed,
                    density = e / (n * (n - 1) / if (directed) 1 else 2),
                    mean_shared_partners_per_edge = sum(esp * esp_values) / e,
                    median_shared_partners_per_edge = esp_values[which(cumsum(esp) >= e / 2)[1]],
                    share_edges_with_5plus_shared_partners = sum(esp[esp_values >= 5]) / e,
                    stringsAsFactors = FALSE)
  deg_list <- if (directed) list(gwidegree = summary(g ~ idegree(0:(n - 1))), gwodegree = summary(g ~ odegree(0:(n - 1))))
              else list(gwdegree = summary(g ~ degree(0:(n - 1))))
  for (a in decays) {
    row[[sprintf("gwesp%s_share_of_ceiling", a)]] <- gw(matrix(esp, 1), esp_values, a) / (exp(a) * e)
    for (s in names(deg_list))
      row[[sprintf("%s%s_share_of_ceiling", s, a)]] <- gw(matrix(deg_list[[s]], 1), 0:(n - 1), a) / (exp(a) * n)
  }
  obs_rows[[length(obs_rows) + 1L]] <- row
}
all_cols <- unique(unlist(lapply(obs_rows, names)))
obs_tab <- do.call(rbind, lapply(obs_rows, function(r) { r[setdiff(all_cols, names(r))] <- NA; r[all_cols] }))
write.csv(obs_tab, file.path(out_dir, "observed_saturation.csv"), row.names = FALSE)
cat("simulated rows:", nrow(sim_tab), " models:", length(unique(paste(sim_tab$network, sim_tab$spec_hash))),
    " observed networks:", nrow(obs_tab), "\n")

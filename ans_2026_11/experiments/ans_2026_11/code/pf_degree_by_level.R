#!/usr/bin/env Rscript
# Prompt-fix validation (PROTOCOL change log 2026-11-17 11:44, experiment B, change 1).
# For every categorical attribute of the five large networks: mean degree of the nodes at each value
# (undirected: mean_degree; directed: mean_indegree, mean_outdegree), and the mean over all nodes.
# Numbers only; written to data/promptfix_degree_by_level.json. No model is fitted.
suppressPackageStartupMessages({ library(network); library(jsonlite) })
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
exp_dir <- normalizePath(file.path(dirname(script_path), ".."))
out <- list()
for (id in c("caltech_36", "email_eu_core", "college_msg", "bitcoin_alpha", "twitch_ru")) {
  g <- readRDS(file.path(exp_dir, "data", "networks", paste0(id, ".rds")))
  ctx <- fromJSON(file.path(exp_dir, "data", "contexts", paste0(id, ".json")), simplifyVector = FALSE)
  directed <- is.directed(g); n <- network.size(g)
  el <- as.matrix.network.edgelist(g)
  outdeg <- tabulate(el[, 1], n); indeg <- tabulate(el[, 2], n)
  stat <- function(idx) if (directed) list(mean_indegree = mean(indeg[idx]), mean_outdegree = mean(outdeg[idx])) else list(mean_degree = mean((indeg + outdeg)[idx]))
  res <- list()
  for (a in names(ctx$attributes$node)) {
    info <- ctx$attributes$node[[a]]
    if (!identical(info$type, "categorical")) next
    v <- as.character(g %v% a)
    lev <- list()
    for (l in info$levels) {
      idx <- which(!is.na(v) & v == as.character(l$level))
      stopifnot(length(idx) == l$count)               # the value labels of the context match the network object
      lev[[as.character(l$level)]] <- c(list(nodes = length(idx)), stat(idx))
    }
    res[[a]] <- list(all_nodes = stat(seq_len(n)), levels = lev)
  }
  out[[id]] <- res
  cat(sprintf("%-14s directed=%s categorical attributes: %s\n", id, directed, paste(sprintf("%s (%d values)", names(res), vapply(res, function(r) length(r$levels), 1L)), collapse = ", ")))
}
write_json(out, file.path(exp_dir, "data", "promptfix_degree_by_level.json"), pretty = TRUE, auto_unbox = TRUE, digits = 6)

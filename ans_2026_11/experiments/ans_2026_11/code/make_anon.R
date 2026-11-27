#!/usr/bin/env Rscript
# Anonymized network files for RQ5 (PROTOCOL change log 2026-11-15). Run after code/make_anon.py.
# Reads data/anon_map.json; writes data/networks/anon_<name>.rds: the same graph (same vertex order, same edges) with the
# vertex attributes renamed, categorical labels recoded and numeric attributes standardized.
# Check: every admissible term gives the same observed statistics on the anonymized network as its original on the
# original network (terms on a standardized attribute: the same after undoing the standardization).
suppressPackageStartupMessages({ library(ergm); library(network); library(jsonlite) })
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
exp_dir <- normalizePath(file.path(dirname(script_path), ".."))
map <- fromJSON(file.path(exp_dir, "data", "anon_map.json"), simplifyVector = FALSE)
stat <- function(g, term) { env <- new.env(parent = globalenv()); env$g <- g
  unname(summary(as.formula(paste("g ~ edges +", term), env = env))) }

for (anon in names(map)) {
  m <- map[[anon]]
  g <- readRDS(file.path(exp_dir, "data", "networks", paste0(m$original, ".rds")))
  h <- network(as.matrix.network.adjacency(g), directed = is.directed(g), loops = FALSE)
  stopifnot(identical(as.matrix.network.adjacency(g), as.matrix.network.adjacency(h)))
  for (a in names(m$attributes)) {
    v <- g %v% a
    if (!is.null(m$levels[[a]])) {
      new <- unlist(m$levels[[a]][as.character(v)], use.names = FALSE)
      stopifnot(length(new) == length(v))
      new <- if (is.character(v)) new else as.numeric(new)      # keep the storage type (numeric stays numeric)
    } else {
      s <- m$standardized[[a]]; new <- (as.numeric(v) - s$mean) / s$sd
    }
    h %v% m$attributes[[a]] <- new
  }
  saveRDS(h, file.path(exp_dir, "data", "networks", paste0(anon, ".rds")))
  orig_terms <- unlist(fromJSON(file.path(exp_dir, "data", "contexts", paste0(m$original, ".json")))$admissible_terms)
  anon_terms <- unlist(fromJSON(file.path(exp_dir, "data", "contexts", paste0(anon, ".json")))$admissible_terms)
  stopifnot(length(orig_terms) == length(anon_terms))
  exact <- 0; affine <- 0; edges <- network.edgecount(g)
  for (i in seq_along(orig_terms)) {
    if (orig_terms[i] == "edges") next
    so <- stat(g, orig_terms[i]); sa <- stat(h, anon_terms[i])
    std <- names(m$standardized)[vapply(names(m$standardized), function(a) grepl(sprintf('"%s"', a), orig_terms[i], fixed = TRUE), logical(1))]
    if (length(std) == 0) {
      stopifnot(isTRUE(all.equal(so, sa))); exact <- exact + 1
    } else {
      s <- m$standardized[[std]]; fam <- sub("\\(.*", "", orig_terms[i])
      back <- if (fam == "absdiff") sa[2] * s$sd else if (fam == "nodecov") sa[2] * s$sd + 2 * s$mean * edges else stop("unexpected term on a numeric attribute: ", orig_terms[i])
      stopifnot(isTRUE(all.equal(so[2], back))); affine <- affine + 1
    }
  }
  cat(sprintf("%-22s nodes=%d edges=%d terms=%d: %d identical statistics, %d identical after undoing the standardization\n",
              anon, network.size(h), network.edgecount(h), length(orig_terms), exact, affine))
}

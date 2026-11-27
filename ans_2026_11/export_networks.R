#!/usr/bin/env Rscript
# Export the exact processed networks; no network is simulated or modified.
# Usage: Rscript export_networks.R [output_directory]
suppressPackageStartupMessages({ library(network); library(jsonlite) })
argv <- commandArgs(trailingOnly = TRUE)
script <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
root <- dirname(normalizePath(script))
input <- file.path(root, "experiments", "ans_2026_11", "data")
output <- if (length(argv)) argv[[1L]] else file.path(root, "data_exports", "networks")
files <- sort(list.files(file.path(input, "networks"), pattern = "\\.rds$", full.names = TRUE))
counts <- list()
for (path in files) {
  id <- sub("\\.rds$", "", basename(path))
  g <- readRDS(path)
  ctx <- fromJSON(file.path(input, "contexts", paste0(id, ".json")), simplifyVector = FALSE)
  dest <- file.path(output, id)
  dir.create(dest, recursive = TRUE, showWarnings = FALSE)
  n <- network.size(g)
  el <- as.edgelist(g)
  nodes <- data.frame(node_id = seq_len(n))
  for (a in setdiff(list.vertex.attributes(g), "na")) {
    value <- get.vertex.attribute(g, a)
    if (is.factor(value)) value <- as.character(value)
    if (length(value) == n && is.atomic(value)) nodes[[a]] <- value
  }
  edges <- data.frame(source = as.integer(el[, 1]), target = as.integer(el[, 2]))
  write.csv(nodes, file.path(dest, "nodes.csv"), row.names = FALSE, na = "")
  write.csv(edges, file.path(dest, "edges.csv"), row.names = FALSE, na = "")
  layers <- list()
  for (a in list.network.attributes(g)) {
    value <- get.network.attribute(g, a)
    if (!is.matrix(value) || !identical(as.integer(dim(value)), c(as.integer(n), as.integer(n)))) next
    indices <- which(is.na(value) | value != 0, arr.ind = TRUE)
    layer <- data.frame(source = indices[, 1], target = indices[, 2], value = value[indices])
    name <- paste0("covariate_", gsub("[^[:alnum:]_-]", "_", a), ".csv")
    write.csv(layer, file.path(dest, name), row.names = FALSE, na = "")
    layers[[a]] <- list(file = name, omitted_entry_value = 0, matrix_dimension = n)
  }
  meta <- list(network_id = id, nodes = n, edges = nrow(edges), directed = is.directed(g),
               node_ids = "1-based; identical to the R network vertex order", binary_ties = TRUE,
               undirected_edges = "Each undirected tie is listed once; reconstruct symmetrically.",
               missing_values = "Empty CSV fields denote NA.",
               dyadic_covariates = layers, domain_description = ctx$domain_description,
               attributes = ctx$attributes, admissible_terms = ctx$admissible_terms,
               source_rds = paste0("experiments/ans_2026_11/data/networks/", id, ".rds"))
  write_json(meta, file.path(dest, "metadata.json"), pretty = TRUE, auto_unbox = TRUE, null = "null", na = "null")
  counts[[length(counts) + 1L]] <- data.frame(network_id = id, actors = n, ties = nrow(edges),
                                            directed = is.directed(g), dyadic_covariates = length(layers))
}
write.csv(do.call(rbind, counts), file.path(dirname(output), "export_counts.csv"), row.names = FALSE)
cat("Exported", length(counts), "networks to", output, "\n")

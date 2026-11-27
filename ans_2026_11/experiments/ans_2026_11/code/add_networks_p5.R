#!/usr/bin/env Rscript
# Networks added or redefined in protocol ans-p5.
#   faux_dixon       directed original from ergm (replaces the undirected conversion used before)
#   faux_desert      ergm::faux.desert.high
#   uk_faculty       igraphdata::UKfaculty, binarised
#   lazega_partners  the 36-partner collaboration network distributed with Bergm (path given as argument)
# The base term library comes from the original generator (stage1_candidate_library.R), i.e. exactly the
# rules that produced the WSDM libraries; build_library.R then applies the p3 expansion rules on top.
#
#   add_networks_p5.R /path/to/lazega_bergm.rds

options(stringsAsFactors = FALSE, warn = 1)
suppressPackageStartupMessages({ library(ergm); library(network); library(jsonlite) })
args <- commandArgs(trailingOnly = TRUE)
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
exp_dir <- normalizePath(file.path(dirname(script_path), ".."))
root <- normalizePath(file.path(exp_dir, "..", ".."))
source(file.path(root, "stage1_candidate_library.R"))
base_ctx <- file.path(exp_dir, "data", "contexts_p2"); base_net <- file.path(exp_dir, "data", "networks_p2")

strip <- function(g, keep) {           # same vertex order, only the declared attributes
  h <- network(as.matrix.network.adjacency(g), directed = network::is.directed(g), loops = FALSE)
  for (a in keep) h %v% a <- g %v% a
  h
}
nets <- list(); desc <- list()

data(faux.dixon.high); nets$faux_dixon <- strip(faux.dixon.high, c("grade", "race", "sex"))
desc$faux_dixon <- "Nodes are students in a model-based high-school friendship network and a directed edge i->j records that student i nominates student j as a friend. Grade, race, and sex are observed student attributes."
data(faux.desert.high); nets$faux_desert <- strip(faux.desert.high, c("grade", "race", "sex"))
desc$faux_desert <- "Nodes are students in a model-based school friendship network covering grades 7 to 12 and a directed edge i->j records that student i nominates student j as a friend. Grade, race, and sex are observed student attributes."

e <- new.env(); data(UKfaculty, package = "igraphdata", envir = e); uk <- igraph::upgrade_graph(e$UKfaculty)
m <- (as.matrix(igraph::as_adjacency_matrix(uk)) > 0) * 1; diag(m) <- 0
g <- network(m, directed = TRUE, loops = FALSE); g %v% "school" <- as.character(igraph::V(uk)$Group)
nets$uk_faculty <- g
desc$uk_faculty <- "Nodes are academic staff of one faculty of a UK university and a directed edge i->j records a personal friendship tie reported from staff member i to staff member j. The school within the faculty that each staff member belongs to is the observed attribute."

lz <- readRDS(args[[1]])
nets$lazega_partners <- strip(lz, c("Age", "Gender", "Office", "Practice", "School", "Years"))
desc$lazega_partners <- "Nodes are the 36 partners of a corporate law firm and an undirected edge records a collaborative working relation between two partners. Age, gender, office location, practice (litigation or corporate), law school attended, and years with the firm are observed attributes."

numeric_summary <- function(x) list(type = "numeric", known_count = length(x), missing_count = 0, mean = mean(x), sd = sd(x), min = min(x), median = median(x), max = max(x))
categorical_summary <- function(x, el) {
  x <- as.character(x); counts <- sort(table(x), decreasing = TRUE); sizes <- as.numeric(counts); nn <- sum(sizes)
  within <- if (nrow(el)) mean(x[el[, 1]] == x[el[, 2]]) else NA_real_
  chance <- sum(sizes * (sizes - 1)) / (nn * (nn - 1))
  list(type = "categorical", known_count = nn, missing_count = 0, level_count = length(counts),
       levels = lapply(seq_along(counts), function(i) list(level = names(counts)[i], count = as.numeric(counts[i]))),
       within_group_edge_fraction = within, expected_chance_within_group_baseline = chance, observed_to_chance_ratio = within / chance)
}
structural <- function(g, ig) {
  directed <- network::is.directed(g); deg <- igraph::degree(ig, mode = "all")
  collapsed <- if (directed) igraph::as.undirected(ig, mode = "collapse") else ig
  base <- list(
    degree = list(mean = mean(deg), sd = sd(deg), min = min(deg), median = median(deg), max = max(deg), cv = sd(deg) / mean(deg)),
    closure = list(triangle_count_undirected_collapse = sum(igraph::count_triangles(collapsed)) / 3,
                   global_transitivity_undirected_collapse = igraph::transitivity(collapsed, type = "global", isolates = "zero"),
                   average_local_transitivity_undirected_collapse = igraph::transitivity(collapsed, type = "average", isolates = "zero")),
    components = list(count = igraph::components(ig, mode = "weak")$no, largest_fraction = max(igraph::components(ig, mode = "weak")$csize) / igraph::vcount(ig)))
  if (directed) {
    indeg <- igraph::degree(ig, mode = "in"); outdeg <- igraph::degree(ig, mode = "out")
    base$directed <- list(reciprocity_edge_fraction = igraph::reciprocity(ig),
                          indegree = list(mean = mean(indeg), sd = sd(indeg), max = max(indeg), cv = sd(indeg) / mean(indeg)),
                          outdegree = list(mean = mean(outdeg), sd = sd(outdeg), max = max(outdeg), cv = sd(outdeg) / mean(outdeg)))
  }
  base
}
compiles <- function(g, term) { env <- new.env(parent = globalenv()); env$g <- g
  !inherits(try(ergm_model(as.formula(paste("g ~", term), env = env)), silent = TRUE), "try-error") }

for (id in names(nets)) {
  g <- nets[[id]]; n <- network.size(g)
  lib <- build_admissible_library(g)
  terms <- unlist(lib$admissible_library, use.names = FALSE)
  if (is.null(terms)) terms <- unlist(lib$terms, use.names = FALSE)
  terms <- terms[vapply(terms, function(t) compiles(g, t), logical(1))]
  stopifnot(identical(terms[[1]], "edges"))
  el <- as.matrix(as.edgelist(g))
  ig <- igraph::graph_from_data_frame(data.frame(from = as.character(el[, 1]), to = as.character(el[, 2])),
                                      directed = network::is.directed(g), vertices = data.frame(name = as.character(seq_len(n))))
  attrs <- setdiff(network::list.vertex.attributes(g), c("na", "vertex.names"))
  node <- list()
  for (a in attrs) {
    v <- network::get.vertex.attribute(g, a)
    node[[a]] <- if (classify_attribute(v)$classification == "categorical") categorical_summary(v, el) else numeric_summary(as.numeric(v))
  }
  ctx <- list(schema_version = "1.0", dataset = id, role = "added_in_p5", domain_description = desc[[id]],
              basic = list(nodes = n, edges = network.edgecount(g), directed = network::is.directed(g), density = network.density(g),
                           isolates = sum(igraph::degree(ig, mode = "all") == 0)),
              structural = structural(g, ig),
              attributes = list(usable_node_covariates = as.list(attrs), usable_edge_covariates = list(),
                                excluded_nonstructural_fields = list(), node = node),
              admissible_terms = as.list(terms))
  if (id == "faux_dixon" && file.exists(file.path(base_ctx, "faux_dixon.json")) && !file.exists(file.path(base_ctx, "faux_dixon_undirected.json"))) {
    file.rename(file.path(base_ctx, "faux_dixon.json"), file.path(base_ctx, "faux_dixon_undirected.json"))
    file.rename(file.path(base_net, "faux_dixon.rds"), file.path(base_net, "faux_dixon_undirected.rds"))
  }
  saveRDS(g, file.path(base_net, paste0(id, ".rds")))
  write_json(ctx, file.path(base_ctx, paste0(id, ".json")), pretty = TRUE, auto_unbox = TRUE, null = "null", na = "null", digits = 16)
  cat(sprintf("%-16s nodes=%d edges=%d directed=%s base terms=%d attrs=%s\n", id, n, network.edgecount(g), network::is.directed(g), length(terms), paste(attrs, collapse = ",")))
}

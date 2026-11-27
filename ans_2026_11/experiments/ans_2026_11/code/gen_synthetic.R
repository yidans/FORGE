#!/usr/bin/env Rscript
# Synthetic benchmark v2: networks simulated from known ERGMs, with distractor attributes
# and a term universe that is larger than any generating model.
#
#   gen_synthetic.R SET REPS NODES BASE_SEED      e.g.  gen_synthetic.R dev 3 120 911000
#
# SET = "dev" (prompt development / LLM selection) or "test" (never used for tuning).
# Writes data/networks/syn_<SET>_<setting>_n<NODES>_<rep>.rds, the matching LLM context
# in data/contexts/, and appends ground truth to data/synthetic_truth_<SET>.csv
# (the ground truth is never shown to any method).

options(stringsAsFactors = FALSE, warn = 1)
suppressPackageStartupMessages({
  library(ergm); library(network); library(igraph); library(jsonlite)
})
args <- commandArgs(trailingOnly = TRUE)
set_name <- args[[1]]; reps <- as.integer(args[[2]]); n <- as.integer(args[[3]]); base_seed <- as.integer(args[[4]])
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
exp_dir <- normalizePath(file.path(dirname(script_path), ".."))

gw <- function(f, d) sprintf("%s(decay=%s, fixed=TRUE)", f, d)
settings <- list(
  null            = list(directed = FALSE, terms = c("edges"),                                                   coef = c(-3.3)),
  reciprocity     = list(directed = TRUE,  terms = c("edges", "mutual"),                                         coef = c(-3.5, 2.0)),
  homophily       = list(directed = FALSE, terms = c("edges", 'nodematch("group")'),                             coef = c(-3.5, 1.3)),
  closure         = list(directed = FALSE, terms = c("edges", gw("gwesp", 0.5)),                                 coef = c(-4.0, 1.0)),
  degree          = list(directed = FALSE, terms = c("edges", gw("gwdegree", 0.5)),                              coef = c(-5.0, 5.0)),
  similarity      = list(directed = FALSE, terms = c("edges", 'absdiff("x")'),                                   coef = c(-2.4, -1.0)),
  homoph_closure  = list(directed = FALSE, terms = c("edges", 'nodematch("group")', gw("gwesp", 0.5)),           coef = c(-4.2, 1.0, 0.8)),
  recip_homoph_closure = list(directed = TRUE, terms = c("edges", "mutual", 'nodematch("group")', gw("gwesp", 0.5)), coef = c(-4.4, 1.7, 1.0, 0.7))
)
universe <- function(directed) {
  attr_terms <- c('nodematch("group")', 'nodematch("team")', 'absdiff("x")', 'absdiff("score")', 'nodecov("x")', 'nodecov("score")')
  if (directed) c("edges", "mutual", gw("gwesp", 0.5), gw("gwesp", 0.25), gw("gwdsp", 0.5), gw("gwidegree", 0.5), gw("gwodegree", 0.5), attr_terms)
  else c("edges", gw("gwesp", 0.5), gw("gwesp", 0.25), gw("gwdsp", 0.5), gw("gwdegree", 0.5), gw("gwdegree", 0.25), attr_terms)
}

numeric_summary <- function(x) list(type = "numeric", known_count = length(x), missing_count = 0, mean = mean(x), sd = sd(x), min = min(x), median = median(x), max = max(x))
categorical_summary <- function(x, el) {
  x <- as.character(x); counts <- sort(table(x), decreasing = TRUE); sizes <- as.numeric(counts); nn <- sum(sizes)
  within <- if (nrow(el)) mean(x[el[, 1]] == x[el[, 2]]) else NA_real_
  chance <- sum(sizes * (sizes - 1)) / (nn * (nn - 1))
  list(type = "categorical", known_count = nn, missing_count = 0, level_count = length(counts),
       levels = lapply(seq_along(counts), function(i) list(level = names(counts)[i], count = as.numeric(counts[i]))),
       within_group_edge_fraction = within, expected_chance_within_group_baseline = chance,
       observed_to_chance_ratio = within / chance)
}
structural <- function(g, ig) {
  directed <- network::is.directed(g); deg <- degree(ig, mode = "all")
  collapsed <- if (directed) as.undirected(ig, mode = "collapse") else ig
  base <- list(
    degree = list(mean = mean(deg), sd = sd(deg), min = min(deg), median = median(deg), max = max(deg), cv = sd(deg) / mean(deg)),
    closure = list(triangle_count_undirected_collapse = sum(count_triangles(collapsed)) / 3,
                   global_transitivity_undirected_collapse = transitivity(collapsed, type = "global", isolates = "zero"),
                   average_local_transitivity_undirected_collapse = transitivity(collapsed, type = "average", isolates = "zero")),
    components = list(count = components(ig, mode = "weak")$no, largest_fraction = max(components(ig, mode = "weak")$csize) / vcount(ig)))
  if (directed) {
    indeg <- degree(ig, mode = "in"); outdeg <- degree(ig, mode = "out")
    base$directed <- list(reciprocity_edge_fraction = reciprocity(ig),
                          indegree = list(mean = mean(indeg), sd = sd(indeg), max = max(indeg), cv = sd(indeg) / mean(indeg)),
                          outdegree = list(mean = mean(outdeg), sd = sd(outdeg), max = max(outdeg), cv = sd(outdeg) / mean(outdeg)))
  }
  base
}

truth_rows <- list()
for (k in seq_along(settings)) {
  name <- names(settings)[k]; s <- settings[[k]]
  for (r in seq_len(reps)) {
    id <- sprintf("syn_%s_%s_n%d_%02d", set_name, name, n, r)
    seed <- base_seed + k * 100L + r
    net_path <- file.path(exp_dir, "data", "networks", paste0(id, ".rds"))
    set.seed(seed)
    g0 <- network.initialize(n, directed = s$directed)
    g0 %v% "group" <- as.character(rep(1:4, length.out = n))
    g0 %v% "team"  <- as.character(sample(rep(1:3, length.out = n)))
    g0 %v% "x"     <- round(rnorm(n), 2)
    g0 %v% "score" <- round(rnorm(n), 2)
    theta <- s$coef
    theta[1] <- theta[1] - log(n / 120)           # keep the mean degree comparable across sizes
    form <- as.formula(paste("g0 ~", paste(s$terms, collapse = " + ")))
    g <- simulate(form, coef = theta, nsim = 1, seed = seed, output = "network",
                  control = control.simulate.formula(MCMC.burnin = 100000 * ceiling((n / 120)^2), MCMC.interval = 10000))
    if (inherits(g, "network.list")) g <- g[[1]]
    saveRDS(g, net_path)
    el <- as.matrix(as.edgelist(g))
    ig <- graph_from_data_frame(data.frame(from = as.character(el[, 1]), to = as.character(el[, 2])),
                                directed = s$directed, vertices = data.frame(name = as.character(seq_len(n))))
    ctx <- list(
      schema_version = "1.0", dataset = id, role = "controlled",
      domain_description = paste0(
        "Nodes are synthetic actors and ", if (s$directed) "a directed edge represents a binary relation from one actor to another. "
        else "an undirected edge represents a binary relation between two actors. ",
        "Each actor has two categorical labels (group, team) and two numeric attributes (x, score). ",
        "Only graph-derived evidence and the displayed actor attributes are supplied."),
      basic = list(nodes = n, edges = network.edgecount(g), directed = s$directed, density = network.density(g),
                   isolates = sum(degree(ig, mode = "all") == 0)),
      structural = structural(g, ig),
      attributes = list(usable_node_covariates = list("group", "team", "x", "score"), usable_edge_covariates = list(),
                        excluded_nonstructural_fields = list(),
                        node = list(group = categorical_summary(g %v% "group", el), team = categorical_summary(g %v% "team", el),
                                    x = numeric_summary(g %v% "x"), score = numeric_summary(g %v% "score"))),
      admissible_terms = as.list(universe(s$directed)))
    write_json(ctx, file.path(exp_dir, "data", "contexts", paste0(id, ".json")), pretty = TRUE, auto_unbox = TRUE, null = "null", na = "null", digits = 16)
    truth_rows[[length(truth_rows) + 1L]] <- data.frame(
      network = id, set = set_name, setting = name, nodes = n, replicate = r, seed = seed, directed = s$directed,
      true_terms = paste(s$terms, collapse = " | "), true_coefficients = paste(signif(theta, 6), collapse = ";"),
      edges = network.edgecount(g))
    cat(sprintf("%s edges=%d density=%.4f\n", id, network.edgecount(g), network.density(g)))
  }
}
truth <- do.call(rbind, truth_rows)
path <- file.path(exp_dir, "data", sprintf("synthetic_truth_%s.csv", set_name))
if (file.exists(path)) truth <- rbind(read.csv(path), truth)
write.csv(truth[!duplicated(truth$network, fromLast = TRUE), ], path, row.names = FALSE)

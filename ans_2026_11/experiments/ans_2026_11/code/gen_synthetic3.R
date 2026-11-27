#!/usr/bin/env Rscript
# Synthetic benchmark with three description conditions (PROTOCOL section 7a).
#
#   gen_synthetic3.R SET REPS NODES BASE_SEED     e.g.  gen_synthetic3.R test 10 120 931000
#
# Every network is simulated once from a known ERGM.  Each actor has four attributes:
#   c4  categorical, 4 balanced levels   (carries homophily when the generating model has it)
#   c3  categorical, 3 levels, random    (never related to ties)
#   n1  numeric, standard normal         (carries similarity when the generating model has it)
#   n2  numeric, standard normal         (never related to ties)
# The same network is then written three times, differing ONLY in attribute names and the
# domain description given to the language model:
#   neu  uninformative: neutral names (group, team, x, score), neutral description
#   con  consistent:    substantively plausible names on the attributes that truly matter,
#                       explicitly arbitrary names on the attributes that do not
#   mis  misleading:    plausible names on attributes that do NOT matter, arbitrary names on those that do
# Search baselines never read descriptions, so they are run on the "neu" version only.

options(stringsAsFactors = FALSE, warn = 1)
suppressPackageStartupMessages({ library(ergm); library(network); library(jsonlite) })
args <- commandArgs(trailingOnly = TRUE)
set_name <- args[[1]]; reps <- as.integer(args[[2]]); n <- as.integer(args[[3]]); base_seed <- as.integer(args[[4]])
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
exp_dir <- normalizePath(file.path(dirname(script_path), ".."))

gw <- function(f, d) sprintf("%s(decay=%s, fixed=TRUE)", f, d)
# generating models in internal attribute names (c4, n1)
settings <- list(
  null        = list(directed = FALSE, terms = c("edges"),                                             coef = c(-3.3)),
  reciprocity = list(directed = TRUE,  terms = c("edges", "mutual"),                                   coef = c(-3.5, 2.0)),
  homophily   = list(directed = FALSE, terms = c("edges", 'nodematch("c4")'),                          coef = c(-3.5, 1.3)),
  closure     = list(directed = FALSE, terms = c("edges", gw("gwesp", 0.5)),                           coef = c(-4.0, 1.0)),
  degree      = list(directed = FALSE, terms = c("edges", gw("gwdegree", 0.5)),                        coef = c(-5.0, 5.0)),
  similarity  = list(directed = FALSE, terms = c("edges", 'absdiff("n1")'),                            coef = c(-2.4, -1.0)),
  homoph_closure = list(directed = FALSE, terms = c("edges", 'nodematch("c4")', gw("gwesp", 0.5)),     coef = c(-4.2, 1.0, 0.8)),
  recip_homoph_closure = list(directed = TRUE, terms = c("edges", "mutual", 'nodematch("c4")', gw("gwesp", 0.5)), coef = c(-4.4, 1.7, 1.0, 0.7)),
  rich_undirected = list(directed = FALSE, terms = c("edges", 'nodematch("c4")', 'absdiff("n1")', gw("gwesp", 0.5), gw("gwdegree", 0.5)),
                         coef = c(-4.1, 1.0, -0.6, 0.8, 1.0)),
  rich_directed = list(directed = TRUE, terms = c("edges", "mutual", 'nodematch("c4")', 'absdiff("n1")', gw("gwesp", 0.5), gw("gwidegree", 0.5)),
                       coef = c(-4.3, 1.6, 0.9, -0.5, 0.6, 1.0))
)
plaus <- list(cat = "department", num = "tenure")
arbit <- list(cat = c("badge_color", "locker_zone"), num = c("id_hash", "ticket_number"))
gloss <- c(
  department = "department is the department the employee works in",
  tenure = "tenure is the number of years with the company (standardized)",
  badge_color = "badge_color is the colour of the ID badge, assigned at random when the card is printed",
  locker_zone = "locker_zone is the locker area, assigned by lottery",
  id_hash = "id_hash is a hash of the employee ID number (standardized) and carries no meaning",
  ticket_number = "ticket_number is the number drawn in the annual staff raffle (standardized)")
naming <- function(cond, uses_c4, uses_n1) {
  if (cond == "neu") return(c(c4 = "group", c3 = "team", n1 = "x", n2 = "score"))
  if (cond == "con") return(c(c4 = if (uses_c4) plaus$cat else arbit$cat[1], c3 = arbit$cat[2],
                              n1 = if (uses_n1) plaus$num else arbit$num[1], n2 = arbit$num[2]))
  c(c4 = arbit$cat[1], c3 = plaus$cat, n1 = arbit$num[1], n2 = plaus$num)   # mis
}
describe <- function(cond, directed, nm) {
  tie <- if (directed) "a directed edge i->j means that employee i regularly asks employee j for work advice"
         else "an undirected edge means that the two employees regularly have lunch together"
  if (cond == "neu") return(paste0("Nodes are synthetic actors and ", if (directed) "a directed edge represents a binary relation from one actor to another. "
    else "an undirected edge represents a binary relation between two actors. ",
    "Each actor has two categorical labels (group, team) and two numeric attributes (x, score). Only graph-derived evidence and the displayed actor attributes are supplied."))
  paste0("Nodes are employees of a mid-sized company and ", tie, ". Recorded employee attributes: ",
         paste(gloss[unname(nm[c("c4", "c3", "n1", "n2")])][order(unname(nm[c("c4", "c3", "n1", "n2")]))], collapse = "; "), ".")
}
universe <- function(directed, nm) {
  a <- c(sprintf('nodematch("%s")', nm["c4"]), sprintf('nodematch("%s")', nm["c3"]), sprintf('absdiff("%s")', nm["n1"]),
         sprintf('absdiff("%s")', nm["n2"]), sprintf('nodecov("%s")', nm["n1"]), sprintf('nodecov("%s")', nm["n2"]))
  a <- a[order(sub('.*"(.*)".*', "\\1", a), a)]      # order by attribute name: position does not reveal the role
  if (directed) c("edges", "mutual", gw("gwesp", 0.5), gw("gwesp", 0.25), gw("gwdsp", 0.5), gw("gwidegree", 0.5), gw("gwodegree", 0.5), a)
  else c("edges", gw("gwesp", 0.5), gw("gwesp", 0.25), gw("gwdsp", 0.5), gw("gwdegree", 0.5), gw("gwdegree", 0.25), a)
}
numeric_summary <- function(x) list(type = "numeric", known_count = length(x), missing_count = 0, mean = mean(x), sd = sd(x), min = min(x), median = median(x), max = max(x))
categorical_summary <- function(x, el) {
  x <- as.character(x); counts <- sort(table(x), decreasing = TRUE); sizes <- as.numeric(counts); nn <- sum(sizes)
  within <- if (nrow(el)) mean(x[el[, 1]] == x[el[, 2]]) else NA_real_
  chance <- sum(sizes * (sizes - 1)) / (nn * (nn - 1))
  list(type = "categorical", known_count = nn, missing_count = 0, level_count = length(counts),
       levels = lapply(seq_along(counts), function(i) list(level = names(counts)[i], count = as.numeric(counts[i]))),
       within_group_edge_fraction = within, expected_chance_within_group_baseline = chance, observed_to_chance_ratio = within / chance)
}
structural <- function(g) {
  directed <- is.directed(g); a <- as.matrix.network.adjacency(g); nn <- nrow(a)
  und <- ((a + t(a)) > 0) * 1; deg <- if (directed) rowSums(a) + colSums(a) else rowSums(a)
  tri <- sum(diag(und %*% und %*% und)) / 6; two <- sum(choose(rowSums(und), 2))
  local <- vapply(seq_len(nn), function(i) { nb <- which(und[i, ] == 1); k <- length(nb); if (k < 2) 0 else sum(und[nb, nb]) / (k * (k - 1)) }, 0)
  comp <- sna::component.dist(und, connected = "weak")
  base <- list(
    degree = list(mean = mean(deg), sd = sd(deg), min = min(deg), median = median(deg), max = max(deg), cv = sd(deg) / mean(deg)),
    closure = list(triangle_count_undirected_collapse = tri, global_transitivity_undirected_collapse = if (two > 0) 3 * tri / two else 0,
                   average_local_transitivity_undirected_collapse = mean(local)),
    components = list(count = length(comp$csize), largest_fraction = max(comp$csize) / nn))
  if (directed) {
    indeg <- colSums(a); outdeg <- rowSums(a)
    base$directed <- list(reciprocity_edge_fraction = sum(a * t(a)) / sum(a),
                          indegree = list(mean = mean(indeg), sd = sd(indeg), max = max(indeg), cv = sd(indeg) / mean(indeg)),
                          outdegree = list(mean = mean(outdeg), sd = sd(outdeg), max = max(outdeg), cv = sd(outdeg) / mean(outdeg)))
  }
  base
}

truth_rows <- list()
for (k in seq_along(settings)) {
  name <- names(settings)[k]; s <- settings[[k]]
  uses_c4 <- any(grepl('"c4"', s$terms)); uses_n1 <- any(grepl('"n1"', s$terms))
  for (r in seq_len(reps)) {
    seed <- base_seed + k * 100L + r
    set.seed(seed)
    g0 <- network.initialize(n, directed = s$directed)
    g0 %v% "c4" <- as.character(rep(1:4, length.out = n))
    g0 %v% "c3" <- as.character(sample(rep(1:3, length.out = n)))
    g0 %v% "n1" <- round(rnorm(n), 2)
    g0 %v% "n2" <- round(rnorm(n), 2)
    theta <- s$coef; theta[1] <- theta[1] - log(n / 120)
    form <- as.formula(paste("g0 ~", paste(s$terms, collapse = " + ")))
    g <- simulate(form, coef = theta, nsim = 1, seed = seed, output = "network",
                  control = control.simulate.formula(MCMC.burnin = 100000 * ceiling((n / 120)^2), MCMC.interval = 10000))
    if (inherits(g, "network.list")) g <- g[[1]]
    el <- as.matrix(as.edgelist(g)); st <- structural(g)
    for (cond in c("neu", "con", "mis")) {
      nm <- naming(cond, uses_c4, uses_n1)
      id <- sprintf("syn3_%s_%s_n%d_%02d_%s", set_name, name, n, r, cond)
      h <- network(as.matrix.network.adjacency(g), directed = s$directed, loops = FALSE)
      for (a in names(nm)) h %v% nm[[a]] <- g %v% a
      saveRDS(h, file.path(exp_dir, "data", "networks", paste0(id, ".rds")))
      node <- list()
      for (a in sort(unname(nm))) { src <- names(nm)[nm == a]
        node[[a]] <- if (src %in% c("c4", "c3")) categorical_summary(g %v% src, el) else numeric_summary(g %v% src) }
      true_terms <- s$terms
      for (a in names(nm)) true_terms <- gsub(sprintf('"%s"', a), sprintf('"%s"', nm[[a]]), true_terms, fixed = TRUE)
      ctx <- list(schema_version = "1.0", dataset = sprintf("network_%05d", (seed * 37L + 11L) %% 100000L),
                  role = "controlled", condition = cond, domain_description = describe(cond, s$directed, nm),
                  basic = list(nodes = n, edges = network.edgecount(g), directed = s$directed, density = network.density(g),
                               isolates = sum(sna::degree(g, cmode = "freeman") == 0)),
                  structural = st,
                  attributes = list(usable_node_covariates = as.list(sort(unname(nm))), usable_edge_covariates = list(),
                                    excluded_nonstructural_fields = list(), node = node),
                  admissible_terms = as.list(universe(s$directed, nm)))
      write_json(ctx, file.path(exp_dir, "data", "contexts", paste0(id, ".json")), pretty = TRUE, auto_unbox = TRUE, null = "null", na = "null", digits = 16)
      truth_rows[[length(truth_rows) + 1L]] <- data.frame(
        network = id, set = set_name, setting = name, condition = cond, nodes = n, replicate = r, seed = seed, directed = s$directed,
        true_terms = paste(true_terms, collapse = " | "), true_coefficients = paste(signif(theta, 6), collapse = ";"),
        edges = network.edgecount(g), density = network.density(g))
    }
    cat(sprintf("%-22s rep %02d n=%d edges=%d density=%.4f\n", name, r, n, network.edgecount(g), network.density(g)))
  }
}
truth <- do.call(rbind, truth_rows)
path <- file.path(exp_dir, "data", sprintf("synthetic3_truth_%s_n%d.csv", set_name, n))
write.csv(truth, path, row.names = FALSE)

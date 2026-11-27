#!/usr/bin/env Rscript
# Rule-based expansion of the admissible term library (protocol ans-p3).
#
# The same rules are applied to every network.  New terms are APPENDED to the
# existing admissible list, so specifications from the old library keep their
# identity.  Every new term must compile against the network (ergm_model).
#
# Rules
#   R1 structural: one more decay (1.0) for every geometrically weighted family present;
#      isolates; undirected: degree(1); directed: idegree(0), odegree(0), twopath,
#      and the three non-transitive directed shared-partner closures (ITP, OSP, ISP).
#   R2 differential homophily: nodematch(a, diff=TRUE) for every categorical attribute
#      that already has a plain nodematch(a) and at most 8 levels.
#   R3 ordinal distance: absdiff(a) for attributes declared ordinal (declared below, from codebooks).
#   R4 dyadic covariates: edgecov() for other relations recorded on the same actors.
# Still excluded everywhere: triangle, k-stars, curved (non-fixed) terms.

options(stringsAsFactors = FALSE, warn = 1)
suppressPackageStartupMessages({ library(ergm); library(network); library(jsonlite) })
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
exp_dir <- normalizePath(file.path(dirname(script_path), ".."))
ctx_dir <- file.path(exp_dir, "data", "contexts"); net_dir <- file.path(exp_dir, "data", "networks")
old_ctx_dir <- file.path(exp_dir, "data", "contexts_p2"); old_net_dir <- file.path(exp_dir, "data", "networks_p2")

real <- c("kapferer", "florentine", "krackhardt", "glasgow_s50", "lazega", "noordin_top", "manufacturing_emails",
          "enron_emails", "faux_mesa", "faux_dixon", "caltech_36", "email_eu_core", "faux_magnolia", "college_msg",
          "bitcoin_alpha", "twitch_ru", "faux_desert", "uk_faculty", "lazega_partners")
if (!dir.exists(old_ctx_dir)) {           # keep the p2 inputs untouched; always rebuild from them
  dir.create(old_ctx_dir); dir.create(old_net_dir)
  for (id in real) {
    file.copy(file.path(ctx_dir, paste0(id, ".json")), old_ctx_dir)
    file.copy(file.path(net_dir, paste0(id, ".rds")), old_net_dir)
  }
}

ordinal <- list(faux_mesa = "Grade", faux_dixon = "grade", faux_magnolia = "Grade", faux_desert = "grade",
                glasgow_s50 = c("alcohol", "drugs", "smoking"), krackhardt = "Level", noordin_top = "educ")

compiles <- function(g, term) {
  env <- new.env(parent = globalenv()); env$g <- g
  !inherits(try(ergm_model(as.formula(paste("g ~", term), env = env)), silent = TRUE), "try-error")
}
canon <- function(t) tolower(gsub("[[:space:]]+", "", t))
overlap <- function(g, m, label, description) {
  a <- as.matrix.network.adjacency(g); diag(m) <- 0
  if (!is.directed(g)) m <- ((m + t(m)) > 0) * 1
  dy <- if (is.directed(g)) nrow(a) * (nrow(a) - 1) else nrow(a) * (nrow(a) - 1) / 2
  div <- if (is.directed(g)) 1 else 2
  list(name = label, type = "binary dyadic covariate", description = description,
       covariate_ties = sum(m) / div, covariate_density = sum(m) / div / dy,
       share_of_network_ties_with_covariate_tie = sum(a * m) / sum(a),
       share_of_covariate_ties_with_network_tie = sum(a * m) / sum(m))
}

# ---- networks that gain dyadic covariates (R4) ---------------------------------------
layers <- list()
add_layer <- function(g, id, name, m, description) {
  g %n% name <- m
  layers[[id]] <<- c(layers[[id]], list(overlap(g, m, name, description)))
  g
}
prepare_network <- function(id) {
  g <- readRDS(file.path(old_net_dir, paste0(id, ".rds")))
  if (id == "florentine") {
    data(florentine, package = "ergm", envir = environment())
    stopifnot(identical(g %v% "vertex.names", flobusiness %v% "vertex.names"))
    g <- add_layer(g, id, "business", as.matrix.network.adjacency(flobusiness), "business ties between the same families")
  }
  if (id == "krackhardt") {
    suppressPackageStartupMessages(library(igraph))
    e <- new.env(); data(list = c("krack_advice", "krack_friend", "krack_report"), package = "concorR", envir = e)
    adv <- as.matrix(igraph::as_adjacency_matrix(igraph::upgrade_graph(e$krack_advice)))
    stopifnot(all(adv == as.matrix.network.adjacency(g)))            # same vertex order as the analysed advice network
    fr <- as.matrix(igraph::as_adjacency_matrix(igraph::upgrade_graph(e$krack_friend)))
    rp <- as.matrix(igraph::as_adjacency_matrix(igraph::upgrade_graph(e$krack_report)))
    detach("package:igraph")
    g <- add_layer(g, id, "friendship", fr, "i names j as a friend")
    g <- add_layer(g, id, "reports_to", rp, "i formally reports to j")
    g <- add_layer(g, id, "supervises", t(rp), "j formally reports to i")
  }
  if (id == "lazega") {
    # The WSDM version pooled advice, co-work and friendship into one tie. The analysed relation is now
    # advice; co-work and friendship become dyadic covariates.
    layer <- function(a) { m <- matrix(0, network.size(g), network.size(g)); el <- as.matrix(as.edgelist(g))
      v <- get.edge.attribute(g, a); keep <- !is.na(v) & v != 0; m[el[keep, , drop = FALSE]] <- 1; m }
    adv <- layer("advice"); cow <- layer("coworker"); fri <- layer("friendship")
    h <- network(adv, directed = TRUE, loops = FALSE)
    for (a in setdiff(list.vertex.attributes(g), c("na", "vertex.names"))) h %v% a <- g %v% a
    g <- h
    g <- add_layer(g, id, "coworker", cow, "i names j as a co-worker on cases")
    g <- add_layer(g, id, "friendship", fri, "i names j as a friend outside work")
  }
  g
}

descriptions <- c(
  florentine = "Nodes are elite Florentine families and an undirected edge records a marriage tie between two families. Business ties between the same families are available as a dyadic covariate. Wealth, priorates, and total recorded ties are numeric family attributes.",
  krackhardt = "Nodes are managers in a high-technology firm and a directed edge i->j records that manager i goes to manager j for advice. Friendship nominations and the formal reporting line among the same managers are available as dyadic covariates. Age, tenure, level, and department are observed organizational attributes.",
  lazega = "Nodes are lawyers in a law firm and a directed edge i->j records that lawyer i goes to lawyer j for professional advice. Co-work and friendship nominations among the same lawyers are available as dyadic covariates. Observed attributes include office, practice, status, gender, school, age, seniority, and years at the firm."
)

report <- list()
for (id in real) {
  ctx <- fromJSON(file.path(old_ctx_dir, paste0(id, ".json")), simplifyVector = FALSE)
  g <- prepare_network(id)
  old_terms <- unlist(ctx$admissible_terms, use.names = FALSE)
  directed <- is.directed(g)
  fam <- sub("\\(.*$", "", canon(old_terms))
  new <- character()
  # R1
  for (f in intersect(c("gwesp", "gwdsp", "gwdegree", "gwidegree", "gwodegree"), fam)) new <- c(new, sprintf("%s(decay=1, fixed=TRUE)", f))
  new <- c(new, "isolates")
  new <- c(new, if (directed) c("idegree(0)", "odegree(0)", "twopath",
                                sprintf('dgwesp(decay=0.5, fixed=TRUE, type="%s")', c("ITP", "OSP", "ISP"))) else "degree(1)")
  # R2
  for (t in old_terms[grepl('^nodematch\\("[^"]+"\\)$', gsub("[[:space:]]+", "", old_terms))]) {
    a <- sub('^nodematch\\("([^"]+)"\\)$', "\\1", gsub("[[:space:]]+", "", t))
    if (length(unique(na.omit(g %v% a))) <= 8) new <- c(new, sprintf('nodematch("%s", diff=TRUE)', a))
  }
  # R3
  for (a in ordinal[[id]]) new <- c(new, sprintf('absdiff("%s")', a))
  # R4
  for (l in layers[[id]]) new <- c(new, sprintf('edgecov("%s")', l$name))
  new <- new[!(canon(new) %in% canon(old_terms))]
  new <- new[!duplicated(canon(new))]
  ok <- vapply(new, function(t) compiles(g, t), logical(1))
  terms <- c(old_terms, new[ok])

  if (id == "lazega") {      # relation redefined: recompute the descriptive evidence
    suppressPackageStartupMessages(library(igraph))
    el <- as.matrix(as.edgelist(g)); n <- network.size(g)
    ig <- graph_from_data_frame(data.frame(from = as.character(el[, 1]), to = as.character(el[, 2])), directed = TRUE,
                                vertices = data.frame(name = as.character(seq_len(n))))
    deg <- igraph::degree(ig, mode = "all"); indeg <- igraph::degree(ig, mode = "in"); outdeg <- igraph::degree(ig, mode = "out")
    und <- as.undirected(ig, mode = "collapse")
    ctx$basic <- list(nodes = n, edges = network.edgecount(g), directed = TRUE, density = network.density(g), isolates = sum(deg == 0))
    ctx$structural <- list(
      degree = list(mean = mean(deg), sd = sd(deg), min = min(deg), median = median(deg), max = max(deg), cv = sd(deg) / mean(deg)),
      closure = list(triangle_count_undirected_collapse = sum(count_triangles(und)) / 3,
                     global_transitivity_undirected_collapse = transitivity(und, type = "global", isolates = "zero"),
                     average_local_transitivity_undirected_collapse = transitivity(und, type = "average", isolates = "zero")),
      components = list(count = components(ig, mode = "weak")$no, largest_fraction = max(components(ig, mode = "weak")$csize) / n),
      directed = list(reciprocity_edge_fraction = reciprocity(ig),
                      indegree = list(mean = mean(indeg), sd = sd(indeg), max = max(indeg), cv = sd(indeg) / mean(indeg)),
                      outdegree = list(mean = mean(outdeg), sd = sd(outdeg), max = max(outdeg), cv = sd(outdeg) / mean(outdeg))))
    for (a in names(ctx$attributes$node)) if (identical(ctx$attributes$node[[a]]$type, "categorical")) {
      x <- as.character(g %v% a); within <- mean(x[el[, 1]] == x[el[, 2]])
      ctx$attributes$node[[a]]$within_group_edge_fraction <- within
      chance <- ctx$attributes$node[[a]]$expected_chance_within_group_baseline
      ctx$attributes$node[[a]]$observed_to_chance_ratio <- within / chance
    }
    detach("package:igraph")
  }
  if (!is.null(descriptions[id]) && !is.na(descriptions[id])) ctx$domain_description <- unname(descriptions[id])
  ctx$attributes$usable_edge_covariates <- lapply(layers[[id]], function(l) l$name)
  if (length(layers[[id]])) ctx$attributes$dyadic <- setNames(layers[[id]], vapply(layers[[id]], function(l) l$name, ""))
  if (length(ordinal[[id]])) ctx$attributes$ordinal_attributes <- as.list(ordinal[[id]])
  ctx$admissible_terms <- as.list(terms)
  ctx$library_version <- "p3"
  saveRDS(g, file.path(net_dir, paste0(id, ".rds")))
  write_json(ctx, file.path(ctx_dir, paste0(id, ".json")), pretty = TRUE, auto_unbox = TRUE, null = "null", na = "null", digits = 16)
  report[[id]] <- data.frame(network = id, old = length(old_terms), added = sum(ok), new_total = length(terms),
                             rejected = paste(new[!ok], collapse = "; "), added_terms = paste(new[ok], collapse = "; "))
  cat(sprintf("%-22s %2d -> %2d  (+%d)%s\n", id, length(old_terms), length(terms), sum(ok),
              if (any(!ok)) paste0("   did not compile: ", paste(new[!ok], collapse = "; ")) else ""))
}
write.csv(do.call(rbind, report), file.path(exp_dir, "analysis", "development", "library_p3_report.csv"), row.names = FALSE)

#!/usr/bin/env Rscript
# Second batch of test networks (PROTOCOL change log 2026-11-17, entries 11:05, 11:14, 11:17).
#   karate           igraphdata::karate                              Zachary's karate club
#   vdbunt_students  networkDynamicData::vanDeBunt_students          last measurement, ratings 1-2 (friend or best friend)
#   chemnet          btergm 1.11.1 chemnet (pol)                     scito, scifrom, infrep as dyadic covariates
#   swiss_coauthor   btergm 1.11.1 ch_coaut + ch_nodeattr            co-authorship, weight > 0
#   addhealth_c3     amen 1.4.5 addhealthc3                          nomination intensity > 0
#   french_blogs     sand 2.0.0 fblog
#   mcfarland_c508   NetData 0.3 studentnets.peerinfl, classroom 508 semester-1 friend nominations
# Source packages are unpacked under data/external/batch2_src; only their data files are read.
#
# This script writes ONLY these seven networks. The base library comes from the original generator
# (stage1_candidate_library.R), exactly as in add_networks_p5.R; rules R1-R4 of build_library.R are then
# applied with the same code. Nothing belonging to an existing network is rebuilt or touched.
#
#   Rscript code/add_networks_batch2.R

options(stringsAsFactors = FALSE, warn = 1)
suppressPackageStartupMessages({ library(ergm); library(network); library(networkDynamic); library(jsonlite) })
script_path <- sub("^--file=", "", grep("^--file=", commandArgs(FALSE), value = TRUE))
exp_dir <- normalizePath(file.path(dirname(script_path), ".."))
root <- normalizePath(file.path(exp_dir, "..", ".."))
source(file.path(root, "stage1_candidate_library.R"))
src <- file.path(exp_dir, "data", "external", "batch2_src")
base_ctx <- file.path(exp_dir, "data", "contexts_p2"); base_net <- file.path(exp_dir, "data", "networks_p2")
ctx_dir <- file.path(exp_dir, "data", "contexts"); net_dir <- file.path(exp_dir, "data", "networks")
ld <- function(f) { e <- new.env(); suppressWarnings(load(file.path(src, f), envir = e)); e }

dropped <- list()
# Attribute conventions (change log 11:17, point 7): categorical missing -> level "Missing"; numeric with missing -> not used.
set_attr <- function(g, id, name, v) {
  if (is.factor(v)) v <- as.character(v)
  if (all(is.na(v))) { dropped[[id]] <<- c(dropped[[id]], paste0(name, " (all missing)")); return(g) }
  if (anyNA(v)) {
    if (classify_attribute(v)$classification == "categorical") { v <- as.character(v); v[is.na(v)] <- "Missing" }
    else { dropped[[id]] <<- c(dropped[[id]], paste0(name, " (numeric with missing values)")); return(g) }
  }
  g %v% name <- v
  g
}
from_matrix <- function(m, directed) {
  m <- (unname(as.matrix(m)) > 0) * 1; m[is.na(m)] <- 0; diag(m) <- 0
  if (!directed) stopifnot(isSymmetric(m))
  network(m, directed = directed, loops = FALSE)
}

nets <- list(); desc <- list(); layer_mats <- list(); ordinal <- list()

# ---- karate ------------------------------------------------------------------------------
e <- new.env(); data(karate, package = "igraphdata", envir = e); k <- igraph::upgrade_graph(e$karate)
g <- from_matrix(as.matrix(igraph::as_adjacency_matrix(k)), FALSE)
g <- set_attr(g, "karate", "Faction", igraph::V(k)$Faction)
nets$karate <- g
desc$karate <- "Nodes are members of a university karate club and an undirected edge records that two members interacted with each other outside the club. The faction each member belonged to is the observed attribute."

# ---- van de Bunt students: last measurement, ratings 1 (best friend) and 2 (friend) ---------
e <- new.env(); data(vanDeBunt_students, package = "networkDynamicData", envir = e); vb <- e$vanDeBunt_students
last <- max(get.change.times(vb))
s <- network.collapse(vb, at = last)
el <- as.matrix.network.edgelist(s); rel <- get.edge.attribute(s, "relation_type")
m <- matrix(0, network.size(vb), network.size(vb)); keep <- !is.na(rel) & rel %in% c(1, 2); m[el[keep, , drop = FALSE]] <- 1
cat(sprintf("vdbunt: last measurement at t = %s; ratings at that time: %s\n", last, paste(names(table(rel)), table(rel), sep = ":", collapse = " ")))
dc <- ld("amen_1.4.5/amen/data/dutchcollege.RData")$dutchcollege          # same data in amen: 3 = friendship, 4 = best friends
chk <- (dc$Y[, , dim(dc$Y)[3]] >= 3) * 1; chk[is.na(chk)] <- 0
cat(sprintf("vdbunt: %d ties; the copy in amen::dutchcollege gives %d ties at its last wave; identical matrix: %s\n", sum(m), sum(chk), identical(unname(m), unname(chk))))
stopifnot(sum(m) == sum(chk))
g <- from_matrix(m, TRUE)
for (a in c("gender", "program", "smoking")) g <- set_attr(g, "vdbunt_students", a, vb %v% a)
nets$vdbunt_students <- g; ordinal$vdbunt_students <- "program"
desc$vdbunt_students <- "Nodes are first-year university students who started the same study together and a directed edge i->j records that, at the last of seven measurement occasions, student i rated the relationship with student j as a friendship or a best friendship. Gender, study program (two-, three-, or four-year), and smoking are observed student attributes."

# ---- chemnet -----------------------------------------------------------------------------
e <- ld("btergm_1.11.1/btergm/data/chemnet.rda")
stopifnot(identical(rownames(e$pol), rownames(e$types)), identical(rownames(e$pol), rownames(e$intpos)),
          identical(rownames(e$pol), rownames(e$scito)), identical(rownames(e$pol), rownames(e$scifrom)), identical(rownames(e$pol), rownames(e$infrep)))
g <- from_matrix(e$pol, TRUE)
g <- set_attr(g, "chemnet", "type", e$types$type)
for (j in colnames(e$intpos)) g <- set_attr(g, "chemnet", j, as.numeric(e$intpos[, j]))
nets$chemnet <- g; ordinal$chemnet <- colnames(e$intpos)
layer_mats$chemnet <- list(
  list(name = "scito", m = e$scito, description = "i reports sending scientific or technical information to j"),
  list(name = "scifrom", m = e$scifrom, description = "i reports receiving scientific or technical information from j"),
  list(name = "infrep", m = e$infrep, description = "i names j as particularly influential"))
desc$chemnet <- "Nodes are organizations involved in German toxic chemicals policy making in the 1980s and a directed edge i->j records that organization i reports exchanging political or strategic information with organization j. Scientific or technical information sent, scientific or technical information received, and influence reputation nominations among the same organizations are available as dyadic covariates. Organization type (government, interest group, international organization, political party, scientific organization) and the position of each organization on six policy issues (coded -1, 0, or 1) are observed attributes."

# ---- Swiss political science co-authorship ------------------------------------------------------
e <- ld("btergm_1.11.1/btergm/data/ch_coauthor.RData")
stopifnot(identical(rownames(e$ch_coaut), rownames(e$ch_nodeattr)))
g <- from_matrix(e$ch_coaut, FALSE)
for (a in setdiff(colnames(e$ch_nodeattr), "chairtitle")) g <- set_attr(g, "swiss_coauthor", a, e$ch_nodeattr[[a]])
dropped$swiss_coauthor <- c(dropped$swiss_coauthor, "chairtitle (free text)")
nets$swiss_coauthor <- g
desc$swiss_coauthor <- "Nodes are political scientists (professors and post-doctoral researchers) at Swiss universities and research institutes in 2013 and an undirected edge records that two researchers co-authored at least one publication. Indicators of institutional affiliation and of city, academic status, gender, publication counts, and the shares of publication types and publication languages are observed researcher attributes."

# ---- Add Health community 3 ---------------------------------------------------------------------
a3 <- ld("amen_1.4.5/amen/data/addhealthc3.RData")$addhealthc3
stopifnot(nrow(a3$Y) == nrow(a3$X))
g <- from_matrix(a3$Y, TRUE)
for (a in colnames(a3$X)) g <- set_attr(g, "addhealth_c3", a, as.numeric(a3$X[, a]))
nets$addhealth_c3 <- g; ordinal$addhealth_c3 <- "grade"
desc$addhealth_c3 <- "Nodes are students in one school community of a United States adolescent health survey and a directed edge i->j records that student i nominates student j as a friend. Sex, race, and grade are observed student attributes."

# ---- French political blogs ---------------------------------------------------------------------
fb <- igraph::upgrade_graph(ld("sand_2.0.0/sand/data/fblog.rda")$fblog)
g <- from_matrix(as.matrix(igraph::as_adjacency_matrix(fb)), FALSE)
g <- set_attr(g, "french_blogs", "PolParty", trimws(igraph::V(fb)$PolParty))
nets$french_blogs <- g
desc$french_blogs <- "Nodes are French political blogs observed on one day in October 2006 and an undirected edge records a hyperlink between two blogs. The political party each blog is affiliated with is the observed attribute."

# ---- McFarland classroom 508 (semester 1) -------------------------------------------------------
e <- ld("NetData_0.3/NetData/data/studentnets.peerinfl.rda")
at <- e$attitudes[e$attitudes$cls_id == 508 & e$attitudes$sem_id == 1, ]; at <- at[order(at$std_id), ]
ed <- e$sem1[e$sem1$cls_id == 508, ]
stopifnot(!anyDuplicated(at$std_id), all(c(ed$std_id, ed$alter_id) %in% at$std_id))
m <- matrix(0, nrow(at), nrow(at)); m[cbind(match(ed$std_id, at$std_id), match(ed$alter_id, at$std_id))] <- 1
g <- from_matrix(m, TRUE)
for (a in setdiff(colnames(at), c("std_id", "sem_id", "cls_id"))) g <- set_attr(g, "mcfarland_c508", a, at[[a]])
nets$mcfarland_c508 <- g; ordinal$mcfarland_c508 <- c("tlks", "tlkt", "like_c", "egrd", "jgrd", "sub", "tot", "frn", "cmt", "tch", "chal")
desc$mcfarland_c508 <- "Nodes are students in one high-school classroom and a directed edge i->j records that student i lists student j among up to five friends. Answers to a classroom survey are the observed student attributes: how often the student socializes in class (tlks), how often that talk is about classroom work (tlkt), how much the student likes the class (like_c), the expected grade (egrd), whether that grade is better or worse than usual (jgrd), liking of the subject (sub), liking of the way the course is taught (tot), how interesting the student finds friends in the class (frn) and classmates (cmt), liking of the teacher (tch), how challenging the class is (chal), and whether the student had this teacher before (prev)."

existing <- c("kapferer", "florentine", "krackhardt", "glasgow_s50", "lazega", "noordin_top", "manufacturing_emails", "enron_emails",
              "faux_mesa", "faux_dixon", "caltech_36", "email_eu_core", "faux_magnolia", "college_msg", "bitcoin_alpha", "twitch_ru",
              "faux_desert", "uk_faculty", "lazega_partners")
stopifnot(!any(names(nets) %in% existing))

# ---- the same helpers as add_networks_p5.R ------------------------------------------------------------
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
# ---- the same helpers as build_library.R ----------------------------------------------------------------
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

report <- list()
for (id in names(nets)) {
  g <- nets[[id]]; n <- network.size(g)
  # --- base version (as add_networks_p5.R) ---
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
  ctx <- list(schema_version = "1.0", dataset = id, role = "test_batch2", domain_description = desc[[id]],
              basic = list(nodes = n, edges = network.edgecount(g), directed = network::is.directed(g), density = network.density(g),
                           isolates = sum(igraph::degree(ig, mode = "all") == 0)),
              structural = structural(g, ig),
              attributes = list(usable_node_covariates = as.list(attrs), usable_edge_covariates = list(),
                                excluded_nonstructural_fields = list(), node = node),
              admissible_terms = as.list(terms))
  saveRDS(g, file.path(base_net, paste0(id, ".rds")))
  write_json(ctx, file.path(base_ctx, paste0(id, ".json")), pretty = TRUE, auto_unbox = TRUE, null = "null", na = "null", digits = 16)

  # --- expansion R1-R4 (as build_library.R) ---
  layers <- list()
  for (l in layer_mats[[id]]) { mm <- (unname(as.matrix(l$m)) > 0) * 1; diag(mm) <- 0; g %n% l$name <- mm
    layers <- c(layers, list(overlap(g, mm, l$name, l$description))) }
  old_terms <- terms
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
  for (l in layers) new <- c(new, sprintf('edgecov("%s")', l$name))
  new <- new[!(canon(new) %in% canon(old_terms))]
  new <- new[!duplicated(canon(new))]
  ok <- vapply(new, function(t) compiles(g, t), logical(1))
  terms <- c(old_terms, new[ok])
  ctx$attributes$usable_edge_covariates <- lapply(layers, function(l) l$name)
  if (length(layers)) ctx$attributes$dyadic <- setNames(layers, vapply(layers, function(l) l$name, ""))
  if (length(ordinal[[id]])) ctx$attributes$ordinal_attributes <- as.list(ordinal[[id]])
  ctx$admissible_terms <- as.list(terms)
  ctx$library_version <- "p3"
  saveRDS(g, file.path(net_dir, paste0(id, ".rds")))
  write_json(ctx, file.path(ctx_dir, paste0(id, ".json")), pretty = TRUE, auto_unbox = TRUE, null = "null", na = "null", digits = 16)
  report[[id]] <- data.frame(network = id, nodes = n, edges = network.edgecount(g), directed = directed, density = round(network.density(g), 4),
                             attributes = length(attrs), base_terms = length(old_terms), added = sum(ok), terms = length(terms),
                             did_not_compile = paste(new[!ok], collapse = "; "), attributes_not_used = paste(dropped[[id]], collapse = "; "))
  cat(sprintf("%-16s nodes=%d edges=%d directed=%s attrs=%d terms %d -> %d%s\n", id, n, network.edgecount(g), directed, length(attrs),
              length(old_terms), length(terms), if (any(!ok)) paste0("   did not compile: ", paste(new[!ok], collapse = "; ")) else ""))
}
write.csv(do.call(rbind, report), file.path(exp_dir, "analysis", "development", "library_batch2_report.csv"), row.names = FALSE)
write_json(list(batch = 2, protocol_id = "ans-p5", decided = "2026-11-17", networks = names(nets)),
           file.path(exp_dir, "data", "batch2_networks.json"), pretty = TRUE, auto_unbox = TRUE)

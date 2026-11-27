#!/usr/bin/env Rscript
# Goodness-of-fit simulation for the case-study figure: the model reported by the first Forge run on the Lazega
# partners network, at the estimates of the final evaluation (first set of evaluation seeds).
#   Rscript lazega_gof_sim.R lazega_partners_network.json lazega_run1_final_eval.json out.json
# Simulates 500 networks (5 x 100, MCMC burn-in 2,000,000, interval 20,000, as in the final evaluation) and writes
# the observed and simulated distributions of degree, edgewise shared partners and geodesic distance.
suppressPackageStartupMessages({ library(ergm); library(network); library(sna); library(jsonlite) })
a <- commandArgs(TRUE)
net <- fromJSON(a[1], simplifyVector = FALSE); ev <- fromJSON(a[2])
n <- length(net$nodes)
el <- do.call(rbind, lapply(net$edges, function(e) as.integer(unlist(e))))
g <- network.initialize(n, directed = FALSE); add.edges(g, el[, 1], el[, 2])
for (att in c("Office", "Practice")) set.vertex.attribute(g, att, sapply(net$nodes, function(v) as.character(v[[att]])))
f <- g ~ edges + gwesp(0.5, fixed = TRUE) + nodematch("Office") + nodefactor("Office") + nodematch("Practice")
obs_stats <- summary(f)
theta <- unlist(ev$s1$coefficients)[names(obs_stats)]
stopifnot(!any(is.na(theta)), network.edgecount(g) == 115)
set.seed(20261126)
sims <- simulate(f, coef = theta, nsim = 500, seed = 20261126,
                 control = control.simulate.formula(MCMC.burnin = 2e6, MCMC.interval = 2e4))
dist_counts <- function(x) {            # dyads at each geodesic distance 1..n-1, and unreachable
  d <- geodist(x, inf.replace = Inf)$gdist; d <- d[upper.tri(d)]
  c(sapply(1:(n - 1), function(k) sum(d == k)), sum(is.infinite(d)))
}
one <- function(x) list(degree = as.integer(summary(x ~ degree(0:(n - 1)))), esp = as.integer(summary(x ~ esp(0:(n - 2)))),
                        distance = as.integer(dist_counts(x)))
o <- one(g); s <- lapply(sims, one)
mat <- function(k) do.call(rbind, lapply(s, `[[`, k))
out <- list(note = "500 networks simulated with ergm from the reported model at the final-evaluation estimates (seed set 1); MCMC burn-in 2e6, interval 2e4",
            ergm_version = as.character(packageVersion("ergm")), terms = names(obs_stats), coefficients = as.numeric(theta),
            observed = o, simulated_mean_stats = as.numeric(colMeans(attr(sims, "stats"))),
            simulated = list(degree = mat("degree"), esp = mat("esp"), distance = mat("distance")))
write_json(out, a[3], auto_unbox = TRUE, digits = 8)
cat("observed stats:  ", round(obs_stats, 2), "\nsimulated means: ", round(colMeans(attr(sims, "stats")), 2), "\n")

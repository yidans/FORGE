# Reference models and oracle under S_eval-L

Description only. Order: adequate models by BIC, then usable-but-inadequate models by max|z|, unusable last (PROTOCOL 2/6c). A model counts as usable or adequate only if it is so under both seed blocks.

## 1. Reference models

**lazega_partners** — published model (PROTOCOL section 7): `edges + gwesp(0.5) + nodematch("Office") + nodematch("Practice")` → adequate, max\|z\| 2.05, BIC 513.6

| method | b | reported models better than / equal to / worse than the reference (5 repetitions) | reported model, median |
|---|---|---|---|
| Forge | 7 | 5 / 0 / 0 | 5/5 adequate, median BIC 502.0 |
| Forge | 12 | 5 / 0 / 0 | 5/5 adequate, median BIC 502.0 |
| stepwise | 7 | 0 / 0 / 5 | 2/5 adequate, median BIC 533.9 |
| stepwise | 12 | 0 / 0 / 5 | 5/5 adequate, median BIC 533.9 |
| hill-climb from null | 7 | 0 / 0 / 5 | 2/5 adequate, median BIC 534.1 |
| hill-climb from null | 12 | 0 / 0 / 5 | 2/5 adequate, median BIC 531.7 |
| random local search | 7 | 0 / 0 / 5 | 5/5 adequate, median BIC 561.6 |
| random local search | 12 | 0 / 0 / 5 | 5/5 adequate, median BIC 539.6 |
| random | 7 | 0 / 0 / 5 | 4/5 adequate, median BIC 562.4 |
| random | 12 | 0 / 0 / 5 | 4/5 adequate, median BIC 555.8 |
| TPE | 7 | 0 / 0 / 5 | 5/5 adequate, median BIC 533.9 |
| TPE | 12 | 0 / 0 / 5 | 4/5 adequate, median BIC 529.1 |

**faux_magnolia** — generating model (ergm documentation; 6 terms): `edges + gwesp(0.25) + nodematch("Sex") + nodematch("Grade", diff=TRUE) + nodematch("Race", diff=TRUE) + absdiff("Grade")` → usable, not adequate, max\|z\| 10.71, no BIC (infinite coefficient)

| method | b | reported models better than / equal to / worse than the reference (5 repetitions) | reported model, median |
|---|---|---|---|
| Forge | 7 | 2 / 0 / 3 | 0/5 adequate, median max\|z\| 10.22 |
| Forge | 12 | 0 / 0 / 5 | 0/5 adequate, none usable |
| stepwise | 7 | 0 / 0 / 5 | 0/5 adequate, median max\|z\| 14.03 |
| stepwise | 12 | 0 / 0 / 5 | 0/5 adequate, median max\|z\| 14.03 |
| hill-climb from null | 7 | 1 / 0 / 4 | 0/5 adequate, median max\|z\| 15.88 |
| hill-climb from null | 12 | 1 / 0 / 4 | 0/5 adequate, median max\|z\| 15.88 |
| random local search | 7 | 0 / 0 / 5 | 0/5 adequate, median max\|z\| 164.75 |
| random local search | 12 | 1 / 0 / 4 | 0/5 adequate, median max\|z\| 17.96 |
| random | 7 | 1 / 0 / 4 | 0/5 adequate, median max\|z\| 20.79 |
| random | 12 | 1 / 0 / 4 | 0/5 adequate, median max\|z\| 15.88 |
| TPE | 7 | 1 / 0 / 4 | 0/5 adequate, median max\|z\| 89.76 |
| TPE | 12 | 2 / 0 / 3 | 0/5 adequate, median max\|z\| 14.07 |

**faux_mesa** — generating model (ergm documentation; 10 terms, above the search cap of 8): `edges + nodefactor("Grade") + nodefactor("Race") + nodematch("Sex") + nodefactor("Sex") + gwesp(1) + gwdsp(1) + gwdegree(1) + nodematch("Grade", diff=TRUE) + nodematch("Race", diff=TRUE)` → unusable (OK / DENSITY_REJECT)

| method | b | reported models better than / equal to / worse than the reference (5 repetitions) | reported model, median |
|---|---|---|---|
| Forge | 7 | 5 / 0 / 0 | 5/5 adequate, median BIC 1764.7 |
| Forge | 12 | 5 / 0 / 0 | 5/5 adequate, median BIC 1764.7 |
| stepwise | 7 | 5 / 0 / 0 | 1/5 adequate, median BIC 1993.0 |
| stepwise | 12 | 5 / 0 / 0 | 3/5 adequate, median BIC 1993.0 |
| hill-climb from null | 7 | 5 / 0 / 0 | 2/5 adequate (1 without BIC), median BIC 1771.1 |
| hill-climb from null | 12 | 5 / 0 / 0 | 1/5 adequate, median BIC 1785.2 |
| random local search | 7 | 4 / 1 / 0 | 1/5 adequate (1 without BIC), median max\|z\| 21.90 |
| random local search | 12 | 5 / 0 / 0 | 2/5 adequate (1 without BIC), median BIC 1799.5 |
| random | 7 | 4 / 1 / 0 | 1/5 adequate, median BIC 1813.2 |
| random | 12 | 4 / 1 / 0 | 3/5 adequate, median BIC 1817.1 |
| TPE | 7 | 4 / 1 / 0 | 3/5 adequate, median BIC 1813.1 |
| TPE | 12 | 5 / 0 / 0 | 5/5 adequate, median BIC 1814.0 |

Not evaluated: the Faux Dixon and Faux Desert generating models (ergm documentation) need `idegree(0:1)`, `odegree(0:1)`, `gwesp(0.1)` and the constraint `bd(maxout=10)`, none of which the library can express.

## 2. Oracle: every specification of the network

### florentine: 36248 specifications, 36248 evaluated under both seed blocks

Usable: 35675 (98.4%). Adequate: 35629 (98.3%). Best under the 6c order: `edges + nodecov("priorates") + edgecov("business")` → adequate, max\|z\| 1.79, BIC 99.4.

| method | b | repetitions | reported model adequate | median BIC gap to the best model (adequate ones) | median percentile among all specifications (0 = best) | repetitions that found the best model |
|---|---|---|---|---|---|---|
| Forge | 7 | 5 | 5 | 1.9 | 0.0 | 2 |
| Forge | 12 | 5 | 5 | 0.0 | 0.0 | 3 |
| stepwise | 7 | 5 | 5 | 9.9 | 0.5 | 0 |
| stepwise | 12 | 5 | 5 | 5.5 | 0.1 | 0 |
| hill-climb from null | 7 | 5 | 5 | 9.9 | 0.5 | 0 |
| hill-climb from null | 12 | 5 | 5 | 1.9 | 0.0 | 0 |
| random local search | 7 | 5 | 5 | 12.9 | 1.7 | 0 |
| random local search | 12 | 5 | 5 | 12.9 | 1.7 | 1 |
| random | 7 | 5 | 5 | 13.3 | 1.9 | 0 |
| random | 12 | 5 | 5 | 13.1 | 1.7 | 0 |
| TPE | 7 | 5 | 5 | 6.6 | 0.1 | 0 |
| TPE | 12 | 5 | 5 | 6.6 | 0.1 | 0 |

### kapferer: 512 specifications, 512 evaluated under both seed blocks

Usable: 139 (27.1%). Adequate: 102 (19.9%). Best under the 6c order: `edges + gwesp(1)` → adequate, max\|z\| 2.61, BIC 707.4.

| method | b | repetitions | reported model adequate | median BIC gap to the best model (adequate ones) | median percentile among all specifications (0 = best) | repetitions that found the best model |
|---|---|---|---|---|---|---|
| Forge | 7 | 5 | 5 | 22.3 | 11.5 | 0 |
| Forge | 12 | 5 | 5 | 13.9 | 6.1 | 0 |
| stepwise | 7 | 5 | 2 | 0.0 | 21.1 | 2 |
| stepwise | 12 | 5 | 5 | 0.0 | 0.0 | 5 |
| hill-climb from null | 7 | 5 | 3 | 16.3 | 10.7 | 1 |
| hill-climb from null | 12 | 5 | 4 | 0.0 | 0.0 | 3 |
| random local search | 7 | 5 | 3 | 10.5 | 15.2 | 1 |
| random local search | 12 | 5 | 5 | 13.9 | 6.1 | 1 |
| random | 7 | 5 | 3 | 9.7 | 10.7 | 1 |
| random | 12 | 5 | 3 | 0.0 | 2.3 | 2 |
| TPE | 7 | 5 | 3 | 8.2 | 12.9 | 1 |
| TPE | 12 | 5 | 4 | 8.2 | 1.8 | 1 |


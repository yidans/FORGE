# Florentine and Kapferer: local optima under single edits (exhaustive S_eval-L evaluation)

Post hoc (rules written before the run: `paper_summaries_spec_2026-11-17.md`, section D). Development networks; description only. Order: PROTOCOL 2/6c (adequate models by BIC, then usable models by max|z|, unusable last), a model usable or adequate only if so under both seed blocks. A single edit adds, removes or replaces one term and stays in the specification space (`space.py`). A specification is a **local optimum** when no single edit gives a strictly better model; an **improving path** is a sequence of single edits each strictly better than the model before it. All search methods accept an edit only when it is strictly better, so a run that sits on a local optimum other than the best model cannot leave it.

## florentine

36248 specifications, 35675 usable, 35629 adequate with a BIC. Best model: `edges + nodecov("priorates") + edgecov("business")`. Single edits per specification: median 67 (range 19–97).

| quantity | count |
|---|---|
| usable specifications that are local optima | 2 of 35675 |
| of these, not the best model | 1 |
| usable specifications with an improving path to the best model | 35673 of 35675 (100.0%) |
| usable specifications from which steepest ascent (always the best single edit) ends at the best model | 31387 of 35675 (88.0%) |
| all specifications (unusable ones included) with an improving path to the best model | 36246 of 36248 |

Local optima other than the best model (best first; at most 12 shown):

- `edges + nodecov("priorates") + nodecov("totalties") + gwdegree(1) + isolates + degree(1) + edgecov("business")`: adequate, BIC 109.8 (BIC gap to the best model 10.4)

| method | fits | runs | reported model is the best model | is a local optimum | local optimum but not the best model | strictly better single edits available (median) | improving path to the best model exists | steepest ascent from it ends at the best model |
|---|---|---|---|---|---|---|---|---|
| Forge | 7 | 5 | 2 | 2 | 0 | 1 | 5 | 5 |
| Forge | 12 | 5 | 3 | 3 | 0 | 0 | 5 | 5 |
| stepwise | 7 | 5 | 0 | 0 | 0 | 2 | 5 | 5 |
| stepwise | 12 | 5 | 0 | 0 | 0 | 2 | 5 | 5 |
| stepwise | 50 | 5 | 5 | 5 | 0 | 0 | 5 | 5 |
| hill-climb from null | 7 | 5 | 0 | 0 | 0 | 2 | 5 | 5 |
| hill-climb from null | 12 | 5 | 0 | 0 | 0 | 1 | 5 | 5 |
| hill-climb from null | 50 | 5 | 4 | 4 | 0 | 0 | 5 | 5 |
| random local search | 7 | 5 | 0 | 0 | 0 | 13 | 5 | 5 |
| random local search | 12 | 5 | 1 | 1 | 0 | 8 | 5 | 5 |
| random local search | 50 | 5 | 2 | 2 | 0 | 2 | 5 | 5 |
| random | 7 | 5 | 0 | 0 | 0 | 16 | 5 | 5 |
| random | 12 | 5 | 0 | 0 | 0 | 16 | 5 | 5 |
| random | 50 | 5 | 0 | 0 | 0 | 4 | 5 | 5 |
| TPE | 7 | 5 | 0 | 0 | 0 | 3 | 5 | 5 |
| TPE | 12 | 5 | 0 | 0 | 0 | 3 | 5 | 5 |
| TPE | 50 | 5 | 1 | 1 | 0 | 1 | 5 | 5 |

## kapferer

512 specifications, 139 usable, 102 adequate with a BIC. Best model: `edges + gwesp(1)`. Single edits per specification: median 26 (range 12–39).

| quantity | count |
|---|---|
| usable specifications that are local optima | 1 of 139 |
| of these, not the best model | 0 |
| usable specifications with an improving path to the best model | 139 of 139 (100.0%) |
| usable specifications from which steepest ascent (always the best single edit) ends at the best model | 139 of 139 (100.0%) |
| all specifications (unusable ones included) with an improving path to the best model | 469 of 512 |

| method | fits | runs | reported model is the best model | is a local optimum | local optimum but not the best model | strictly better single edits available (median) | improving path to the best model exists | steepest ascent from it ends at the best model |
|---|---|---|---|---|---|---|---|---|
| Forge | 7 | 5 | 0 | 0 | 0 | 5 | 5 | 5 |
| Forge | 12 | 5 | 0 | 0 | 0 | 1 | 5 | 5 |
| stepwise | 7 | 5 | 2 | 2 | 0 | 5 | 5 | 5 |
| stepwise | 12 | 5 | 5 | 5 | 0 | 0 | 5 | 5 |
| stepwise | 50 | 5 | 5 | 5 | 0 | 0 | 5 | 5 |
| hill-climb from null | 7 | 5 | 1 | 1 | 0 | 5 | 5 | 5 |
| hill-climb from null | 12 | 5 | 3 | 3 | 0 | 0 | 5 | 5 |
| hill-climb from null | 50 | 5 | 4 | 4 | 0 | 0 | 5 | 5 |
| random local search | 7 | 5 | 1 | 1 | 0 | 5 | 5 | 5 |
| random local search | 12 | 5 | 1 | 1 | 0 | 2 | 5 | 5 |
| random local search | 50 | 5 | 3 | 3 | 0 | 0 | 5 | 5 |
| random | 7 | 5 | 1 | 1 | 0 | 6 | 5 | 5 |
| random | 12 | 5 | 2 | 2 | 0 | 3 | 5 | 5 |
| random | 50 | 5 | 5 | 5 | 0 | 0 | 5 | 5 |
| TPE | 7 | 5 | 1 | 1 | 0 | 8 | 5 | 5 |
| TPE | 12 | 5 | 1 | 1 | 0 | 3 | 5 | 5 |
| TPE | 50 | 5 | 5 | 5 | 0 | 0 | 5 | 5 |

Note: the baselines' runs with 50 fits may have stopped earlier (stepwise stops by its own rule; hill-climb and random local search stop when no untried edit is left); the row then describes the model they stopped with. Forge was run with 12 fits.


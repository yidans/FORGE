# Synthetic test set: recovery against the number of fits (120 nodes, replicates 01-06, neu description)

Search-time reported model, as in `recovery_syntest.md`. Forge was run with 12 fits only; the baselines here have up to 50. Exact recovery = the reported model has exactly the mechanisms of the generating model.

## 1. Baselines with 50 fits

| method | fits | runs | exact recovery | precision | recall | with an unrelated attribute | terms per model |
|---|---|---|---|---|---|---|---|
| Forge | 7 | 60 | 40/60 | 0.94 | 0.93 | 6/60 | 2.9 |
| Forge | 12 | 60 | 47/60 | 0.98 | 0.93 | 4/60 | 2.8 |
| stepwise | 7 | 60 | 26/60 | 0.96 | 0.58 | 2/60 | 1.8 |
| stepwise | 12 | 60 | 33/60 | 1.00 | 0.64 | 0/60 | 1.9 |
| stepwise | 25 | 60 | 40/60 | 0.99 | 0.82 | 1/60 | 2.4 |
| stepwise | 50 | 60 | 49/60 | 0.99 | 0.93 | 1/60 | 2.7 |
| hill-climb from null | 7 | 60 | 23/60 | 0.84 | 0.66 | 10/60 | 2.3 |
| hill-climb from null | 12 | 60 | 31/60 | 0.89 | 0.78 | 8/60 | 2.5 |
| hill-climb from null | 25 | 60 | 40/60 | 0.95 | 0.86 | 4/60 | 2.6 |
| hill-climb from null | 50 | 60 | 48/60 | 0.98 | 0.90 | 2/60 | 2.7 |
| random local search | 7 | 60 | 5/60 | 0.53 | 0.82 | 43/60 | 4.5 |
| random local search | 12 | 60 | 9/60 | 0.58 | 0.85 | 38/60 | 4.2 |
| random local search | 25 | 60 | 20/60 | 0.71 | 0.91 | 27/60 | 3.7 |
| random local search | 50 | 60 | 37/60 | 0.87 | 0.93 | 14/60 | 3.1 |
| random | 7 | 60 | 8/60 | 0.56 | 0.84 | 38/60 | 4.3 |
| random | 12 | 60 | 9/60 | 0.62 | 0.90 | 38/60 | 4.2 |
| random | 25 | 60 | 11/60 | 0.69 | 0.91 | 32/60 | 3.8 |
| random | 50 | 60 | 22/60 | 0.75 | 0.92 | 26/60 | 3.6 |
| TPE | 7 | 60 | 9/60 | 0.61 | 0.83 | 32/60 | 4.0 |
| TPE | 12 | 60 | 18/60 | 0.68 | 0.84 | 24/60 | 3.6 |
| TPE | 25 | 60 | 26/60 | 0.76 | 0.91 | 18/60 | 3.5 |
| TPE | 50 | 60 | 37/60 | 0.90 | 0.91 | 13/60 | 3.0 |

Check: in 300 of 300 runs the first 12 fits are the same specifications as in the 12-fit runs of the main table. Fits actually used (median, minimum): stepwise 23, 12; hill-climb from null 26, 12; random local search 50, 15; random 50, 50; TPE 50, 50.

Exact recovery, Forge with 12 fits against each baseline with 12, 25 and 50 fits, same networks (exact McNemar test; not pre-specified):

| baseline | baseline fits | networks | both exact | only Forge (12 fits) | only baseline | neither | p |
|---|---|---|---|---|---|---|---|
| stepwise | 12 | 60 | 32 | 15 | 1 | 12 | 0.0005 |
| stepwise | 25 | 60 | 39 | 8 | 1 | 12 | 0.0391 |
| stepwise | 50 | 60 | 46 | 1 | 3 | 10 | 0.6250 |
| hill-climb from null | 12 | 60 | 30 | 17 | 1 | 12 | 0.0001 |
| hill-climb from null | 25 | 60 | 39 | 8 | 1 | 12 | 0.0391 |
| hill-climb from null | 50 | 60 | 45 | 2 | 3 | 10 | 1.0000 |
| random local search | 12 | 60 | 9 | 38 | 0 | 13 | < 0.0001 |
| random local search | 25 | 60 | 19 | 28 | 1 | 12 | < 0.0001 |
| random local search | 50 | 60 | 35 | 12 | 2 | 11 | 0.0129 |
| random | 12 | 60 | 7 | 40 | 2 | 11 | < 0.0001 |
| random | 25 | 60 | 9 | 38 | 2 | 11 | < 0.0001 |
| random | 50 | 60 | 20 | 27 | 2 | 11 | < 0.0001 |
| TPE | 12 | 60 | 16 | 31 | 2 | 11 | < 0.0001 |
| TPE | 25 | 60 | 23 | 24 | 3 | 10 | < 0.0001 |
| TPE | 50 | 60 | 33 | 14 | 4 | 9 | 0.0309 |

## 2. Stepwise (steepest forward selection) without a binding budget

Budget 1000 fits, never reached. Fits used when the method stops: minimum 12, median 23, mean 27.6, maximum 51; 60 of 60 runs stopped because no addition improved the model.

| method | fits | runs | exact recovery | precision | recall | with an unrelated attribute | terms per model |
|---|---|---|---|---|---|---|---|
| Forge | 7 | 60 | 40/60 | 0.94 | 0.93 | 6/60 | 2.9 |
| Forge | 12 | 60 | 47/60 | 0.98 | 0.93 | 4/60 | 2.8 |
| stepwise | 7 | 60 | 26/60 | 0.96 | 0.58 | 2/60 | 1.8 |
| stepwise | 12 | 60 | 33/60 | 1.00 | 0.64 | 0/60 | 1.9 |
| stepwise | 25 | 60 | 40/60 | 0.99 | 0.82 | 1/60 | 2.4 |
| stepwise | 50 | 60 | 49/60 | 0.99 | 0.93 | 1/60 | 2.7 |
| stepwise (all runs stopped) | 51 | 60 | 49/60 | 0.99 | 0.93 | 1/60 | 2.7 |

Highest exact recovery of stepwise at any number of fits: 49/60 (first at 32 fits); when every run has stopped: 49/60.
- Forge with 7 fits recovers 40/60 exactly. Stepwise first reaches that count at **20 fits**.
- Forge with 7 fits has recall 0.931. Stepwise first reaches that recall at no number of fits (final recall 0.925, precision 0.99).
- Forge with 12 fits recovers 47/60 exactly. Stepwise first reaches that count at **31 fits**.
- Forge with 12 fits has recall 0.925. Stepwise first reaches that recall at 41 fits (precision there 0.99).

Forge with 12 fits against stepwise run to its end, same 60 networks: both exact 46, only Forge 1, only stepwise 3, neither 10 (exact McNemar p = 0.6250; not pre-specified).

| generating model | true terms | Forge, 12 fits | stepwise, run to its end |
|---|---|---|---|
| null | 1 | 5/6 | 6/6 |
| closure | 2 | 6/6 | 6/6 |
| degree | 2 | 6/6 | 6/6 |
| homophily | 2 | 5/6 | 5/6 |
| reciprocity | 2 | 6/6 | 6/6 |
| similarity | 2 | 6/6 | 6/6 |
| homoph_closure | 3 | 5/6 | 5/6 |
| recip_homoph_closure | 4 | 5/6 | 6/6 |
| rich_undirected | 5 | 3/6 | 3/6 |
| rich_directed | 6 | 0/6 | 0/6 |

## 3. Ablation: LLM Stage I + random edits (`llm_rand`)

Same Stage I prompt as Forge; Stage III replaced by uniformly random single edits with the same acceptance rule.

| method | fits | runs | exact recovery | precision | recall | with an unrelated attribute | terms per model |
|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate | 1 | 60 | 4/60 | 0.61 | 0.86 | 18/60 | 4.1 |
| LLM start + random edits, first Stage I candidate | 1 | 60 | 3/60 | 0.61 | 0.86 | 19/60 | 4.1 |
| Forge (LLM start + LLM edits) | 3 | 60 | 11/60 | 0.69 | 0.83 | 17/60 | 3.5 |
| Forge (LLM start + LLM edits) | 7 | 60 | 40/60 | 0.94 | 0.93 | 6/60 | 2.9 |
| Forge (LLM start + LLM edits) | 12 | 60 | 47/60 | 0.98 | 0.93 | 4/60 | 2.8 |
| LLM start + random edits | 3 | 60 | 7/60 | 0.70 | 0.84 | 16/60 | 3.5 |
| LLM start + random edits | 7 | 60 | 6/60 | 0.73 | 0.87 | 20/60 | 3.5 |
| LLM start + random edits | 12 | 60 | 16/60 | 0.77 | 0.91 | 23/60 | 3.4 |
| random local search (random start + random edits) | 3 | 60 | 0/60 | 0.46 | 0.75 | 48/60 | 4.7 |
| random local search (random start + random edits) | 7 | 60 | 5/60 | 0.53 | 0.82 | 43/60 | 4.5 |
| random local search (random start + random edits) | 12 | 60 | 9/60 | 0.58 | 0.85 | 38/60 | 4.2 |

Exact recovery on the same networks (exact McNemar test; not pre-specified):

| comparison | fits | networks | both exact | only the first | only the second | neither | p |
|---|---|---|---|---|---|---|---|
| Forge vs LLM start + random edits (what Stage III adds) | 7 | 60 | 5 | 35 | 1 | 19 | < 0.0001 |
| Forge vs LLM start + random edits (what Stage III adds) | 12 | 60 | 14 | 33 | 2 | 11 | < 0.0001 |
| LLM start + random edits vs random local search (what Stage I adds) | 7 | 60 | 0 | 6 | 5 | 49 | 1.0000 |
| LLM start + random edits vs random local search (what Stage I adds) | 12 | 60 | 4 | 12 | 5 | 39 | 0.1435 |

The first Stage I candidate of the `llm_rand` run is the same specification as in the Forge run on 41 of 60 networks (same prompt, separate call). LLM cost of the 60 runs: 1.37 USD.


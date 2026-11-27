# Data dictionary

## Network exports

Each `data_exports/networks/<network_id>/` directory has:

| File | Meaning |
|---|---|
| `nodes.csv` | `node_id` is the 1-based R network vertex index. Remaining columns preserve recorded actor attributes; `vertex.names`, where present, is the original vertex label. |
| `edges.csv` | `source` and `target` identify actors joined by a binary tie. The order matters for directed networks. An undirected tie appears once and must be reconstructed symmetrically. |
| `covariate_<name>.csv` | Sparse entries of a dyadic-covariate matrix, with `source`, `target`, `value`. Omitted matrix entries are zero; empty stored values are NA. These covariates may be directed even when the modeled relation is undirected. |
| `metadata.json` | Direction, counts, domain description, actor-attribute summaries, exact term library, dyadic-covariate dimensions and the matching original RDS path. |

The CSVs export the already-preprocessed analysis inputs. They do not reprocess the original sources, generate new networks or change missing-data conventions. The original RDS files and contexts are also included.

## Main-comparison run table

`derived/main_test_runs.csv` has one row per `(network_id, method, repetition, fit_budget)`.

- `method`: `forge3` (Forge), `stepwise` (forward selection), `hill_null` (hill climbing), `rand_rand` (random local search), `random` (random sampling), `tpe` (tree-structured Parzen estimator).
- `fit_budget`: 7 or 12. Rows at the two budgets summarize the same search trajectory at different points.
- `reported_model_id`: the pre-existing specification identifier from the trajectory; no new identifier is assigned.
- `terms`: the reported specification's exact term strings, encoded as a JSON list.
- `evaluation_available`: whether the reported model has the evaluation records needed to produce its final-evaluation view. A run with no usable reported model has no evaluation view.
- `usable`, `adequate`: recorded final-evaluation outcomes, requiring both independent seed blocks under the existing rule.
- `q`, `bic`: final-evaluation values used in the paper, taking the worse of the two seed blocks. Values are empty when unavailable under the evaluation rule.
- `rank_within_network`: average rank among the 30 method/repetition runs for that network and budget, using the original ranking function. Ties receive average ranks. Ranking places adequate usable models first by BIC, then other usable models by q, then runs without a usable model.

For exact seed-block values, convergence information, coefficients and per-bin diagnostics, use the `analysis/reeval_long_*.jsonl` records and the original trajectories.

## Synthetic results

`derived/synthetic_test_runs.csv` retains each network identifier, generating model, description (`con`, `neu`, `mis`), method, fitting budget, generating effects, reported effects and trajectory path. `exact_recovery` means exact equality at the study's effect-family-plus-attribute level. `contains_unrelated_attribute` uses the same truth-table definition as the original analysis. It is not the count of all superfluous terms.

The truth CSVs retain the generating formulas, coefficients, seeds and replica numbers. For 120-actor test networks, replicas 1–6 enter the main comparison and 1–10 enter the larger sensitivity set. The three descriptions do not represent three independent samples of a graph.

## LLM records

Read `experiments/ans_2026_11/zenodo/LLM_LOGS_README.md` for exact fields and run tags. Calls contain the sent messages, raw completion, parsed result, settings, returned model, usage, cost and timing. Missing entries in judge-assessment CSV columns remain unfilled; no new human judgments were added during packaging. Earlier prompts and superseded interpretations remain labeled separately from the final Stage IV version.

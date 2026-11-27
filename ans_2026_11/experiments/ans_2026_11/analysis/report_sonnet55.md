# Robustness to the language model: Forge with Claude Sonnet 5.5 (experiment A)

Decided on 2026-11-17, after the results of the GPT-5.4 version on all test data had been seen (PROTOCOL change log 2026-11-17 11:44). Sonnet 5.5 was the runner-up of the model-selection rule (7b) and had not been run on any test data before. The frozen pipeline was used without any change to prompts or flow. Scope, analysis and the rule for the closing statement were written down before the runs; the remaining details (which report point decides, how the three synthetic measures combine) were fixed before this script was first run. The GPT-5.4 version remains the main result of the paper.

## (i) Synthetic test set: 60 networks (n = 120, condition `neu`, replicates 01–06), one run per model

Mechanism-level recovery as in `recovery.py`: a mechanism is a term family plus its attribute; a recovery is exact when the set of mechanisms in the model equals the set used to generate the network.

| model scored | exact, GPT-5.4 | exact, Sonnet 5.5 | both | only GPT-5.4 | only Sonnet 5.5 | neither | exact McNemar p | difference (≤ 4 = not distinguishable) |
|---|---|---|---|---|---|---|---|---|
| Stage I, first candidate | 4/60 | 5/60 | 3 | 1 | 2 | 54 | 1.000 | +1 (not distinguishable) |
| reported model, 7 fits | 40/60 | 47/60 | 38 | 2 | 9 | 11 | 0.065 | +7 (Sonnet 5.5 better) |
| reported model, 12 fits | 47/60 | 49/60 | 47 | 0 | 2 | 11 | 0.500 | +2 (not distinguishable) |

| model scored | language model | precision | recall | runs with a term on an attribute unrelated to ties | mean number of terms | no reported model |
|---|---|---|---|---|---|---|
| Stage I, first candidate | GPT-5.4 | 0.61 | 0.86 | 18/60 | 4.1 | 0/60 |
| Stage I, first candidate | Sonnet 5.5 | 0.61 | 0.86 | 25/60 | 4.1 | 0/60 |
| reported model, 7 fits | GPT-5.4 | 0.94 | 0.93 | 6/60 | 2.9 | 0/60 |
| reported model, 7 fits | Sonnet 5.5 | 0.98 | 0.93 | 2/60 | 2.8 | 0/60 |
| reported model, 12 fits | GPT-5.4 | 0.98 | 0.93 | 4/60 | 2.8 | 0/60 |
| reported model, 12 fits | Sonnet 5.5 | 0.98 | 0.94 | 3/60 | 2.8 | 0/60 |

Exact recovery of the reported model at 12 fits, by generating model (6 networks each; description only):

| generating model | GPT-5.4 | Sonnet 5.5 |
|---|---|---|
| closure | 6/6 | 6/6 |
| degree | 6/6 | 6/6 |
| homoph_closure | 5/6 | 5/6 |
| homophily | 5/6 | 5/6 |
| null | 5/6 | 6/6 |
| recip_homoph_closure | 5/6 | 5/6 |
| reciprocity | 6/6 | 6/6 |
| rich_directed | 0/6 | 0/6 |
| rich_undirected | 3/6 | 4/6 |
| similarity | 6/6 | 6/6 |

Answers that could not be parsed, synthetic runs: GPT-5.4 0/674 calls; Sonnet 5.5 1/604 calls.

## (ii) Ten test networks: main-table algorithm (adequacy-then-BIC mean rank, S_eval-L), Forge runs 1–3 against five runs of each baseline

Each table is produced by `section_b` of `report.py`. Only the Forge column changes: three runs of the named language model. With three runs instead of five these tables are a description, not a replacement of the main table.

### (B) Adequacy-then-BIC order, mean rank, 12 fits — Forge with GPT-5.4, runs 1–3 — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge (GPT-5.4, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 3/3 · 502.0 [2.0] | 5/5 · 533.9 [13.7] | 2/5 · 531.7 [19.5] | 5/5 · 539.6 [13.4] | 4/5 · 555.8 [18.4] | 4/5 · 529.1 [15.0] |
| lazega | 0/3 (max\|z\| 11.3) [9.3] | 0/5 (max\|z\| 26.3) [22.8] | 0/5 (max\|z\| 11.6) [12.4] | 0/5 (max\|z\| 9.8) [13.0] | 0/5 (max\|z\| 10.3) [18.4] | 1/5 · 4148.5 [9.0] |
| noordin_top | 3/3 · 1151.0 [2.3] | 0/5 (max\|z\| 12.9) [25.0] | 0/5 (max\|z\| 6.7) [20.6] | 4/5 · 1175.6 [8.2] | 2/5 · 1210.0 [12.2] | 2/5 (max\|z\| 4.5) [13.8] |
| faux_mesa | 3/3 · 1764.7 [2.0] | 3/5 · 1993.0 [17.6] | 1/5 · 1785.2 [20.2] | 2/5 · 1799.5 [17.6] | 3/5 · 1817.1 [15.0] | 5/5 · 1814.0 [9.6] |
| faux_desert | 3/3 · 2636.1 [2.0] | 0/5 (max\|z\| 6.9) [21.2] | 0/5 (max\|z\| 6.6) [16.6] | 2/5 · 2888.8 [10.6] | 2/5 · 2911.3 [15.8] | 3/5 · 2734.7 [15.8] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 5 | 5 / 0 / 0 | 3.53 | 20.06 | 0.062 | 0.312 |
| hill-climb from null | 5 | 5 / 0 / 0 | 3.53 | 17.86 | 0.062 | 0.312 |
| random local search | 5 | 5 / 0 / 0 | 3.53 | 12.56 | 0.062 | 0.312 |
| random | 5 | 5 / 0 / 0 | 3.53 | 15.96 | 0.062 | 0.312 |
| TPE | 5 | 4 / 0 / 1 | 3.53 | 12.64 | 0.125 | 0.312 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge (GPT-5.4, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| manufacturing_emails | 0/3 (max\|z\| 388.0) [8.2] | 0/5 (max\|z\| 388.0) [6.4] | 0/5 (max\|z\| 6451.6) [12.4] | 0/5 (max\|z\| 8709.2) [13.0] | 0/5 (max\|z\| 10933.6) [20.5] | 0/5 (none eligible) [24.0] |
| enron_emails | 0/3 (max\|z\| 219.3) [8.0] | 0/5 (max\|z\| 350.2) [21.1] | 0/5 (max\|z\| 276.3) [17.4] | 0/5 (max\|z\| 219.3) [11.1] | 0/5 (max\|z\| 219.3) [12.6] | 0/5 (max\|z\| 213.2) [14.2] |
| faux_dixon | 0/3 (max\|z\| 6.8) [3.0] | 0/5 (max\|z\| 52.3) [18.5] | 0/5 (max\|z\| 29.5) [16.2] | 0/5 (max\|z\| 26.0) [14.3] | 0/5 (max\|z\| 21.3) [12.2] | 0/5 (max\|z\| 40.8) [18.2] |
| faux_magnolia | 0/3 (none eligible) [23.5] | 0/5 (max\|z\| 14.0) [15.2] | 0/5 (max\|z\| 15.9) [10.5] | 0/5 (max\|z\| 18.0) [17.3] | 0/5 (max\|z\| 15.9) [14.4] | 0/5 (max\|z\| 14.1) [9.7] |
| uk_faculty | 0/3 (max\|z\| 28.4) [4.7] | 0/5 (max\|z\| 42.4) [15.1] | 0/5 (max\|z\| 42.4) [8.5] | 0/5 (max\|z\| 44.4) [15.9] | 0/5 (max\|z\| 43.8) [16.9] | 0/5 (max\|z\| 45.8) [22.0] |

### (B) Adequacy-then-BIC order, mean rank, 7 fits — Forge with GPT-5.4, runs 1–3 — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge (GPT-5.4, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 3/3 · 502.0 [2.0] | 2/5 · 533.9 [18.2] | 2/5 · 534.1 [18.9] | 5/5 · 561.6 [15.6] | 4/5 · 562.4 [17.0] | 5/5 · 533.9 [10.3] |
| noordin_top | 3/3 · 1151.0 [2.3] | 0/5 (max\|z\| 12.9) [19.2] | 0/5 (max\|z\| 13.3) [20.6] | 3/5 · 1214.8 [13.0] | 2/5 · 1210.0 [10.2] | 1/5 (max\|z\| 5.1) [16.8] |
| faux_mesa | 3/3 · 1764.7 [2.0] | 1/5 · 1993.0 [15.2] | 2/5 · 1771.1 [16.2] | 1/5 (max\|z\| 21.9) [19.8] | 1/5 · 1813.2 [16.0] | 3/5 · 1813.1 [12.8] |
| faux_desert | 2/3 · 2659.0 [9.5] | 0/5 (max\|z\| 41.1) [15.4] | 0/5 (max\|z\| 32.8) [13.8] | 2/5 · 2888.8 [11.7] | 2/5 · 2911.3 [14.3] | 1/5 · 2779.3 [20.3] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 4 / 0 / 0 | 3.96 | 17.00 | 0.125 | 0.625 |
| hill-climb from null | 4 | 4 / 0 / 0 | 3.96 | 17.38 | 0.125 | 0.625 |
| random local search | 4 | 4 / 0 / 0 | 3.96 | 15.03 | 0.125 | 0.625 |
| random | 4 | 4 / 0 / 0 | 3.96 | 14.38 | 0.125 | 0.625 |
| TPE | 4 | 4 / 0 / 0 | 3.96 | 15.05 | 0.125 | 0.625 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge (GPT-5.4, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega | 0/3 (max\|z\| 9.4) [5.3] | 0/5 (max\|z\| 38.2) [22.6] | 0/5 (max\|z\| 11.2) [15.4] | 0/5 (max\|z\| 20.3) [13.4] | 0/5 (max\|z\| 11.6) [15.6] | 0/5 (max\|z\| 10.4) [11.0] |
| manufacturing_emails | 0/3 (max\|z\| 388.0) [6.8] | 0/5 (max\|z\| 8709.2) [8.1] | 0/5 (max\|z\| 8709.2) [9.5] | 0/5 (max\|z\| 13158.0) [15.5] | 0/5 (max\|z\| 10933.6) [19.5] | 0/5 (none eligible) [24.5] |
| enron_emails | 0/3 (max\|z\| 219.3) [13.0] | 0/5 (max\|z\| 350.2) [16.1] | 0/5 (max\|z\| 273.8) [13.0] | 0/5 (max\|z\| 219.3) [8.7] | 0/5 (max\|z\| 210.1) [17.0] | 0/5 (max\|z\| 348.5) [18.6] |
| faux_dixon | 0/3 (max\|z\| 6.8) [3.0] | 0/5 (max\|z\| 52.3) [14.4] | 0/5 (max\|z\| 43.1) [14.3] | 0/5 (max\|z\| 43.1) [15.6] | 0/5 (max\|z\| 19.3) [11.2] | 0/5 (max\|z\| 94.7) [23.9] |
| faux_magnolia | 0/3 (max\|z\| 18.5) [14.5] | 0/5 (max\|z\| 14.0) [9.9] | 0/5 (max\|z\| 15.9) [12.0] | 0/5 (max\|z\| 164.8) [18.4] | 0/5 (max\|z\| 20.8) [16.9] | 0/5 (max\|z\| 89.8) [15.3] |
| uk_faculty | 0/3 (max\|z\| 28.4) [4.0] | 0/5 (max\|z\| 44.4) [16.4] | 0/5 (max\|z\| 42.4) [11.0] | 0/5 (max\|z\| 43.1) [15.0] | 0/5 (max\|z\| 45.2) [15.8] | 0/5 (max\|z\| 45.8) [20.6] |

Answers that could not be parsed, test-network runs 1–3: GPT-5.4 0/311 calls.

### (B) Adequacy-then-BIC order, mean rank, 12 fits — Forge with Sonnet 5.5, runs 1–3 — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge (Sonnet 5.5, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 3/3 · 502.1 [2.0] | 5/5 · 533.9 [13.7] | 2/5 · 531.7 [19.5] | 5/5 · 539.6 [13.4] | 4/5 · 555.8 [18.4] | 4/5 · 529.1 [15.0] |
| lazega | 0/3 (max\|z\| 4.9) [3.0] | 0/5 (max\|z\| 26.3) [22.8] | 0/5 (max\|z\| 11.6) [13.2] | 0/5 (max\|z\| 9.8) [14.4] | 0/5 (max\|z\| 10.3) [19.2] | 1/5 · 4148.5 [9.8] |
| noordin_top | 3/3 · 1139.2 [2.0] | 0/5 (max\|z\| 12.9) [25.0] | 0/5 (max\|z\| 6.7) [20.6] | 4/5 · 1175.6 [8.4] | 2/5 · 1210.0 [12.2] | 2/5 (max\|z\| 4.5) [13.8] |
| faux_mesa | 3/3 · 1764.7 [2.0] | 3/5 · 1993.0 [17.6] | 1/5 · 1785.2 [20.2] | 2/5 · 1799.5 [17.6] | 3/5 · 1817.1 [15.0] | 5/5 · 1814.0 [9.6] |
| faux_desert | 3/3 · 2629.0 [2.0] | 0/5 (max\|z\| 6.9) [21.2] | 0/5 (max\|z\| 6.6) [16.6] | 2/5 · 2888.8 [10.6] | 2/5 · 2911.3 [15.8] | 3/5 · 2734.7 [15.8] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 5 | 5 / 0 / 0 | 2.20 | 20.06 | 0.062 | 0.312 |
| hill-climb from null | 5 | 5 / 0 / 0 | 2.20 | 18.02 | 0.062 | 0.312 |
| random local search | 5 | 5 / 0 / 0 | 2.20 | 12.88 | 0.062 | 0.312 |
| random | 5 | 5 / 0 / 0 | 2.20 | 16.12 | 0.062 | 0.312 |
| TPE | 5 | 5 / 0 / 0 | 2.20 | 12.80 | 0.062 | 0.312 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge (Sonnet 5.5, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| manufacturing_emails | 0/3 (max\|z\| 4194.0) [8.0] | 0/5 (max\|z\| 388.0) [5.9] | 0/5 (max\|z\| 6451.6) [12.5] | 0/5 (max\|z\| 8709.2) [13.2] | 0/5 (max\|z\| 10933.6) [20.8] | 0/5 (none eligible) [24.0] |
| enron_emails | 0/3 (max\|z\| 767.8) [19.3] | 0/5 (max\|z\| 350.2) [19.6] | 0/5 (max\|z\| 276.3) [15.4] | 0/5 (max\|z\| 219.3) [9.0] | 0/5 (max\|z\| 219.3) [11.9] | 0/5 (max\|z\| 213.2) [13.7] |
| faux_dixon | 0/3 (max\|z\| 12.2) [10.8] | 0/5 (max\|z\| 52.3) [17.5] | 0/5 (max\|z\| 29.5) [15.2] | 0/5 (max\|z\| 26.0) [13.3] | 0/5 (max\|z\| 21.3) [11.4] | 0/5 (max\|z\| 40.8) [17.3] |
| faux_magnolia | 0/3 (max\|z\| 5.7) [7.7] | 0/5 (max\|z\| 14.0) [17.0] | 0/5 (max\|z\| 15.9) [12.9] | 0/5 (max\|z\| 18.0) [18.6] | 0/5 (max\|z\| 15.9) [16.2] | 0/5 (max\|z\| 14.1) [11.9] |
| uk_faculty | 0/3 (max\|z\| 5.3) [3.3] | 0/5 (max\|z\| 42.4) [15.1] | 0/5 (max\|z\| 42.4) [8.9] | 0/5 (max\|z\| 44.4) [16.1] | 0/5 (max\|z\| 43.8) [17.1] | 0/5 (max\|z\| 45.8) [22.0] |

### (B) Adequacy-then-BIC order, mean rank, 7 fits — Forge with Sonnet 5.5, runs 1–3 — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge (Sonnet 5.5, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 3/3 · 502.1 [2.0] | 2/5 · 533.9 [18.2] | 2/5 · 534.1 [18.9] | 5/5 · 561.6 [15.6] | 4/5 · 562.4 [17.0] | 5/5 · 533.9 [10.3] |
| noordin_top | 3/3 · 1139.2 [2.0] | 0/5 (max\|z\| 12.9) [19.2] | 0/5 (max\|z\| 13.3) [20.6] | 3/5 · 1214.8 [13.2] | 2/5 · 1210.0 [10.2] | 1/5 (max\|z\| 5.1) [16.8] |
| faux_mesa | 3/3 · 1764.7 [2.0] | 1/5 · 1993.0 [15.2] | 2/5 · 1771.1 [16.2] | 1/5 (max\|z\| 21.9) [19.8] | 1/5 · 1813.2 [16.0] | 3/5 · 1813.1 [12.8] |
| faux_desert | 3/3 · 2629.0 [2.0] | 0/5 (max\|z\| 41.1) [16.4] | 0/5 (max\|z\| 32.8) [14.8] | 2/5 · 2888.8 [12.6] | 2/5 · 2911.3 [15.2] | 1/5 · 2779.3 [21.0] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 4 / 0 / 0 | 2.00 | 17.25 | 0.125 | 0.625 |
| hill-climb from null | 4 | 4 / 0 / 0 | 2.00 | 17.62 | 0.125 | 0.625 |
| random local search | 4 | 4 / 0 / 0 | 2.00 | 15.30 | 0.125 | 0.625 |
| random | 4 | 4 / 0 / 0 | 2.00 | 14.60 | 0.125 | 0.625 |
| TPE | 4 | 4 / 0 / 0 | 2.00 | 15.23 | 0.125 | 0.625 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge (Sonnet 5.5, runs 1–3) | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega | 0/3 (max\|z\| 5.5) [2.0] | 0/5 (max\|z\| 38.2) [22.6] | 0/5 (max\|z\| 11.2) [15.4] | 0/5 (max\|z\| 20.3) [14.2] | 0/5 (max\|z\| 11.6) [16.0] | 0/5 (max\|z\| 10.4) [11.8] |
| manufacturing_emails | 0/3 (max\|z\| 13158.0) [11.3] | 0/5 (max\|z\| 8709.2) [7.1] | 0/5 (max\|z\| 8709.2) [8.6] | 0/5 (max\|z\| 13158.0) [15.0] | 0/5 (max\|z\| 10933.6) [19.2] | 0/5 (none eligible) [24.5] |
| enron_emails | 0/3 (max\|z\| 4342.0) [19.3] | 0/5 (max\|z\| 350.2) [15.3] | 0/5 (max\|z\| 273.8) [11.4] | 0/5 (max\|z\| 219.3) [7.7] | 0/5 (max\|z\| 210.1) [17.0] | 0/5 (max\|z\| 348.5) [18.2] |
| faux_dixon | 0/3 (max\|z\| 24.0) [13.2] | 0/5 (max\|z\| 52.3) [13.0] | 0/5 (max\|z\| 43.1) [12.9] | 0/5 (max\|z\| 43.1) [14.2] | 0/5 (max\|z\| 19.3) [10.1] | 0/5 (max\|z\| 94.7) [23.1] |
| faux_magnolia | 0/3 (max\|z\| 5.7) [6.3] | 0/5 (max\|z\| 14.0) [10.9] | 0/5 (max\|z\| 15.9) [13.2] | 0/5 (max\|z\| 164.8) [19.2] | 0/5 (max\|z\| 20.8) [17.9] | 0/5 (max\|z\| 89.8) [16.2] |
| uk_faculty | 0/3 (max\|z\| 5.3) [3.0] | 0/5 (max\|z\| 44.4) [16.4] | 0/5 (max\|z\| 42.4) [11.2] | 0/5 (max\|z\| 43.1) [15.2] | 0/5 (max\|z\| 45.2) [16.0] | 0/5 (max\|z\| 45.8) [20.6] |

Answers that could not be parsed, test-network runs 1–3: Sonnet 5.5 1/297 calls.

**Direction against each baseline, 12 fits (the report point of the main table; used for the statement below)**

| baseline | GPT-5.4: scored networks, better / equal / worse | GPT-5.4: better on more than half | Sonnet 5.5: scored networks, better / equal / worse | Sonnet 5.5: better on more than half | same |
|---|---|---|---|---|---|
| stepwise | 5: 5 / 0 / 0 | yes | 5: 5 / 0 / 0 | yes | yes |
| hill-climb from null | 5: 5 / 0 / 0 | yes | 5: 5 / 0 / 0 | yes | yes |
| random local search | 5: 5 / 0 / 0 | yes | 5: 5 / 0 / 0 | yes | yes |
| random | 5: 5 / 0 / 0 | yes | 5: 5 / 0 / 0 | yes | yes |
| TPE | 5: 4 / 0 / 1 | yes | 5: 5 / 0 / 0 | yes | yes |

Adequate reported models at 12 fits: GPT-5.4 12/30; Sonnet 5.5 12/30.

**Direction against each baseline, 7 fits (shown for completeness)**

| baseline | GPT-5.4: scored networks, better / equal / worse | GPT-5.4: better on more than half | Sonnet 5.5: scored networks, better / equal / worse | Sonnet 5.5: better on more than half | same |
|---|---|---|---|---|---|
| stepwise | 4: 4 / 0 / 0 | yes | 4: 4 / 0 / 0 | yes | yes |
| hill-climb from null | 4: 4 / 0 / 0 | yes | 4: 4 / 0 / 0 | yes | yes |
| random local search | 4: 4 / 0 / 0 | yes | 4: 4 / 0 / 0 | yes | yes |
| random | 4: 4 / 0 / 0 | yes | 4: 4 / 0 / 0 | yes | yes |
| TPE | 4: 4 / 0 / 0 | yes | 4: 4 / 0 / 0 | yes | yes |

Adequate reported models at 7 fits: GPT-5.4 11/30; Sonnet 5.5 12/30.

## Statement required by the pre-specified rule

- Synthetic recovery not distinguishable or better on all three measures: **yes** (differences Sonnet − GPT-5.4 in exact recoveries: Stage I, first candidate +1, reported model, 7 fits +7, reported model, 12 fits +2; tolerance 4).
- Same direction against all five baselines at 12 fits: **yes**.

**Both conditions hold: the main conclusions do not depend on GPT-5.4 having been the selected model.** Three runs per network; this is a descriptive comparison, not a new main result.


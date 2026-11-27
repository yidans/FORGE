# Test networks in two batches (protocol ans-p5)

The second batch was added on 2026-11-17, after the results of the first batch had been seen. Its selection rules were written down before the search for networks and amended once, after the list of candidates but before any data were downloaded and before anything was run (PROTOCOL change log 2026-11-17). Forge, the baselines, the budgets, the evaluation and the statistics are those of the first batch. The first-batch tables are the ones in report_main.md; only the second batch alone is free of the decision to add networks after seeing results.

Second batch: karate, vdbunt_students, chemnet, swiss_coauthor, addhealth_c3, french_blogs, mcfarland_c508.

## first batch (10 test networks, unchanged)

### Main table: adequacy-then-BIC mean rank under S_eval-L (PROTOCOL 8a)

### (B) Adequacy-then-BIC order, mean rank, 7 fits — first batch (10 test networks, unchanged) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.0 [3.0] | 2/5 · 533.9 [20.2] | 2/5 · 534.1 [20.9] | 5/5 · 561.6 [17.6] | 4/5 · 562.4 [19.0] | 5/5 · 533.9 [12.3] |
| noordin_top | 5/5 · 1153.4 [3.4] | 0/5 (max\|z\| 12.9) [21.2] | 0/5 (max\|z\| 13.3) [22.6] | 3/5 · 1214.8 [14.8] | 2/5 · 1210.0 [12.2] | 1/5 (max\|z\| 5.1) [18.8] |
| faux_mesa | 5/5 · 1764.7 [3.0] | 1/5 · 1993.0 [17.2] | 2/5 · 1771.1 [18.2] | 1/5 (max\|z\| 21.9) [21.8] | 1/5 · 1813.2 [18.0] | 3/5 · 1813.1 [14.8] |
| faux_desert | 4/5 · 2635.4 [7.5] | 0/5 (max\|z\| 41.1) [17.4] | 0/5 (max\|z\| 32.8) [15.8] | 2/5 · 2888.8 [13.7] | 2/5 · 2911.3 [16.3] | 1/5 · 2779.3 [22.3] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 4 / 0 / 0 | 4.22 | 19.00 | 0.125 | 0.625 |
| hill-climb from null | 4 | 4 / 0 / 0 | 4.22 | 19.38 | 0.125 | 0.625 |
| random local search | 4 | 4 / 0 / 0 | 4.22 | 16.98 | 0.125 | 0.625 |
| random | 4 | 4 / 0 / 0 | 4.22 | 16.38 | 0.125 | 0.625 |
| TPE | 4 | 4 / 0 / 0 | 4.22 | 17.05 | 0.125 | 0.625 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega | 0/5 (max\|z\| 9.4) [6.8] | 0/5 (max\|z\| 38.2) [24.6] | 0/5 (max\|z\| 11.2) [17.4] | 0/5 (max\|z\| 20.3) [14.6] | 0/5 (max\|z\| 11.6) [17.4] | 0/5 (max\|z\| 10.4) [12.2] |
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [10.9] | 0/5 (max\|z\| 8709.2) [8.3] | 0/5 (max\|z\| 8709.2) [9.9] | 0/5 (max\|z\| 13158.0) [16.5] | 0/5 (max\|z\| 10933.6) [20.9] | 0/5 (none eligible) [26.5] |
| enron_emails | 0/5 (max\|z\| 219.3) [14.8] | 0/5 (max\|z\| 350.2) [17.1] | 0/5 (max\|z\| 273.8) [13.9] | 0/5 (max\|z\| 219.3) [9.2] | 0/5 (max\|z\| 210.1) [18.2] | 0/5 (max\|z\| 348.5) [19.8] |
| faux_dixon | 0/5 (max\|z\| 9.3) [7.8] | 0/5 (max\|z\| 52.3) [15.4] | 0/5 (max\|z\| 43.1) [15.5] | 0/5 (max\|z\| 43.1) [16.6] | 0/5 (max\|z\| 19.3) [12.2] | 0/5 (max\|z\| 94.7) [25.5] |
| faux_magnolia | 0/5 (max\|z\| 10.2) [15.6] | 0/5 (max\|z\| 14.0) [10.9] | 0/5 (max\|z\| 15.9) [12.8] | 0/5 (max\|z\| 164.8) [19.6] | 0/5 (max\|z\| 20.8) [17.9] | 0/5 (max\|z\| 89.8) [16.2] |
| uk_faculty | 0/5 (max\|z\| 28.4) [5.4] | 0/5 (max\|z\| 44.4) [18.4] | 0/5 (max\|z\| 42.4) [12.6] | 0/5 (max\|z\| 43.1) [16.6] | 0/5 (max\|z\| 45.2) [17.4] | 0/5 (max\|z\| 45.8) [22.6] |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — first batch (10 test networks, unchanged) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.0 [3.0] | 5/5 · 533.9 [15.7] | 2/5 · 531.7 [21.5] | 5/5 · 539.6 [15.4] | 4/5 · 555.8 [20.4] | 4/5 · 529.1 [17.0] |
| lazega | 0/5 (max\|z\| 11.3) [9.8] | 0/5 (max\|z\| 26.3) [24.8] | 0/5 (max\|z\| 11.6) [14.0] | 0/5 (max\|z\| 9.8) [14.2] | 0/5 (max\|z\| 10.3) [20.0] | 1/5 · 4148.5 [10.2] |
| noordin_top | 5/5 · 1153.4 [3.4] | 0/5 (max\|z\| 12.9) [27.0] | 0/5 (max\|z\| 6.7) [22.6] | 4/5 · 1175.6 [10.0] | 2/5 · 1210.0 [14.2] | 2/5 (max\|z\| 4.5) [15.8] |
| faux_mesa | 5/5 · 1764.7 [3.0] | 3/5 · 1993.0 [19.6] | 1/5 · 1785.2 [22.2] | 2/5 · 1799.5 [19.6] | 3/5 · 1817.1 [17.0] | 5/5 · 1814.0 [11.6] |
| faux_dixon | 1/5 · 8463.4 [7.6] | 0/5 (max\|z\| 52.3) [19.7] | 0/5 (max\|z\| 29.5) [17.4] | 0/5 (max\|z\| 26.0) [15.5] | 0/5 (max\|z\| 21.3) [13.4] | 0/5 (max\|z\| 40.8) [19.4] |
| faux_desert | 5/5 · 2634.0 [3.0] | 0/5 (max\|z\| 6.9) [23.2] | 0/5 (max\|z\| 6.6) [18.6] | 2/5 · 2888.8 [12.6] | 2/5 · 2911.3 [17.8] | 3/5 · 2734.7 [17.8] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 6 | 6 / 0 / 0 | 4.97 | 21.67 | 0.031 | 0.156 |
| hill-climb from null | 6 | 6 / 0 / 0 | 4.97 | 19.38 | 0.031 | 0.156 |
| random local search | 6 | 6 / 0 / 0 | 4.97 | 14.55 | 0.031 | 0.156 |
| random | 6 | 6 / 0 / 0 | 4.97 | 17.13 | 0.031 | 0.156 |
| TPE | 6 | 6 / 0 / 0 | 4.97 | 15.30 | 0.031 | 0.156 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [12.5] | 0/5 (max\|z\| 388.0) [6.4] | 0/5 (max\|z\| 6451.6) [12.8] | 0/5 (max\|z\| 8709.2) [13.4] | 0/5 (max\|z\| 10933.6) [21.9] | 0/5 (none eligible) [26.0] |
| enron_emails | 0/5 (max\|z\| 219.3) [8.6] | 0/5 (max\|z\| 350.2) [23.1] | 0/5 (max\|z\| 276.3) [19.3] | 0/5 (max\|z\| 219.3) [12.6] | 0/5 (max\|z\| 219.3) [13.9] | 0/5 (max\|z\| 213.2) [15.5] |
| faux_magnolia | 0/5 (none eligible) [24.5] | 0/5 (max\|z\| 14.0) [15.6] | 0/5 (max\|z\| 15.9) [10.5] | 0/5 (max\|z\| 18.0) [17.9] | 0/5 (max\|z\| 15.9) [14.8] | 0/5 (max\|z\| 14.1) [9.7] |
| uk_faculty | 0/5 (max\|z\| 28.4) [6.2] | 0/5 (max\|z\| 42.4) [17.1] | 0/5 (max\|z\| 42.4) [9.7] | 0/5 (max\|z\| 44.4) [17.5] | 0/5 (max\|z\| 43.8) [18.5] | 0/5 (max\|z\| 45.8) [24.0] |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 505/527.

### The same order scored on every network of the set — first batch (10 test networks, unchanged) — S_eval-L

| b | Forge vs | Forge better / equal / worse | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| 7 | stepwise | 8 / 0 / 2 | 7.82 | 17.07 | 0.020 | 0.039 |
| 7 | hill-climb from null | 7 / 0 / 3 | 7.82 | 15.96 | 0.027 | 0.039 |
| 7 | random local search | 9 / 0 / 1 | 7.82 | 16.10 | 0.010 | 0.029 |
| 7 | random | 10 / 0 / 0 | 7.82 | 16.95 | 0.002 | 0.010 |
| 7 | TPE | 10 / 0 / 0 | 7.82 | 19.10 | 0.002 | 0.010 |
| 12 | stepwise | 8 / 0 / 2 | 8.16 | 19.22 | 0.010 | 0.049 |
| 12 | hill-climb from null | 9 / 0 / 1 | 8.16 | 16.86 | 0.027 | 0.059 |
| 12 | random local search | 9 / 0 / 1 | 8.16 | 14.87 | 0.020 | 0.059 |
| 12 | random | 9 / 0 / 1 | 8.16 | 17.19 | 0.014 | 0.055 |
| 12 | TPE | 9 / 0 / 1 | 8.16 | 16.70 | 0.064 | 0.064 |

### Appendix: the same table under the original S_eval

### (B) Adequacy-then-BIC order, mean rank, 7 fits — first batch (10 test networks, unchanged) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.1 [3.0] | 0/5 (max\|z\| 9.2) [23.2] | 1/5 · 534.7 [20.4] | 4/5 · 562.8 [15.4] | 3/5 · 568.8 [17.6] | 4/5 · 541.3 [13.4] |
| noordin_top | 5/5 · 1152.0 [3.4] | 0/5 (max\|z\| 10.5) [19.8] | 0/5 (max\|z\| 15.3) [21.6] | 3/5 · 1214.8 [14.2] | 2/5 · 1209.4 [12.0] | 0/5 (max\|z\| 17.0) [22.0] |
| faux_mesa | 5/5 · 1767.3 [3.0] | 1/5 · 1994.1 [17.2] | 2/5 · 1770.9 [18.4] | 1/5 (max\|z\| 33.6) [24.0] | 1/5 · 1815.8 [19.0] | 4/5 · 1818.3 [11.4] |
| faux_desert | 4/5 · 2635.8 [4.0] | 0/5 (max\|z\| 39.4) [19.4] | 0/5 (max\|z\| 32.6) [19.6] | 2/5 · 2889.9 [14.8] | 2/5 · 3056.9 [18.0] | 1/5 · 3098.8 [17.2] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 4 / 0 / 0 | 3.35 | 19.90 | 0.125 | 0.625 |
| hill-climb from null | 4 | 4 / 0 / 0 | 3.35 | 20.00 | 0.125 | 0.625 |
| random local search | 4 | 4 / 0 / 0 | 3.35 | 17.10 | 0.125 | 0.625 |
| random | 4 | 4 / 0 / 0 | 3.35 | 16.65 | 0.125 | 0.625 |
| TPE | 4 | 4 / 0 / 0 | 3.35 | 16.00 | 0.125 | 0.625 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega | 0/5 (max\|z\| 10.3) [7.8] | 0/5 (max\|z\| 34.5) [26.0] | 0/5 (max\|z\| 12.1) [15.4] | 0/5 (max\|z\| 20.4) [16.8] | 0/5 (max\|z\| 12.0) [14.0] | 0/5 (max\|z\| 11.0) [13.0] |
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [11.2] | 0/5 (max\|z\| 8642.8) [8.8] | 0/5 (max\|z\| 8642.8) [10.3] | 0/5 (max\|z\| 13158.0) [17.0] | 0/5 (max\|z\| 7067.4) [19.2] | 0/5 (none eligible) [26.5] |
| enron_emails | 0/5 (max\|z\| 221.2) [14.4] | 0/5 (max\|z\| 1446.4) [16.2] | 0/5 (max\|z\| 1060.9) [13.9] | 0/5 (max\|z\| 221.2) [10.2] | 0/5 (max\|z\| 217.3) [17.7] | 0/5 (max\|z\| 1155.7) [20.6] |
| faux_dixon | 0/5 (max\|z\| 57.0) [18.8] | 0/5 (max\|z\| 52.9) [8.2] | 0/5 (max\|z\| 37.1) [10.5] | 0/5 (max\|z\| 47.3) [10.8] | 0/5 (none eligible) [25.0] | 0/5 (max\|z\| 97.6) [19.7] |
| faux_magnolia | 0/5 (max\|z\| 11.7) [11.4] | 0/5 (max\|z\| 13.9) [11.9] | 0/5 (max\|z\| 18.7) [13.2] | 0/5 (max\|z\| 164.4) [19.0] | 0/5 (max\|z\| 15.9) [14.7] | 0/5 (max\|z\| 165.4) [22.8] |
| uk_faculty | 0/5 (max\|z\| 32.0) [19.6] | 0/5 (max\|z\| 51.7) [18.4] | 0/5 (max\|z\| 51.7) [14.4] | 0/5 (max\|z\| 44.7) [13.0] | 0/5 (max\|z\| 48.7) [16.2] | 0/5 (max\|z\| 41.7) [11.4] |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — first batch (10 test networks, unchanged) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.1 [3.0] | 2/5 · 535.3 [21.3] | 2/5 · 531.5 [18.5] | 4/5 · 536.6 [14.9] | 3/5 · 555.1 [17.7] | 3/5 · 524.8 [17.6] |
| lazega | 0/5 (max\|z\| 11.0) [9.8] | 0/5 (max\|z\| 23.8) [26.6] | 0/5 (max\|z\| 11.5) [14.2] | 0/5 (max\|z\| 10.4) [16.4] | 0/5 (max\|z\| 12.0) [14.6] | 1/5 · 4148.3 [11.4] |
| noordin_top | 5/5 · 1152.0 [3.4] | 0/5 (max\|z\| 10.5) [25.2] | 0/5 (max\|z\| 6.3) [21.6] | 4/5 · 1176.1 [9.6] | 2/5 · 1209.4 [14.6] | 1/5 (max\|z\| 4.8) [18.6] |
| faux_mesa | 5/5 · 1767.3 [3.0] | 3/5 · 1994.1 [18.8] | 1/5 · 1785.7 [21.4] | 2/5 · 1797.2 [21.8] | 3/5 · 1815.4 [16.0] | 5/5 · 1817.2 [12.0] |
| faux_magnolia | 1/5 · 12025.0 [21.0] | 0/5 (max\|z\| 13.9) [17.6] | 0/5 (max\|z\| 18.7) [12.1] | 0/5 (max\|z\| 20.6) [14.6] | 0/5 (max\|z\| 15.9) [12.4] | 0/5 (max\|z\| 20.0) [15.3] |
| faux_desert | 4/5 · 2632.2 [4.6] | 0/5 (max\|z\| 6.7) [24.0] | 0/5 (max\|z\| 9.0) [21.6] | 2/5 · 2889.9 [13.8] | 2/5 · 3056.9 [18.6] | 4/5 · 2916.0 [10.4] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 6 | 5 / 0 / 1 | 7.47 | 22.25 | 0.062 | 0.312 |
| hill-climb from null | 6 | 5 / 0 / 1 | 7.47 | 18.23 | 0.094 | 0.375 |
| random local search | 6 | 5 / 0 / 1 | 7.47 | 15.18 | 0.094 | 0.375 |
| random | 6 | 5 / 0 / 1 | 7.47 | 15.65 | 0.094 | 0.375 |
| TPE | 6 | 5 / 0 / 1 | 7.47 | 14.22 | 0.094 | 0.375 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [13.4] | 0/5 (max\|z\| 388.0) [6.8] | 0/5 (max\|z\| 8510.0) [10.8] | 0/5 (max\|z\| 8642.8) [14.4] | 0/5 (max\|z\| 7067.4) [21.1] | 0/5 (none eligible) [26.5] |
| enron_emails | 0/5 (max\|z\| 221.2) [12.0] | 0/5 (max\|z\| 992.2) [22.5] | 0/5 (max\|z\| 221.2) [18.8] | 0/5 (max\|z\| 221.2) [13.0] | 0/5 (max\|z\| 217.3) [11.2] | 0/5 (max\|z\| 217.3) [15.5] |
| faux_dixon | 0/5 (max\|z\| 45.1) [20.1] | 0/5 (max\|z\| 52.9) [12.1] | 0/5 (max\|z\| 28.8) [10.4] | 0/5 (max\|z\| 28.6) [10.7] | 0/5 (max\|z\| 95.2) [25.6] | 0/5 (max\|z\| 44.2) [14.1] |
| uk_faculty | 0/5 (none eligible) [27.5] | 0/5 (max\|z\| 51.7) [17.9] | 0/5 (max\|z\| 39.9) [9.7] | 0/5 (max\|z\| 44.7) [11.1] | 0/5 (max\|z\| 44.7) [13.1] | 0/5 (max\|z\| 34.8) [13.7] |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 345/500.

### Appendix: median best-q (PROTOCOL 8 as written) under the original S_eval

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — first batch (10 test networks, unchanged) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.14 | 41.51 | 8.07 | 2.14 | 2.16 | 2.04 | T W T T T |
| lazega | 10.26 | 45.08 | 12.10 | 20.44 | 11.99 | 10.96 | W T W T T |
| noordin_top | 2.92 | 10.54 | 15.32 | 3.48 | 4.09 | 28.97 | W W T T W |
| manufacturing_emails | 13158.00 | 8642.80 | 8642.80 | 13158.00 | none eligible | none eligible | L L T W W |
| enron_emails | 221.24 | 1900.63 | 1900.63 | 221.24 | none eligible | none eligible | T T T W W |
| faux_mesa | 3.21 | 5.19 | 30.78 | 33.59 | 36.29 | 2.39 | W W W W T |
| faux_dixon | none eligible | 52.90 | 47.29 | 47.29 | none eligible | 104.58 | L L L T L |
| faux_magnolia | 12.02 | 13.90 | 18.73 | 164.70 | 18.61 | 172.59 | T W W W W |
| faux_desert | 3.80 | 39.41 | 32.57 | 8.97 | 25.35 | 5.18 | W W W W T |
| uk_faculty | none eligible | 51.72 | 51.72 | 44.70 | 48.70 | 41.73 | L L L L L |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 10 | 4 / 3 / 3 | 0.557 | 1.000 |
| hill-climb from null | 10 | 5 / 2 / 3 | 0.557 | 1.000 |
| random local search | 10 | 4 / 4 / 2 | 0.742 | 1.000 |
| random | 10 | 5 / 4 / 1 | 0.129 | 0.645 |
| TPE | 10 | 4 / 4 / 2 | 0.695 | 1.000 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — first batch (10 test networks, unchanged) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.14 | none eligible | 6.86 | 2.14 | 2.16 | 1.86 | W W T T T |
| lazega | 10.99 | 23.87 | 11.52 | 10.42 | 11.97 | 9.20 | W T T T T |
| noordin_top | 2.81 | 10.54 | 6.34 | 3.60 | 4.09 | 5.05 | W W T T W |
| manufacturing_emails | 13158.00 | 388.00 | 8510.00 | 8642.80 | none eligible | none eligible | L L L W W |
| enron_emails | 221.24 | 992.19 | 992.19 | 221.24 | 217.32 | 218.96 | T T T T T |
| faux_mesa | 2.01 | 2.79 | 30.78 | 16.64 | 5.07 | 2.37 | W W W W T |
| faux_dixon | none eligible | 52.90 | 28.80 | 28.60 | none eligible | 47.29 | L L L T L |
| faux_magnolia | none eligible | 28.45 | 18.73 | 27.78 | 18.61 | 24.97 | L L L L L |
| faux_desert | 3.30 | 6.66 | 9.02 | 5.89 | 6.52 | 3.45 | W W W W T |
| uk_faculty | none eligible | 51.72 | 39.91 | 44.70 | 44.70 | 41.73 | L L L L L |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 10 | 5 / 1 / 4 | 0.846 | 1.000 |
| hill-climb from null | 10 | 4 / 2 / 4 | 0.922 | 1.000 |
| random local search | 10 | 2 / 4 / 4 | 0.426 | 1.000 |
| random | 10 | 3 / 5 / 2 | 0.734 | 1.000 |
| TPE | 10 | 2 / 5 / 3 | 0.432 | 1.000 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 345/500.

### Appendix: median best-q under S_eval-L

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — first batch (10 test networks, unchanged) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.05 | 4.86 | 6.81 | 1.68 | 1.88 | 2.00 | W W T T T |
| lazega | 9.45 | 49.28 | 11.44 | 20.31 | 12.93 | 10.43 | W W W W T |
| noordin_top | 2.75 | 12.91 | 13.26 | 3.41 | 4.36 | 5.10 | W W T T W |
| manufacturing_emails | 13158.00 | 8709.20 | 8709.20 | 13158.00 | none eligible | none eligible | L L T W W |
| enron_emails | 219.33 | 350.18 | 273.78 | 219.33 | none eligible | 2858.63 | W W T W W |
| faux_mesa | 3.25 | 5.55 | 31.64 | 9.15 | 36.67 | 2.76 | W W W W T |
| faux_dixon | 9.27 | 52.28 | 43.08 | 43.08 | 21.28 | 107.02 | W W W W W |
| faux_magnolia | 28.76 | 14.03 | 15.88 | 166.00 | 166.00 | 165.46 | T T W W W |
| faux_desert | 2.94 | 41.11 | 32.75 | 7.79 | 3.98 | none eligible | W W W W W |
| uk_faculty | 28.45 | 44.37 | 42.36 | 43.07 | 45.24 | 63.46 | W T W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 10 | 8 / 1 / 1 | 0.027 | 0.055 |
| hill-climb from null | 10 | 7 / 2 / 1 | 0.064 | 0.064 |
| random local search | 10 | 6 / 4 / 0 | 0.016 | 0.055 |
| random | 10 | 8 / 2 / 0 | 0.004 | 0.020 |
| TPE | 10 | 7 / 3 / 0 | 0.014 | 0.055 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — first batch (10 test networks, unchanged) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.05 | 1.50 | 4.86 | 1.83 | 1.91 | 1.72 | L W T T T |
| lazega | 11.31 | 27.12 | 11.61 | 9.84 | 23.23 | 8.56 | W T T W L |
| noordin_top | 2.55 | 12.91 | 6.70 | 3.53 | 4.36 | 4.51 | W W W W W |
| manufacturing_emails | 13158.00 | 388.00 | 8709.20 | 8709.20 | none eligible | none eligible | L L L W W |
| enron_emails | 219.33 | 350.18 | 276.35 | 219.33 | 219.33 | 214.94 | W W T T T |
| faux_mesa | 2.14 | 2.96 | 31.64 | 9.15 | 4.85 | none eligible | T W W W W |
| faux_dixon | 6.78 | 52.28 | 29.53 | 25.98 | 21.28 | 43.08 | W W W W W |
| faux_magnolia | none eligible | 28.46 | 15.88 | none eligible | 20.79 | 14.07 | L L T L L |
| faux_desert | 2.63 | 6.86 | 6.61 | 5.02 | 3.98 | 3.62 | W W W W W |
| uk_faculty | 28.45 | 42.36 | 42.36 | 44.37 | 43.79 | 63.46 | T T W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 10 | 5 / 2 / 3 | 0.492 | 0.742 |
| hill-climb from null | 10 | 6 / 2 / 2 | 0.193 | 0.742 |
| random local search | 10 | 5 / 4 / 1 | 0.148 | 0.742 |
| random | 10 | 7 / 2 / 1 | 0.164 | 0.742 |
| TPE | 10 | 6 / 2 / 2 | 0.232 | 0.742 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 505/527.

## second batch (7 test networks)

### Main table: adequacy-then-BIC mean rank under S_eval-L (PROTOCOL 8a)

### (B) Adequacy-then-BIC order, mean rank, 7 fits — second batch (7 test networks) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| karate | 5/5 · 393.2 [13.6] | 5/5 · 411.6 [26.8] | 5/5 · 361.5 [11.0] | 5/5 · 361.2 [10.4] | 5/5 · 402.9 [16.4] | 5/5 · 367.3 [14.8] |
| vdbunt_students | 4/5 · 330.9 [7.9] | 0/5 (max\|z\| 5.7) [24.0] | 2/5 · 416.6 [21.2] | 3/5 · 357.6 [13.7] | 4/5 · 362.3 [12.1] | 4/5 · 363.4 [14.1] |
| chemnet | 0/5 (max\|z\| 5.0) [4.8] | 0/5 (max\|z\| 25.0) [23.3] | 0/5 (max\|z\| 23.5) [24.3] | 0/5 (max\|z\| 12.7) [15.8] | 1/5 · 1117.1 [10.0] | 0/5 (max\|z\| 6.6) [14.8] |
| swiss_coauthor | 5/5 · 1376.3 [3.0] | 0/5 (max\|z\| 40.8) [25.6] | 0/5 (max\|z\| 41.0) [23.8] | 2/5 · 1462.8 [10.0] | 2/5 · 1488.1 [12.4] | 0/5 (max\|z\| 22.3) [18.2] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 4 / 0 / 0 | 7.33 | 24.93 | 0.125 | 0.625 |
| hill-climb from null | 4 | 3 / 0 / 1 | 7.33 | 20.07 | 0.250 | 0.625 |
| random local search | 4 | 3 / 0 / 1 | 7.33 | 12.47 | 0.250 | 0.625 |
| random | 4 | 4 / 0 / 0 | 7.33 | 12.72 | 0.125 | 0.625 |
| TPE | 4 | 4 / 0 / 0 | 7.33 | 15.47 | 0.125 | 0.625 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| addhealth_c3 | 0/5 (max\|z\| 22.1) [15.4] | 0/5 (max\|z\| 17.6) [13.0] | 0/5 (max\|z\| 20.4) [13.2] | 0/5 (max\|z\| 17.5) [13.2] | 1/5 (max\|z\| 21.5) [16.0] | 0/5 (max\|z\| 21.8) [22.2] |
| french_blogs | 0/5 (max\|z\| 60.9) [18.7] | 0/5 (max\|z\| 75.5) [18.5] | 0/5 (max\|z\| 75.5) [9.8] | 0/5 (max\|z\| 81.4) [16.8] | 0/5 (max\|z\| 74.7) [10.8] | 0/5 (max\|z\| 431.9) [18.4] |
| mcfarland_c508 | 0/5 (max\|z\| 5.4) [6.2] | 0/5 (max\|z\| 7.2) [22.1] | 0/5 (max\|z\| 6.9) [18.6] | 0/5 (max\|z\| 7.2) [18.5] | 0/5 (max\|z\| 6.1) [14.0] | 0/5 (max\|z\| 5.9) [13.6] |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — second batch (7 test networks) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| karate | 5/5 · 361.9 [11.8] | 5/5 · 411.6 [28.0] | 5/5 · 361.4 [9.1] | 5/5 · 361.2 [12.1] | 5/5 · 361.5 [14.6] | 5/5 · 365.1 [17.4] |
| vdbunt_students | 5/5 · 331.4 [3.0] | 0/5 (max\|z\| 4.9) [25.2] | 2/5 · 416.6 [19.6] | 3/5 · 355.7 [15.9] | 4/5 · 362.3 [14.3] | 4/5 · 363.4 [15.0] |
| chemnet | 1/5 · 737.7 [4.4] | 0/5 (max\|z\| 22.8) [23.4] | 0/5 (max\|z\| 15.0) [21.6] | 0/5 (max\|z\| 11.9) [18.2] | 1/5 · 1117.1 [10.0] | 0/5 (max\|z\| 6.6) [15.4] |
| swiss_coauthor | 5/5 · 1354.6 [3.0] | 0/5 (max\|z\| 40.5) [25.0] | 0/5 (max\|z\| 29.9) [19.6] | 0/5 (max\|z\| 15.5) [17.8] | 2/5 · 1488.1 [11.2] | 0/5 (max\|z\| 22.3) [16.4] |
| addhealth_c3 | 0/5 (max\|z\| 5.9) [11.0] | 0/5 (max\|z\| 17.6) [19.4] | 0/5 (max\|z\| 17.4) [18.6] | 0/5 (max\|z\| 16.8) [16.8] | 1/5 (max\|z\| 6.2) [7.2] | 1/5 · 688.2 [20.0] |
| mcfarland_c508 | 2/5 · 524.7 [3.4] | 0/5 (max\|z\| 7.2) [21.4] | 0/5 (max\|z\| 6.9) [18.9] | 0/5 (max\|z\| 6.6) [17.3] | 0/5 (max\|z\| 6.1) [14.8] | 0/5 (max\|z\| 4.5) [17.2] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 6 | 6 / 0 / 0 | 6.10 | 23.73 | 0.031 | 0.156 |
| hill-climb from null | 6 | 5 / 0 / 1 | 6.10 | 17.90 | 0.062 | 0.156 |
| random local search | 6 | 6 / 0 / 0 | 6.10 | 16.35 | 0.031 | 0.156 |
| random | 6 | 5 / 0 / 1 | 6.10 | 12.02 | 0.094 | 0.156 |
| TPE | 6 | 6 / 0 / 0 | 6.10 | 16.90 | 0.031 | 0.156 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| french_blogs | 0/5 (max\|z\| 80.8) [16.9] | 0/5 (max\|z\| 75.5) [17.7] | 0/5 (max\|z\| 38.7) [12.6] | 0/5 (max\|z\| 38.4) [14.5] | 0/5 (max\|z\| 74.7) [13.8] | 0/5 (max\|z\| 82.1) [17.5] |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 391/391.

### The same order scored on every network of the set — second batch (7 test networks) — S_eval-L

| b | Forge vs | Forge better / equal / worse | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| 7 | stepwise | 5 / 0 / 2 | 9.94 | 21.90 | 0.078 | 0.312 |
| 7 | hill-climb from null | 4 / 0 / 3 | 9.94 | 17.41 | 0.219 | 0.656 |
| 7 | random local search | 4 / 0 / 3 | 9.94 | 14.06 | 0.219 | 0.656 |
| 7 | random | 6 / 0 / 1 | 9.94 | 13.10 | 0.219 | 0.656 |
| 7 | TPE | 6 / 0 / 1 | 9.94 | 16.59 | 0.031 | 0.156 |
| 12 | stepwise | 7 / 0 / 0 | 7.64 | 22.87 | 0.016 | 0.078 |
| 12 | hill-climb from null | 5 / 0 / 2 | 7.64 | 17.14 | 0.078 | 0.156 |
| 12 | random local search | 6 / 0 / 1 | 7.64 | 16.09 | 0.047 | 0.141 |
| 12 | random | 5 / 0 / 2 | 7.64 | 12.27 | 0.156 | 0.156 |
| 12 | TPE | 7 / 0 / 0 | 7.64 | 16.99 | 0.016 | 0.078 |

### Appendix: the same table under the original S_eval

### (B) Adequacy-then-BIC order, mean rank, 7 fits — second batch (7 test networks) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| karate | 5/5 · 393.0 [13.6] | 2/5 · 433.3 [27.4] | 5/5 · 362.0 [9.6] | 5/5 · 361.3 [9.4] | 4/5 · 382.6 [18.2] | 5/5 · 366.9 [14.8] |
| vdbunt_students | 5/5 · 331.2 [5.0] | 0/5 (max\|z\| 6.2) [25.6] | 2/5 · 416.7 [22.4] | 3/5 · 357.4 [15.5] | 4/5 · 361.9 [13.5] | 5/5 · 363.1 [11.0] |
| chemnet | 1/5 · 731.5 [3.8] | 0/5 (max\|z\| 27.8) [24.9] | 0/5 (max\|z\| 22.8) [22.7] | 0/5 (max\|z\| 11.7) [14.8] | 0/5 (max\|z\| 10.0) [16.0] | 0/5 (max\|z\| 6.6) [10.8] |
| swiss_coauthor | 5/5 · 1375.5 [3.0] | 0/5 (max\|z\| 42.5) [24.8] | 0/5 (max\|z\| 39.1) [22.8] | 2/5 · 1464.3 [9.8] | 2/5 · 1486.7 [16.2] | 0/5 (max\|z\| 20.0) [16.4] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 4 / 0 / 0 | 6.35 | 25.68 | 0.125 | 0.625 |
| hill-climb from null | 4 | 3 / 0 / 1 | 6.35 | 19.38 | 0.250 | 0.625 |
| random local search | 4 | 3 / 0 / 1 | 6.35 | 12.38 | 0.250 | 0.625 |
| random | 4 | 4 / 0 / 0 | 6.35 | 15.97 | 0.125 | 0.625 |
| TPE | 4 | 4 / 0 / 0 | 6.35 | 13.25 | 0.125 | 0.625 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| addhealth_c3 | 0/5 (max\|z\| 21.8) [16.0] | 0/5 (max\|z\| 17.5) [12.0] | 0/5 (max\|z\| 17.9) [13.4] | 0/5 (max\|z\| 18.8) [13.8] | 0/5 (max\|z\| 21.0) [14.8] | 0/5 (max\|z\| 22.1) [23.0] |
| french_blogs | 0/5 (max\|z\| 87.0) [15.0] | 0/5 (max\|z\| 87.0) [14.6] | 0/5 (max\|z\| 76.0) [12.8] | 0/5 (max\|z\| 82.9) [16.5] | 0/5 (max\|z\| 75.7) [11.8] | 0/5 (max\|z\| 329.1) [22.3] |
| mcfarland_c508 | 0/5 (max\|z\| 5.2) [6.0] | 0/5 (max\|z\| 6.9) [24.5] | 0/5 (max\|z\| 6.5) [19.4] | 0/5 (max\|z\| 6.3) [18.1] | 0/5 (max\|z\| 6.0) [14.6] | 0/5 (max\|z\| 6.2) [10.4] |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — second batch (7 test networks) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| karate | 5/5 · 361.8 [10.2] | 0/5 (max\|z\| 4.1) [28.0] | 5/5 · 361.1 [8.9] | 5/5 · 361.3 [11.5] | 5/5 · 362.3 [16.4] | 5/5 · 365.9 [18.0] |
| vdbunt_students | 5/5 · 331.2 [3.0] | 0/5 (max\|z\| 5.0) [26.2] | 2/5 · 416.6 [20.8] | 3/5 · 355.1 [16.3] | 4/5 · 361.9 [14.9] | 5/5 · 363.1 [11.8] |
| chemnet | 1/5 · 798.9 [3.6] | 0/5 (max\|z\| 24.1) [25.4] | 0/5 (max\|z\| 15.7) [21.6] | 0/5 (max\|z\| 11.7) [15.6] | 0/5 (max\|z\| 8.6) [15.8] | 0/5 (max\|z\| 6.6) [11.0] |
| swiss_coauthor | 5/5 · 1354.0 [3.0] | 0/5 (max\|z\| 40.8) [26.6] | 0/5 (max\|z\| 30.6) [21.4] | 2/5 · 1435.8 [10.0] | 2/5 · 1486.7 [13.4] | 0/5 (max\|z\| 20.0) [18.6] |
| addhealth_c3 | 0/5 (max\|z\| 10.9) [14.5] | 0/5 (max\|z\| 17.5) [17.2] | 0/5 (max\|z\| 18.5) [20.9] | 0/5 (max\|z\| 16.5) [15.8] | 0/5 (max\|z\| 6.9) [5.8] | 1/5 · 689.7 [18.8] |
| mcfarland_c508 | 4/5 · 529.1 [3.2] | 0/5 (max\|z\| 7.0) [25.6] | 0/5 (max\|z\| 6.5) [17.9] | 0/5 (max\|z\| 6.7) [17.5] | 0/5 (max\|z\| 6.0) [17.8] | 1/5 (max\|z\| 5.4) [11.0] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 6 | 6 / 0 / 0 | 6.25 | 24.83 | 0.031 | 0.156 |
| hill-climb from null | 6 | 5 / 0 / 1 | 6.25 | 18.58 | 0.062 | 0.156 |
| random local search | 6 | 6 / 0 / 0 | 6.25 | 14.45 | 0.031 | 0.156 |
| random | 6 | 5 / 0 / 1 | 6.25 | 14.02 | 0.094 | 0.156 |
| TPE | 6 | 6 / 0 / 0 | 6.25 | 14.87 | 0.031 | 0.156 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| french_blogs | 0/5 (max\|z\| 81.6) [16.3] | 0/5 (max\|z\| 76.0) [16.5] | 0/5 (max\|z\| 40.3) [13.0] | 0/5 (max\|z\| 76.0) [13.5] | 0/5 (max\|z\| 75.7) [14.5] | 0/5 (max\|z\| 83.5) [19.2] |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 359/404.

### Appendix: median best-q (PROTOCOL 8 as written) under the original S_eval

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — second batch (7 test networks) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| karate | 3.23 | 2.66 | 2.43 | 2.33 | 2.58 | 2.19 | T L T T L |
| vdbunt_students | 1.89 | 6.21 | 4.57 | 3.10 | 1.91 | 1.79 | W W W T T |
| chemnet | 5.32 | 27.77 | 22.84 | 11.74 | 10.81 | 6.63 | W W W W W |
| swiss_coauthor | 1.79 | 42.52 | 39.10 | 12.91 | 21.41 | 19.98 | W W W W W |
| addhealth_c3 | 21.78 | 17.50 | 17.93 | 18.75 | 21.04 | 26.63 | T T T T T |
| french_blogs | 87.04 | 87.04 | 76.03 | 82.93 | 79.04 | none eligible | T T T T W |
| mcfarland_c508 | 5.17 | 6.86 | 6.45 | 6.35 | 5.97 | 6.15 | W W W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 7 | 4 / 3 / 0 | 0.156 | 0.781 |
| hill-climb from null | 7 | 4 / 2 / 1 | 0.297 | 0.891 |
| random local search | 7 | 4 / 3 / 0 | 0.297 | 0.891 |
| random | 7 | 3 / 4 / 0 | 0.578 | 0.891 |
| TPE | 7 | 4 / 2 / 1 | 0.219 | 0.875 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — second batch (7 test networks) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| karate | 2.55 | 2.66 | 2.43 | 2.28 | 2.33 | 2.19 | T T T T T |
| vdbunt_students | 1.64 | 5.03 | 4.09 | 3.29 | 1.91 | 1.79 | W W W W T |
| chemnet | 5.32 | 24.10 | 15.73 | 11.74 | 9.27 | 6.63 | W T W W W |
| swiss_coauthor | 1.80 | 40.77 | 30.63 | 14.93 | 12.67 | 19.98 | W W W W W |
| addhealth_c3 | 15.87 | 17.50 | 19.52 | 16.48 | 6.93 | 23.36 | T T T T T |
| french_blogs | 81.56 | 76.03 | 40.32 | 76.03 | 79.04 | 85.45 | T L T T T |
| mcfarland_c508 | 4.04 | 7.17 | 6.45 | 6.70 | 5.97 | 5.35 | W W W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 7 | 4 / 3 / 0 | 0.047 | 0.234 |
| hill-climb from null | 7 | 3 / 3 / 1 | 0.156 | 0.469 |
| random local search | 7 | 4 / 3 / 0 | 0.156 | 0.469 |
| random | 7 | 4 / 3 / 0 | 0.469 | 0.469 |
| TPE | 7 | 3 / 4 / 0 | 0.078 | 0.312 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 359/404.

### Appendix: median best-q under S_eval-L

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — second batch (7 test networks) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| karate | 3.57 | 2.73 | 2.27 | 2.40 | 2.60 | 2.16 | L L L L L |
| vdbunt_students | none eligible | 5.73 | 4.97 | 3.17 | 2.01 | 1.87 | L L L L L |
| chemnet | 4.96 | 24.97 | 23.50 | 12.70 | 9.89 | 6.56 | W W W W W |
| swiss_coauthor | 1.70 | 40.78 | 41.00 | 12.79 | 11.81 | 22.27 | W W W W W |
| addhealth_c3 | 22.11 | 17.58 | 20.42 | 17.50 | 21.48 | 27.44 | T T T T T |
| french_blogs | none eligible | none eligible | 75.50 | 81.79 | 80.56 | 613.57 | T L L L L |
| mcfarland_c508 | 5.43 | 7.23 | 6.95 | 7.21 | 6.14 | 6.23 | T T W T T |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 7 | 2 / 3 / 2 | 0.844 | 1.000 |
| hill-climb from null | 7 | 2 / 2 / 3 | 0.688 | 1.000 |
| random local search | 7 | 3 / 1 / 3 | 0.688 | 1.000 |
| random | 7 | 2 / 2 / 3 | 0.688 | 1.000 |
| TPE | 7 | 2 / 2 / 3 | 0.688 | 1.000 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — second batch (7 test networks) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| karate | 2.23 | 2.56 | 2.23 | 2.30 | 2.22 | 2.16 | T T T T T |
| vdbunt_students | none eligible | 4.90 | 4.16 | 4.18 | 2.01 | 1.87 | L L L L L |
| chemnet | 4.96 | 22.80 | 15.04 | 11.85 | 5.83 | 6.56 | W W W T W |
| swiss_coauthor | 1.70 | 40.48 | 29.91 | 12.79 | 12.88 | 22.27 | W W W W W |
| addhealth_c3 | 5.85 | 17.58 | 17.38 | 16.76 | 6.21 | 22.23 | W W W T W |
| french_blogs | 80.79 | 75.50 | 39.84 | 75.50 | 80.56 | 82.11 | T L T T T |
| mcfarland_c508 | 4.06 | 7.23 | 6.95 | 6.63 | 6.14 | 6.54 | W W W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 7 | 4 / 2 / 1 | 0.375 | 1.000 |
| hill-climb from null | 7 | 4 / 1 / 2 | 0.688 | 1.000 |
| random local search | 7 | 4 / 2 / 1 | 0.469 | 1.000 |
| random | 7 | 2 / 4 / 1 | 0.578 | 1.000 |
| TPE | 7 | 4 / 2 / 1 | 0.469 | 1.000 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 391/391.

## both batches (17 test networks)

### Main table: adequacy-then-BIC mean rank under S_eval-L (PROTOCOL 8a)

### (B) Adequacy-then-BIC order, mean rank, 7 fits — both batches (17 test networks) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.0 [3.0] | 2/5 · 533.9 [20.2] | 2/5 · 534.1 [20.9] | 5/5 · 561.6 [17.6] | 4/5 · 562.4 [19.0] | 5/5 · 533.9 [12.3] |
| noordin_top | 5/5 · 1153.4 [3.4] | 0/5 (max\|z\| 12.9) [21.2] | 0/5 (max\|z\| 13.3) [22.6] | 3/5 · 1214.8 [14.8] | 2/5 · 1210.0 [12.2] | 1/5 (max\|z\| 5.1) [18.8] |
| faux_mesa | 5/5 · 1764.7 [3.0] | 1/5 · 1993.0 [17.2] | 2/5 · 1771.1 [18.2] | 1/5 (max\|z\| 21.9) [21.8] | 1/5 · 1813.2 [18.0] | 3/5 · 1813.1 [14.8] |
| faux_desert | 4/5 · 2635.4 [7.5] | 0/5 (max\|z\| 41.1) [17.4] | 0/5 (max\|z\| 32.8) [15.8] | 2/5 · 2888.8 [13.7] | 2/5 · 2911.3 [16.3] | 1/5 · 2779.3 [22.3] |
| karate | 5/5 · 393.2 [13.6] | 5/5 · 411.6 [26.8] | 5/5 · 361.5 [11.0] | 5/5 · 361.2 [10.4] | 5/5 · 402.9 [16.4] | 5/5 · 367.3 [14.8] |
| vdbunt_students | 4/5 · 330.9 [7.9] | 0/5 (max\|z\| 5.7) [24.0] | 2/5 · 416.6 [21.2] | 3/5 · 357.6 [13.7] | 4/5 · 362.3 [12.1] | 4/5 · 363.4 [14.1] |
| chemnet | 0/5 (max\|z\| 5.0) [4.8] | 0/5 (max\|z\| 25.0) [23.3] | 0/5 (max\|z\| 23.5) [24.3] | 0/5 (max\|z\| 12.7) [15.8] | 1/5 · 1117.1 [10.0] | 0/5 (max\|z\| 6.6) [14.8] |
| swiss_coauthor | 5/5 · 1376.3 [3.0] | 0/5 (max\|z\| 40.8) [25.6] | 0/5 (max\|z\| 41.0) [23.8] | 2/5 · 1462.8 [10.0] | 2/5 · 1488.1 [12.4] | 0/5 (max\|z\| 22.3) [18.2] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 8 | 8 / 0 / 0 | 5.78 | 21.96 | 0.008 | 0.039 |
| hill-climb from null | 8 | 7 / 0 / 1 | 5.78 | 19.73 | 0.016 | 0.039 |
| random local search | 8 | 7 / 0 / 1 | 5.78 | 14.72 | 0.016 | 0.039 |
| random | 8 | 8 / 0 / 0 | 5.78 | 14.55 | 0.008 | 0.039 |
| TPE | 8 | 8 / 0 / 0 | 5.78 | 16.26 | 0.008 | 0.039 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega | 0/5 (max\|z\| 9.4) [6.8] | 0/5 (max\|z\| 38.2) [24.6] | 0/5 (max\|z\| 11.2) [17.4] | 0/5 (max\|z\| 20.3) [14.6] | 0/5 (max\|z\| 11.6) [17.4] | 0/5 (max\|z\| 10.4) [12.2] |
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [10.9] | 0/5 (max\|z\| 8709.2) [8.3] | 0/5 (max\|z\| 8709.2) [9.9] | 0/5 (max\|z\| 13158.0) [16.5] | 0/5 (max\|z\| 10933.6) [20.9] | 0/5 (none eligible) [26.5] |
| enron_emails | 0/5 (max\|z\| 219.3) [14.8] | 0/5 (max\|z\| 350.2) [17.1] | 0/5 (max\|z\| 273.8) [13.9] | 0/5 (max\|z\| 219.3) [9.2] | 0/5 (max\|z\| 210.1) [18.2] | 0/5 (max\|z\| 348.5) [19.8] |
| faux_dixon | 0/5 (max\|z\| 9.3) [7.8] | 0/5 (max\|z\| 52.3) [15.4] | 0/5 (max\|z\| 43.1) [15.5] | 0/5 (max\|z\| 43.1) [16.6] | 0/5 (max\|z\| 19.3) [12.2] | 0/5 (max\|z\| 94.7) [25.5] |
| faux_magnolia | 0/5 (max\|z\| 10.2) [15.6] | 0/5 (max\|z\| 14.0) [10.9] | 0/5 (max\|z\| 15.9) [12.8] | 0/5 (max\|z\| 164.8) [19.6] | 0/5 (max\|z\| 20.8) [17.9] | 0/5 (max\|z\| 89.8) [16.2] |
| uk_faculty | 0/5 (max\|z\| 28.4) [5.4] | 0/5 (max\|z\| 44.4) [18.4] | 0/5 (max\|z\| 42.4) [12.6] | 0/5 (max\|z\| 43.1) [16.6] | 0/5 (max\|z\| 45.2) [17.4] | 0/5 (max\|z\| 45.8) [22.6] |
| addhealth_c3 | 0/5 (max\|z\| 22.1) [15.4] | 0/5 (max\|z\| 17.6) [13.0] | 0/5 (max\|z\| 20.4) [13.2] | 0/5 (max\|z\| 17.5) [13.2] | 1/5 (max\|z\| 21.5) [16.0] | 0/5 (max\|z\| 21.8) [22.2] |
| french_blogs | 0/5 (max\|z\| 60.9) [18.7] | 0/5 (max\|z\| 75.5) [18.5] | 0/5 (max\|z\| 75.5) [9.8] | 0/5 (max\|z\| 81.4) [16.8] | 0/5 (max\|z\| 74.7) [10.8] | 0/5 (max\|z\| 431.9) [18.4] |
| mcfarland_c508 | 0/5 (max\|z\| 5.4) [6.2] | 0/5 (max\|z\| 7.2) [22.1] | 0/5 (max\|z\| 6.9) [18.6] | 0/5 (max\|z\| 7.2) [18.5] | 0/5 (max\|z\| 6.1) [14.0] | 0/5 (max\|z\| 5.9) [13.6] |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — both batches (17 test networks) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.0 [3.0] | 5/5 · 533.9 [15.7] | 2/5 · 531.7 [21.5] | 5/5 · 539.6 [15.4] | 4/5 · 555.8 [20.4] | 4/5 · 529.1 [17.0] |
| lazega | 0/5 (max\|z\| 11.3) [9.8] | 0/5 (max\|z\| 26.3) [24.8] | 0/5 (max\|z\| 11.6) [14.0] | 0/5 (max\|z\| 9.8) [14.2] | 0/5 (max\|z\| 10.3) [20.0] | 1/5 · 4148.5 [10.2] |
| noordin_top | 5/5 · 1153.4 [3.4] | 0/5 (max\|z\| 12.9) [27.0] | 0/5 (max\|z\| 6.7) [22.6] | 4/5 · 1175.6 [10.0] | 2/5 · 1210.0 [14.2] | 2/5 (max\|z\| 4.5) [15.8] |
| faux_mesa | 5/5 · 1764.7 [3.0] | 3/5 · 1993.0 [19.6] | 1/5 · 1785.2 [22.2] | 2/5 · 1799.5 [19.6] | 3/5 · 1817.1 [17.0] | 5/5 · 1814.0 [11.6] |
| faux_dixon | 1/5 · 8463.4 [7.6] | 0/5 (max\|z\| 52.3) [19.7] | 0/5 (max\|z\| 29.5) [17.4] | 0/5 (max\|z\| 26.0) [15.5] | 0/5 (max\|z\| 21.3) [13.4] | 0/5 (max\|z\| 40.8) [19.4] |
| faux_desert | 5/5 · 2634.0 [3.0] | 0/5 (max\|z\| 6.9) [23.2] | 0/5 (max\|z\| 6.6) [18.6] | 2/5 · 2888.8 [12.6] | 2/5 · 2911.3 [17.8] | 3/5 · 2734.7 [17.8] |
| karate | 5/5 · 361.9 [11.8] | 5/5 · 411.6 [28.0] | 5/5 · 361.4 [9.1] | 5/5 · 361.2 [12.1] | 5/5 · 361.5 [14.6] | 5/5 · 365.1 [17.4] |
| vdbunt_students | 5/5 · 331.4 [3.0] | 0/5 (max\|z\| 4.9) [25.2] | 2/5 · 416.6 [19.6] | 3/5 · 355.7 [15.9] | 4/5 · 362.3 [14.3] | 4/5 · 363.4 [15.0] |
| chemnet | 1/5 · 737.7 [4.4] | 0/5 (max\|z\| 22.8) [23.4] | 0/5 (max\|z\| 15.0) [21.6] | 0/5 (max\|z\| 11.9) [18.2] | 1/5 · 1117.1 [10.0] | 0/5 (max\|z\| 6.6) [15.4] |
| swiss_coauthor | 5/5 · 1354.6 [3.0] | 0/5 (max\|z\| 40.5) [25.0] | 0/5 (max\|z\| 29.9) [19.6] | 0/5 (max\|z\| 15.5) [17.8] | 2/5 · 1488.1 [11.2] | 0/5 (max\|z\| 22.3) [16.4] |
| addhealth_c3 | 0/5 (max\|z\| 5.9) [11.0] | 0/5 (max\|z\| 17.6) [19.4] | 0/5 (max\|z\| 17.4) [18.6] | 0/5 (max\|z\| 16.8) [16.8] | 1/5 (max\|z\| 6.2) [7.2] | 1/5 · 688.2 [20.0] |
| mcfarland_c508 | 2/5 · 524.7 [3.4] | 0/5 (max\|z\| 7.2) [21.4] | 0/5 (max\|z\| 6.9) [18.9] | 0/5 (max\|z\| 6.6) [17.3] | 0/5 (max\|z\| 6.1) [14.8] | 0/5 (max\|z\| 4.5) [17.2] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 12 | 12 / 0 / 0 | 5.53 | 22.70 | 0.000 | 0.002 |
| hill-climb from null | 12 | 11 / 0 / 1 | 5.53 | 18.64 | 0.001 | 0.002 |
| random local search | 12 | 12 / 0 / 0 | 5.53 | 15.45 | 0.000 | 0.002 |
| random | 12 | 11 / 0 / 1 | 5.53 | 14.57 | 0.001 | 0.002 |
| TPE | 12 | 12 / 0 / 0 | 5.53 | 16.10 | 0.000 | 0.002 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [12.5] | 0/5 (max\|z\| 388.0) [6.4] | 0/5 (max\|z\| 6451.6) [12.8] | 0/5 (max\|z\| 8709.2) [13.4] | 0/5 (max\|z\| 10933.6) [21.9] | 0/5 (none eligible) [26.0] |
| enron_emails | 0/5 (max\|z\| 219.3) [8.6] | 0/5 (max\|z\| 350.2) [23.1] | 0/5 (max\|z\| 276.3) [19.3] | 0/5 (max\|z\| 219.3) [12.6] | 0/5 (max\|z\| 219.3) [13.9] | 0/5 (max\|z\| 213.2) [15.5] |
| faux_magnolia | 0/5 (none eligible) [24.5] | 0/5 (max\|z\| 14.0) [15.6] | 0/5 (max\|z\| 15.9) [10.5] | 0/5 (max\|z\| 18.0) [17.9] | 0/5 (max\|z\| 15.9) [14.8] | 0/5 (max\|z\| 14.1) [9.7] |
| uk_faculty | 0/5 (max\|z\| 28.4) [6.2] | 0/5 (max\|z\| 42.4) [17.1] | 0/5 (max\|z\| 42.4) [9.7] | 0/5 (max\|z\| 44.4) [17.5] | 0/5 (max\|z\| 43.8) [18.5] | 0/5 (max\|z\| 45.8) [24.0] |
| french_blogs | 0/5 (max\|z\| 80.8) [16.9] | 0/5 (max\|z\| 75.5) [17.7] | 0/5 (max\|z\| 38.7) [12.6] | 0/5 (max\|z\| 38.4) [14.5] | 0/5 (max\|z\| 74.7) [13.8] | 0/5 (max\|z\| 82.1) [17.5] |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 896/918.

### The same order scored on every network of the set — both batches (17 test networks) — S_eval-L

| b | Forge vs | Forge better / equal / worse | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| 7 | stepwise | 13 / 0 / 4 | 8.69 | 19.06 | 0.001 | 0.003 |
| 7 | hill-climb from null | 11 / 0 / 6 | 8.69 | 16.56 | 0.011 | 0.011 |
| 7 | random local search | 13 / 0 / 4 | 8.69 | 15.26 | 0.001 | 0.003 |
| 7 | random | 16 / 0 / 1 | 8.69 | 15.36 | 0.001 | 0.002 |
| 7 | TPE | 16 / 0 / 1 | 8.69 | 18.06 | 0.000 | 0.000 |
| 12 | stepwise | 15 / 0 / 2 | 7.95 | 20.72 | 0.000 | 0.001 |
| 12 | hill-climb from null | 14 / 0 / 3 | 7.95 | 16.98 | 0.003 | 0.005 |
| 12 | random local search | 15 / 0 / 2 | 7.95 | 15.37 | 0.001 | 0.003 |
| 12 | random | 14 / 0 / 3 | 7.95 | 15.16 | 0.002 | 0.005 |
| 12 | TPE | 16 / 0 / 1 | 7.95 | 16.82 | 0.003 | 0.005 |

### Appendix: the same table under the original S_eval

### (B) Adequacy-then-BIC order, mean rank, 7 fits — both batches (17 test networks) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.1 [3.0] | 0/5 (max\|z\| 9.2) [23.2] | 1/5 · 534.7 [20.4] | 4/5 · 562.8 [15.4] | 3/5 · 568.8 [17.6] | 4/5 · 541.3 [13.4] |
| noordin_top | 5/5 · 1152.0 [3.4] | 0/5 (max\|z\| 10.5) [19.8] | 0/5 (max\|z\| 15.3) [21.6] | 3/5 · 1214.8 [14.2] | 2/5 · 1209.4 [12.0] | 0/5 (max\|z\| 17.0) [22.0] |
| faux_mesa | 5/5 · 1767.3 [3.0] | 1/5 · 1994.1 [17.2] | 2/5 · 1770.9 [18.4] | 1/5 (max\|z\| 33.6) [24.0] | 1/5 · 1815.8 [19.0] | 4/5 · 1818.3 [11.4] |
| faux_desert | 4/5 · 2635.8 [4.0] | 0/5 (max\|z\| 39.4) [19.4] | 0/5 (max\|z\| 32.6) [19.6] | 2/5 · 2889.9 [14.8] | 2/5 · 3056.9 [18.0] | 1/5 · 3098.8 [17.2] |
| karate | 5/5 · 393.0 [13.6] | 2/5 · 433.3 [27.4] | 5/5 · 362.0 [9.6] | 5/5 · 361.3 [9.4] | 4/5 · 382.6 [18.2] | 5/5 · 366.9 [14.8] |
| vdbunt_students | 5/5 · 331.2 [5.0] | 0/5 (max\|z\| 6.2) [25.6] | 2/5 · 416.7 [22.4] | 3/5 · 357.4 [15.5] | 4/5 · 361.9 [13.5] | 5/5 · 363.1 [11.0] |
| chemnet | 1/5 · 731.5 [3.8] | 0/5 (max\|z\| 27.8) [24.9] | 0/5 (max\|z\| 22.8) [22.7] | 0/5 (max\|z\| 11.7) [14.8] | 0/5 (max\|z\| 10.0) [16.0] | 0/5 (max\|z\| 6.6) [10.8] |
| swiss_coauthor | 5/5 · 1375.5 [3.0] | 0/5 (max\|z\| 42.5) [24.8] | 0/5 (max\|z\| 39.1) [22.8] | 2/5 · 1464.3 [9.8] | 2/5 · 1486.7 [16.2] | 0/5 (max\|z\| 20.0) [16.4] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 8 | 8 / 0 / 0 | 4.85 | 22.79 | 0.008 | 0.039 |
| hill-climb from null | 8 | 7 / 0 / 1 | 4.85 | 19.69 | 0.016 | 0.039 |
| random local search | 8 | 7 / 0 / 1 | 4.85 | 14.74 | 0.016 | 0.039 |
| random | 8 | 8 / 0 / 0 | 4.85 | 16.31 | 0.008 | 0.039 |
| TPE | 8 | 8 / 0 / 0 | 4.85 | 14.62 | 0.008 | 0.039 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega | 0/5 (max\|z\| 10.3) [7.8] | 0/5 (max\|z\| 34.5) [26.0] | 0/5 (max\|z\| 12.1) [15.4] | 0/5 (max\|z\| 20.4) [16.8] | 0/5 (max\|z\| 12.0) [14.0] | 0/5 (max\|z\| 11.0) [13.0] |
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [11.2] | 0/5 (max\|z\| 8642.8) [8.8] | 0/5 (max\|z\| 8642.8) [10.3] | 0/5 (max\|z\| 13158.0) [17.0] | 0/5 (max\|z\| 7067.4) [19.2] | 0/5 (none eligible) [26.5] |
| enron_emails | 0/5 (max\|z\| 221.2) [14.4] | 0/5 (max\|z\| 1446.4) [16.2] | 0/5 (max\|z\| 1060.9) [13.9] | 0/5 (max\|z\| 221.2) [10.2] | 0/5 (max\|z\| 217.3) [17.7] | 0/5 (max\|z\| 1155.7) [20.6] |
| faux_dixon | 0/5 (max\|z\| 57.0) [18.8] | 0/5 (max\|z\| 52.9) [8.2] | 0/5 (max\|z\| 37.1) [10.5] | 0/5 (max\|z\| 47.3) [10.8] | 0/5 (none eligible) [25.0] | 0/5 (max\|z\| 97.6) [19.7] |
| faux_magnolia | 0/5 (max\|z\| 11.7) [11.4] | 0/5 (max\|z\| 13.9) [11.9] | 0/5 (max\|z\| 18.7) [13.2] | 0/5 (max\|z\| 164.4) [19.0] | 0/5 (max\|z\| 15.9) [14.7] | 0/5 (max\|z\| 165.4) [22.8] |
| uk_faculty | 0/5 (max\|z\| 32.0) [19.6] | 0/5 (max\|z\| 51.7) [18.4] | 0/5 (max\|z\| 51.7) [14.4] | 0/5 (max\|z\| 44.7) [13.0] | 0/5 (max\|z\| 48.7) [16.2] | 0/5 (max\|z\| 41.7) [11.4] |
| addhealth_c3 | 0/5 (max\|z\| 21.8) [16.0] | 0/5 (max\|z\| 17.5) [12.0] | 0/5 (max\|z\| 17.9) [13.4] | 0/5 (max\|z\| 18.8) [13.8] | 0/5 (max\|z\| 21.0) [14.8] | 0/5 (max\|z\| 22.1) [23.0] |
| french_blogs | 0/5 (max\|z\| 87.0) [15.0] | 0/5 (max\|z\| 87.0) [14.6] | 0/5 (max\|z\| 76.0) [12.8] | 0/5 (max\|z\| 82.9) [16.5] | 0/5 (max\|z\| 75.7) [11.8] | 0/5 (max\|z\| 329.1) [22.3] |
| mcfarland_c508 | 0/5 (max\|z\| 5.2) [6.0] | 0/5 (max\|z\| 6.9) [24.5] | 0/5 (max\|z\| 6.5) [19.4] | 0/5 (max\|z\| 6.3) [18.1] | 0/5 (max\|z\| 6.0) [14.6] | 0/5 (max\|z\| 6.2) [10.4] |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — both batches (17 test networks) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.1 [3.0] | 2/5 · 535.3 [21.3] | 2/5 · 531.5 [18.5] | 4/5 · 536.6 [14.9] | 3/5 · 555.1 [17.7] | 3/5 · 524.8 [17.6] |
| lazega | 0/5 (max\|z\| 11.0) [9.8] | 0/5 (max\|z\| 23.8) [26.6] | 0/5 (max\|z\| 11.5) [14.2] | 0/5 (max\|z\| 10.4) [16.4] | 0/5 (max\|z\| 12.0) [14.6] | 1/5 · 4148.3 [11.4] |
| noordin_top | 5/5 · 1152.0 [3.4] | 0/5 (max\|z\| 10.5) [25.2] | 0/5 (max\|z\| 6.3) [21.6] | 4/5 · 1176.1 [9.6] | 2/5 · 1209.4 [14.6] | 1/5 (max\|z\| 4.8) [18.6] |
| faux_mesa | 5/5 · 1767.3 [3.0] | 3/5 · 1994.1 [18.8] | 1/5 · 1785.7 [21.4] | 2/5 · 1797.2 [21.8] | 3/5 · 1815.4 [16.0] | 5/5 · 1817.2 [12.0] |
| faux_magnolia | 1/5 · 12025.0 [21.0] | 0/5 (max\|z\| 13.9) [17.6] | 0/5 (max\|z\| 18.7) [12.1] | 0/5 (max\|z\| 20.6) [14.6] | 0/5 (max\|z\| 15.9) [12.4] | 0/5 (max\|z\| 20.0) [15.3] |
| faux_desert | 4/5 · 2632.2 [4.6] | 0/5 (max\|z\| 6.7) [24.0] | 0/5 (max\|z\| 9.0) [21.6] | 2/5 · 2889.9 [13.8] | 2/5 · 3056.9 [18.6] | 4/5 · 2916.0 [10.4] |
| karate | 5/5 · 361.8 [10.2] | 0/5 (max\|z\| 4.1) [28.0] | 5/5 · 361.1 [8.9] | 5/5 · 361.3 [11.5] | 5/5 · 362.3 [16.4] | 5/5 · 365.9 [18.0] |
| vdbunt_students | 5/5 · 331.2 [3.0] | 0/5 (max\|z\| 5.0) [26.2] | 2/5 · 416.6 [20.8] | 3/5 · 355.1 [16.3] | 4/5 · 361.9 [14.9] | 5/5 · 363.1 [11.8] |
| chemnet | 1/5 · 798.9 [3.6] | 0/5 (max\|z\| 24.1) [25.4] | 0/5 (max\|z\| 15.7) [21.6] | 0/5 (max\|z\| 11.7) [15.6] | 0/5 (max\|z\| 8.6) [15.8] | 0/5 (max\|z\| 6.6) [11.0] |
| swiss_coauthor | 5/5 · 1354.0 [3.0] | 0/5 (max\|z\| 40.8) [26.6] | 0/5 (max\|z\| 30.6) [21.4] | 2/5 · 1435.8 [10.0] | 2/5 · 1486.7 [13.4] | 0/5 (max\|z\| 20.0) [18.6] |
| addhealth_c3 | 0/5 (max\|z\| 10.9) [14.5] | 0/5 (max\|z\| 17.5) [17.2] | 0/5 (max\|z\| 18.5) [20.9] | 0/5 (max\|z\| 16.5) [15.8] | 0/5 (max\|z\| 6.9) [5.8] | 1/5 · 689.7 [18.8] |
| mcfarland_c508 | 4/5 · 529.1 [3.2] | 0/5 (max\|z\| 7.0) [25.6] | 0/5 (max\|z\| 6.5) [17.9] | 0/5 (max\|z\| 6.7) [17.5] | 0/5 (max\|z\| 6.0) [17.8] | 1/5 (max\|z\| 5.4) [11.0] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 12 | 11 / 0 / 1 | 6.86 | 23.54 | 0.001 | 0.007 |
| hill-climb from null | 12 | 10 / 0 / 2 | 6.86 | 18.41 | 0.005 | 0.010 |
| random local search | 12 | 11 / 0 / 1 | 6.86 | 14.82 | 0.003 | 0.010 |
| random | 12 | 10 / 0 / 2 | 6.86 | 14.83 | 0.009 | 0.010 |
| TPE | 12 | 11 / 0 / 1 | 6.86 | 14.54 | 0.002 | 0.010 |

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| manufacturing_emails | 0/5 (max\|z\| 13158.0) [13.4] | 0/5 (max\|z\| 388.0) [6.8] | 0/5 (max\|z\| 8510.0) [10.8] | 0/5 (max\|z\| 8642.8) [14.4] | 0/5 (max\|z\| 7067.4) [21.1] | 0/5 (none eligible) [26.5] |
| enron_emails | 0/5 (max\|z\| 221.2) [12.0] | 0/5 (max\|z\| 992.2) [22.5] | 0/5 (max\|z\| 221.2) [18.8] | 0/5 (max\|z\| 221.2) [13.0] | 0/5 (max\|z\| 217.3) [11.2] | 0/5 (max\|z\| 217.3) [15.5] |
| faux_dixon | 0/5 (max\|z\| 45.1) [20.1] | 0/5 (max\|z\| 52.9) [12.1] | 0/5 (max\|z\| 28.8) [10.4] | 0/5 (max\|z\| 28.6) [10.7] | 0/5 (max\|z\| 95.2) [25.6] | 0/5 (max\|z\| 44.2) [14.1] |
| uk_faculty | 0/5 (none eligible) [27.5] | 0/5 (max\|z\| 51.7) [17.9] | 0/5 (max\|z\| 39.9) [9.7] | 0/5 (max\|z\| 44.7) [11.1] | 0/5 (max\|z\| 44.7) [13.1] | 0/5 (max\|z\| 34.8) [13.7] |
| french_blogs | 0/5 (max\|z\| 81.6) [16.3] | 0/5 (max\|z\| 76.0) [16.5] | 0/5 (max\|z\| 40.3) [13.0] | 0/5 (max\|z\| 76.0) [13.5] | 0/5 (max\|z\| 75.7) [14.5] | 0/5 (max\|z\| 83.5) [19.2] |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 704/904.

### Appendix: median best-q (PROTOCOL 8 as written) under the original S_eval

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — both batches (17 test networks) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.14 | 41.51 | 8.07 | 2.14 | 2.16 | 2.04 | T W T T T |
| lazega | 10.26 | 45.08 | 12.10 | 20.44 | 11.99 | 10.96 | W T W T T |
| noordin_top | 2.92 | 10.54 | 15.32 | 3.48 | 4.09 | 28.97 | W W T T W |
| manufacturing_emails | 13158.00 | 8642.80 | 8642.80 | 13158.00 | none eligible | none eligible | L L T W W |
| enron_emails | 221.24 | 1900.63 | 1900.63 | 221.24 | none eligible | none eligible | T T T W W |
| faux_mesa | 3.21 | 5.19 | 30.78 | 33.59 | 36.29 | 2.39 | W W W W T |
| faux_dixon | none eligible | 52.90 | 47.29 | 47.29 | none eligible | 104.58 | L L L T L |
| faux_magnolia | 12.02 | 13.90 | 18.73 | 164.70 | 18.61 | 172.59 | T W W W W |
| faux_desert | 3.80 | 39.41 | 32.57 | 8.97 | 25.35 | 5.18 | W W W W T |
| uk_faculty | none eligible | 51.72 | 51.72 | 44.70 | 48.70 | 41.73 | L L L L L |
| karate | 3.23 | 2.66 | 2.43 | 2.33 | 2.58 | 2.19 | T L T T L |
| vdbunt_students | 1.89 | 6.21 | 4.57 | 3.10 | 1.91 | 1.79 | W W W T T |
| chemnet | 5.32 | 27.77 | 22.84 | 11.74 | 10.81 | 6.63 | W W W W W |
| swiss_coauthor | 1.79 | 42.52 | 39.10 | 12.91 | 21.41 | 19.98 | W W W W W |
| addhealth_c3 | 21.78 | 17.50 | 17.93 | 18.75 | 21.04 | 26.63 | T T T T T |
| french_blogs | 87.04 | 87.04 | 76.03 | 82.93 | 79.04 | none eligible | T T T T W |
| mcfarland_c508 | 5.17 | 6.86 | 6.45 | 6.35 | 5.97 | 6.15 | W W W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 17 | 8 / 6 / 3 | 0.175 | 0.701 |
| hill-climb from null | 17 | 9 / 4 / 4 | 0.190 | 0.701 |
| random local search | 17 | 8 / 7 / 2 | 0.277 | 0.701 |
| random | 17 | 8 / 8 / 1 | 0.051 | 0.253 |
| TPE | 17 | 8 / 6 / 3 | 0.243 | 0.701 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — both batches (17 test networks) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.14 | none eligible | 6.86 | 2.14 | 2.16 | 1.86 | W W T T T |
| lazega | 10.99 | 23.87 | 11.52 | 10.42 | 11.97 | 9.20 | W T T T T |
| noordin_top | 2.81 | 10.54 | 6.34 | 3.60 | 4.09 | 5.05 | W W T T W |
| manufacturing_emails | 13158.00 | 388.00 | 8510.00 | 8642.80 | none eligible | none eligible | L L L W W |
| enron_emails | 221.24 | 992.19 | 992.19 | 221.24 | 217.32 | 218.96 | T T T T T |
| faux_mesa | 2.01 | 2.79 | 30.78 | 16.64 | 5.07 | 2.37 | W W W W T |
| faux_dixon | none eligible | 52.90 | 28.80 | 28.60 | none eligible | 47.29 | L L L T L |
| faux_magnolia | none eligible | 28.45 | 18.73 | 27.78 | 18.61 | 24.97 | L L L L L |
| faux_desert | 3.30 | 6.66 | 9.02 | 5.89 | 6.52 | 3.45 | W W W W T |
| uk_faculty | none eligible | 51.72 | 39.91 | 44.70 | 44.70 | 41.73 | L L L L L |
| karate | 2.55 | 2.66 | 2.43 | 2.28 | 2.33 | 2.19 | T T T T T |
| vdbunt_students | 1.64 | 5.03 | 4.09 | 3.29 | 1.91 | 1.79 | W W W W T |
| chemnet | 5.32 | 24.10 | 15.73 | 11.74 | 9.27 | 6.63 | W T W W W |
| swiss_coauthor | 1.80 | 40.77 | 30.63 | 14.93 | 12.67 | 19.98 | W W W W W |
| addhealth_c3 | 15.87 | 17.50 | 19.52 | 16.48 | 6.93 | 23.36 | T T T T T |
| french_blogs | 81.56 | 76.03 | 40.32 | 76.03 | 79.04 | 85.45 | T L T T T |
| mcfarland_c508 | 4.04 | 7.17 | 6.45 | 6.70 | 5.97 | 5.35 | W W W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 17 | 9 / 4 / 4 | 0.459 | 1.000 |
| hill-climb from null | 17 | 7 / 5 / 5 | 0.459 | 1.000 |
| random local search | 17 | 6 / 7 / 4 | 0.860 | 1.000 |
| random | 17 | 7 / 8 / 2 | 0.433 | 1.000 |
| TPE | 17 | 5 / 9 / 3 | 0.712 | 1.000 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 704/904.

### Appendix: median best-q under S_eval-L

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — both batches (17 test networks) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.05 | 4.86 | 6.81 | 1.68 | 1.88 | 2.00 | W W T T T |
| lazega | 9.45 | 49.28 | 11.44 | 20.31 | 12.93 | 10.43 | W W W W T |
| noordin_top | 2.75 | 12.91 | 13.26 | 3.41 | 4.36 | 5.10 | W W T T W |
| manufacturing_emails | 13158.00 | 8709.20 | 8709.20 | 13158.00 | none eligible | none eligible | L L T W W |
| enron_emails | 219.33 | 350.18 | 273.78 | 219.33 | none eligible | 2858.63 | W W T W W |
| faux_mesa | 3.25 | 5.55 | 31.64 | 9.15 | 36.67 | 2.76 | W W W W T |
| faux_dixon | 9.27 | 52.28 | 43.08 | 43.08 | 21.28 | 107.02 | W W W W W |
| faux_magnolia | 28.76 | 14.03 | 15.88 | 166.00 | 166.00 | 165.46 | T T W W W |
| faux_desert | 2.94 | 41.11 | 32.75 | 7.79 | 3.98 | none eligible | W W W W W |
| uk_faculty | 28.45 | 44.37 | 42.36 | 43.07 | 45.24 | 63.46 | W T W W W |
| karate | 3.57 | 2.73 | 2.27 | 2.40 | 2.60 | 2.16 | L L L L L |
| vdbunt_students | none eligible | 5.73 | 4.97 | 3.17 | 2.01 | 1.87 | L L L L L |
| chemnet | 4.96 | 24.97 | 23.50 | 12.70 | 9.89 | 6.56 | W W W W W |
| swiss_coauthor | 1.70 | 40.78 | 41.00 | 12.79 | 11.81 | 22.27 | W W W W W |
| addhealth_c3 | 22.11 | 17.58 | 20.42 | 17.50 | 21.48 | 27.44 | T T T T T |
| french_blogs | none eligible | none eligible | 75.50 | 81.79 | 80.56 | 613.57 | T L L L L |
| mcfarland_c508 | 5.43 | 7.23 | 6.95 | 7.21 | 6.14 | 6.23 | T T W T T |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 17 | 10 / 4 / 3 | 0.058 | 0.288 |
| hill-climb from null | 17 | 9 / 4 / 4 | 0.329 | 0.459 |
| random local search | 17 | 9 / 5 / 3 | 0.229 | 0.459 |
| random | 17 | 10 / 4 / 3 | 0.109 | 0.436 |
| TPE | 17 | 9 / 5 / 3 | 0.132 | 0.436 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — both batches (17 test networks) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| lazega_partners | 2.05 | 1.50 | 4.86 | 1.83 | 1.91 | 1.72 | L W T T T |
| lazega | 11.31 | 27.12 | 11.61 | 9.84 | 23.23 | 8.56 | W T T W L |
| noordin_top | 2.55 | 12.91 | 6.70 | 3.53 | 4.36 | 4.51 | W W W W W |
| manufacturing_emails | 13158.00 | 388.00 | 8709.20 | 8709.20 | none eligible | none eligible | L L L W W |
| enron_emails | 219.33 | 350.18 | 276.35 | 219.33 | 219.33 | 214.94 | W W T T T |
| faux_mesa | 2.14 | 2.96 | 31.64 | 9.15 | 4.85 | none eligible | T W W W W |
| faux_dixon | 6.78 | 52.28 | 29.53 | 25.98 | 21.28 | 43.08 | W W W W W |
| faux_magnolia | none eligible | 28.46 | 15.88 | none eligible | 20.79 | 14.07 | L L T L L |
| faux_desert | 2.63 | 6.86 | 6.61 | 5.02 | 3.98 | 3.62 | W W W W W |
| uk_faculty | 28.45 | 42.36 | 42.36 | 44.37 | 43.79 | 63.46 | T T W W W |
| karate | 2.23 | 2.56 | 2.23 | 2.30 | 2.22 | 2.16 | T T T T T |
| vdbunt_students | none eligible | 4.90 | 4.16 | 4.18 | 2.01 | 1.87 | L L L L L |
| chemnet | 4.96 | 22.80 | 15.04 | 11.85 | 5.83 | 6.56 | W W W T W |
| swiss_coauthor | 1.70 | 40.48 | 29.91 | 12.79 | 12.88 | 22.27 | W W W W W |
| addhealth_c3 | 5.85 | 17.58 | 17.38 | 16.76 | 6.21 | 22.23 | W W W T W |
| french_blogs | 80.79 | 75.50 | 39.84 | 75.50 | 80.56 | 82.11 | T L T T T |
| mcfarland_c508 | 4.06 | 7.23 | 6.95 | 6.63 | 6.14 | 6.54 | W W W W W |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 17 | 9 / 4 / 4 | 0.263 | 0.519 |
| hill-climb from null | 17 | 10 / 3 / 4 | 0.175 | 0.519 |
| random local search | 17 | 9 / 6 / 2 | 0.095 | 0.473 |
| random | 17 | 9 / 6 / 2 | 0.130 | 0.519 |
| TPE | 17 | 10 / 4 / 3 | 0.159 | 0.519 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 896/918.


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


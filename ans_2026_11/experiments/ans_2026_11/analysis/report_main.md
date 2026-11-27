# Main comparison (protocol ans-p5)

Only analysis (A) under S_eval was fixed before any test result was seen (PROTOCOL 8). The adequacy-then-BIC mean rank (B) was added on 2026-11-12 and the evaluation version S_eval-L on 2026-11-13, both after test-network results had been seen (PROTOCOL 8a, 2b). Both evaluation versions are reported in full below.

## 1. Main table: adequacy-then-BIC mean rank under S_eval-L

Values: S_eval-L (longer MCMC, two seed blocks; main evaluation since 2026-11-13, post hoc).

### (B) Adequacy-then-BIC order, mean rank, 7 fits — test networks — S_eval-L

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

### (B) Adequacy-then-BIC order, mean rank, 12 fits — test networks — S_eval-L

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

### (B) Adequacy-then-BIC order, mean rank, 7 fits — development networks (listed separately, never pooled with the test networks) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| glasgow_s50 | 3/5 · 654.8 [12.2] | 0/5 (max\|z\| 13.4) [18.2] | 0/5 (max\|z\| 13.0) [17.0] | 1/5 (max\|z\| 6.5) [13.2] | 4/5 · 787.4 [9.4] | 1/5 · 745.3 [23.0] |
| krackhardt | 2/5 · 536.2 [15.0] | 0/5 (max\|z\| 4.9) [20.9] | 1/5 · 546.7 [19.7] | 3/5 · 524.2 [11.6] | 3/5 · 535.3 [10.4] | 3/5 · 549.9 [15.4] |
| florentine | 5/5 · 101.3 [5.3] | 5/5 · 109.3 [14.7] | 5/5 · 109.3 [15.2] | 5/5 · 112.3 [20.3] | 5/5 · 112.7 [22.6] | 5/5 · 106.1 [14.9] |
| kapferer | 5/5 · 729.7 [14.2] | 2/5 · 707.4 [15.1] | 3/5 · 723.7 [15.6] | 3/5 · 718.0 [16.9] | 3/5 · 717.2 [16.3] | 3/5 · 715.6 [14.9] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 4 / 0 / 0 | 11.67 | 17.22 | 0.125 | 0.625 |
| hill-climb from null | 4 | 4 / 0 / 0 | 11.67 | 16.88 | 0.125 | 0.625 |
| random local search | 4 | 3 / 0 / 1 | 11.67 | 15.50 | 0.625 | 1.000 |
| random | 4 | 2 / 0 / 2 | 11.67 | 14.68 | 1.000 | 1.000 |
| TPE | 4 | 4 / 0 / 0 | 11.67 | 17.05 | 0.125 | 0.625 |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — development networks (listed separately, never pooled with the test networks) — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| glasgow_s50 | 2/5 · 653.6 [17.6] | 0/5 (max\|z\| 12.5) [19.4] | 0/5 (max\|z\| 12.1) [19.0] | 1/5 (max\|z\| 8.3) [15.4] | 5/5 · 756.8 [7.2] | 3/5 · 745.3 [14.4] |
| krackhardt | 2/5 · 534.3 [16.0] | 0/5 (max\|z\| 4.8) [21.2] | 2/5 · 539.9 [16.8] | 5/5 · 523.2 [7.4] | 4/5 · 543.5 [9.6] | 2/5 · 542.0 [22.0] |
| florentine | 5/5 · 99.4 [4.3] | 5/5 · 104.9 [14.4] | 5/5 · 101.3 [11.7] | 5/5 · 112.3 [20.3] | 5/5 · 112.5 [24.1] | 5/5 · 106.1 [18.2] |
| kapferer | 5/5 · 721.3 [20.8] | 5/5 · 707.4 [6.5] | 4/5 · 707.4 [13.9] | 5/5 · 721.3 [18.8] | 3/5 · 707.4 [17.1] | 4/5 · 715.6 [15.9] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 3 / 0 / 1 | 14.68 | 15.38 | 0.875 | 1.000 |
| hill-climb from null | 4 | 3 / 0 / 1 | 14.68 | 15.35 | 0.625 | 1.000 |
| random local search | 4 | 1 / 0 / 3 | 14.68 | 15.48 | 0.875 | 1.000 |
| random | 4 | 1 / 0 / 3 | 14.68 | 14.50 | 0.875 | 1.000 |
| TPE | 4 | 2 / 0 / 2 | 14.68 | 17.62 | 0.625 | 1.000 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 220/220.

### Large networks, 7 fits (baselines: random and TPE only; description, not pooled with the small networks)

### (B) Adequacy-then-BIC order, mean rank, 7 fits — large networks — S_eval-L

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where no method reaches an adequate model (description only, not scored)**

| network | Forge | random | TPE |
|---|---|---|---|
| caltech_36 | 0/3 (max\|z\| 21354.0) [5.5] | 0/3 (max\|z\| 21354.0) [6.7] | 0/3 (max\|z\| 1009.7) [2.8] |
| email_eu_core | 0/3 (max\|z\| 433182.0) [4.2] | 0/3 (max\|z\| 392615.6) [5.2] | 0/3 (max\|z\| 63710.0) [5.7] |
| college_msg | 0/3 (max\|z\| 2433.7) [4.0] | 0/3 (max\|z\| 2490.2) [4.0] | 0/3 (none eligible) [7.0] |
| bitcoin_alpha | 0/3 (max\|z\| 3396.8) [4.0] | 0/3 (max\|z\| 3370.8) [3.5] | 0/3 (none eligible) [7.5] |
| twitch_ru | 0/3 (max\|z\| 28362.0) [5.5] | 0/3 (max\|z\| 21679.3) [5.0] | 0/3 (max\|z\| 23833.5) [4.5] |

## Appendix 1. The same table under the original S_eval

Values: S_eval (original: independent refit, 5 × 100 fresh simulations, search-length MCMC).

### (B) Adequacy-then-BIC order, mean rank, 7 fits — test networks — S_eval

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

### (B) Adequacy-then-BIC order, mean rank, 12 fits — test networks — S_eval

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

### (B) Adequacy-then-BIC order, mean rank, 7 fits — development networks (listed separately, never pooled with the test networks) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| glasgow_s50 | 5/5 · 652.1 [3.0] | 0/5 (max\|z\| 13.0) [21.6] | 0/5 (max\|z\| 12.3) [20.6] | 2/5 · 745.0 [15.8] | 3/5 · 786.6 [15.9] | 3/5 · 746.0 [16.1] |
| krackhardt | 0/5 (max\|z\| 5.1) [21.8] | 2/5 · 552.1 [16.1] | 3/5 · 552.1 [14.3] | 2/5 · 523.6 [17.6] | 3/5 · 535.7 [10.0] | 2/5 · 549.4 [13.2] |
| florentine | 5/5 · 101.3 [5.3] | 5/5 · 109.3 [14.7] | 5/5 · 109.3 [15.2] | 5/5 · 112.3 [20.3] | 5/5 · 112.7 [22.6] | 5/5 · 106.1 [14.9] |
| kapferer | 5/5 · 729.1 [14.2] | 2/5 · 710.2 [15.3] | 3/5 · 723.5 [14.7] | 3/5 · 719.0 [17.2] | 4/5 · 721.9 [14.3] | 3/5 · 715.8 [17.3] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 3 / 0 / 1 | 11.07 | 16.93 | 0.375 | 1.000 |
| hill-climb from null | 4 | 3 / 0 / 1 | 11.07 | 16.20 | 0.375 | 1.000 |
| random local search | 4 | 3 / 0 / 1 | 11.07 | 17.73 | 0.375 | 1.000 |
| random | 4 | 3 / 0 / 1 | 11.07 | 15.70 | 0.375 | 1.000 |
| TPE | 4 | 3 / 0 / 1 | 11.07 | 15.38 | 0.375 | 1.000 |

### (B) Adequacy-then-BIC order, mean rank, 12 fits — development networks (listed separately, never pooled with the test networks) — S_eval

Cell: repetitions whose reported model is adequate / repetitions · median BIC of those; mean rank in brackets (1 = best).

**Networks where at least one method reaches an adequate model**

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| glasgow_s50 | 5/5 · 655.8 [3.2] | 0/5 (max\|z\| 11.7) [22.8] | 0/5 (max\|z\| 11.4) [21.4] | 2/5 · 745.0 [17.8] | 4/5 · 757.1 [14.7] | 4/5 · 718.8 [13.1] |
| krackhardt | 1/5 · 528.5 [20.6] | 2/5 · 552.1 [17.2] | 4/5 · 547.6 [13.8] | 5/5 · 523.6 [8.8] | 3/5 · 535.7 [14.4] | 2/5 · 538.8 [18.2] |
| florentine | 5/5 · 99.4 [4.3] | 5/5 · 104.9 [14.4] | 5/5 · 101.3 [11.7] | 5/5 · 112.3 [20.3] | 5/5 · 112.5 [24.1] | 5/5 · 106.1 [18.2] |
| kapferer | 5/5 · 720.4 [20.8] | 5/5 · 710.2 [6.5] | 4/5 · 710.2 [13.9] | 4/5 · 718.6 [18.8] | 3/5 · 710.2 [17.1] | 4/5 · 715.8 [15.9] |

| Forge vs | networks | Forge better / equal / worse (mean rank) | mean rank Forge | mean rank baseline | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|---|---|
| stepwise | 4 | 2 / 0 / 2 | 12.23 | 15.22 | 0.875 | 1.000 |
| hill-climb from null | 4 | 2 / 0 / 2 | 12.23 | 15.20 | 0.625 | 1.000 |
| random local search | 4 | 2 / 0 / 2 | 12.23 | 16.43 | 0.625 | 1.000 |
| random | 4 | 2 / 0 / 2 | 12.23 | 17.57 | 0.625 | 1.000 |
| TPE | 4 | 2 / 0 / 2 | 12.23 | 16.35 | 0.625 | 1.000 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 215/227.

## Appendix 2a. Pre-specified analysis (median best-q) under the original S_eval

Values: S_eval (original: independent refit, 5 × 100 fresh simulations, search-length MCMC).

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — test networks — S_eval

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

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — test networks — S_eval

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

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — development networks (listed separately, never pooled with the test networks) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| glasgow_s50 | 1.63 | 13.02 | 12.30 | 10.93 | 3.95 | 2.27 | W W W W W |
| krackhardt | 5.07 | 4.62 | 4.62 | 3.38 | 3.14 | 4.21 | T T L L T |
| florentine | 1.35 | 1.39 | 1.40 | 1.44 | 1.27 | 1.19 | T T T T L |
| kapferer | 4.15 | 4.95 | 3.79 | 3.92 | 3.73 | 9.73 | T T T T T |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 4 | 1 / 3 / 0 | 0.375 | 1.000 |
| hill-climb from null | 4 | 1 / 3 / 0 | 1.000 | 1.000 |
| random local search | 4 | 1 / 2 / 1 | 0.875 | 1.000 |
| random | 4 | 1 / 2 / 1 | 0.875 | 1.000 |
| TPE | 4 | 1 / 2 / 1 | 0.625 | 1.000 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — development networks (listed separately, never pooled with the test networks) — S_eval

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| glasgow_s50 | 1.63 | 11.70 | 11.38 | 11.48 | 2.25 | 2.16 | W W W W T |
| krackhardt | 4.20 | 4.49 | 3.95 | 3.38 | 3.14 | 4.21 | T T T T T |
| florentine | 1.35 | 1.39 | 1.40 | 1.51 | 1.25 | 1.19 | T T T T L |
| kapferer | 3.73 | 2.30 | 2.30 | 3.92 | 2.96 | 9.73 | L L W L T |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 4 | 1 / 2 / 1 | 0.625 | 1.000 |
| hill-climb from null | 4 | 1 / 2 / 1 | 1.000 | 1.000 |
| random local search | 4 | 2 / 2 / 0 | 0.625 | 1.000 |
| random | 4 | 1 / 2 / 1 | 0.875 | 1.000 |
| TPE | 4 | 0 / 3 / 1 | 0.375 | 1.000 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval: 215/227.

## Appendix 2b. Median best-q under S_eval-L

Values: S_eval-L (longer MCMC, two seed blocks; main evaluation since 2026-11-13, post hoc).

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — test networks — S_eval-L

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

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — test networks — S_eval-L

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

### (A) Median best-q (PROTOCOL 8 as written), 7 fits — development networks (listed separately, never pooled with the test networks) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| glasgow_s50 | none eligible | 13.43 | 12.95 | 6.48 | 3.77 | none eligible | L L L L T |
| krackhardt | 5.03 | 4.86 | 4.86 | 3.01 | 3.28 | 4.16 | T T L L L |
| florentine | 1.42 | 1.34 | 1.34 | 1.45 | 1.43 | 1.21 | T T T T T |
| kapferer | 3.90 | 4.99 | 3.94 | 3.88 | 3.90 | 3.83 | W T T T T |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 4 | 1 / 2 / 1 | 0.625 | 1.000 |
| hill-climb from null | 4 | 0 / 3 / 1 | 0.250 | 1.000 |
| random local search | 4 | 0 / 2 / 2 | 0.375 | 1.000 |
| random | 4 | 0 / 2 / 2 | 0.500 | 1.000 |
| TPE | 4 | 0 / 3 / 1 | 0.250 | 1.000 |

### (A) Median best-q (PROTOCOL 8 as written), 12 fits — development networks (listed separately, never pooled with the test networks) — S_eval-L

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge vs each baseline (win/tie/loss) |
|---|---|---|---|---|---|---|---|
| glasgow_s50 | none eligible | 12.47 | 12.06 | 8.28 | 2.21 | 3.78 | L L L L L |
| krackhardt | 4.72 | 4.82 | 4.51 | 3.10 | 3.28 | 4.27 | T T L L T |
| florentine | 1.42 | 1.34 | 1.46 | 1.45 | 1.43 | 1.21 | T T T T T |
| kapferer | 2.64 | 2.61 | 2.61 | 3.88 | 2.72 | 2.35 | T T W T T |

| Forge vs | networks | win / tie / loss (tie = intervals of the five simulation sets overlap) | Wilcoxon p | Holm-adjusted p |
|---|---|---|---|---|
| stepwise | 4 | 0 / 3 / 1 | 0.375 | 1.000 |
| hill-climb from null | 4 | 0 / 3 / 1 | 0.375 | 1.000 |
| random local search | 4 | 1 / 1 / 2 | 0.625 | 1.000 |
| random | 4 | 0 / 2 / 2 | 0.625 | 1.000 |
| TPE | 4 | 0 / 3 / 1 | 0.125 | 0.625 |

Reported models (usable ones) that also meet the strict convergence criterion (|t| ≤ 0.1) under S_eval-L: 220/220.


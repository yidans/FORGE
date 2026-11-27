# Summaries over the 17 test networks (S_eval-L records; existing runs only)

Script: `code/paper_summaries_test17.py` (2026-11-18). The 17 networks are the ten test networks of `report_main.md` and the seven added on 2026-11-17 (PROTOCOL change log; `report_batch2.md` reports the two sets separately and together). Written after `report_batch2.md` had been read. Each section applies an existing computation to the list of 17 networks; the main setting is asserted to reproduce `report_batch2.md`. Wilcoxon p-values: exact null distribution without a tie correction, as in the existing reports.

## 1. Reported models that are adequate (and usable), by method

### 7 fits

Cell: adequate / usable / runs.

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | some method adequate |
|---|---|---|---|---|---|---|---|
| lazega_partners | 5/5/5 | 2/5/5 | 2/4/5 | 5/5/5 | 4/5/5 | 5/5/5 | yes |
| lazega | 0/5/5 | 0/4/5 | 0/4/5 | 0/5/5 | 0/4/5 | 0/5/5 | no |
| noordin_top | 5/5/5 | 0/5/5 | 0/5/5 | 3/5/5 | 2/5/5 | 1/5/5 | yes |
| manufacturing_emails | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/2/5 | 0/0/5 | no |
| enron_emails | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/2/5 | 0/3/5 | no |
| faux_mesa | 5/5/5 | 1/5/5 | 2/5/5 | 1/4/5 | 1/4/5 | 3/4/5 | yes |
| faux_dixon | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/4/5 | 0/3/5 | no |
| faux_magnolia | 0/3/5 | 0/5/5 | 0/5/5 | 0/3/5 | 0/3/5 | 0/4/5 | no |
| faux_desert | 4/4/5 | 0/5/5 | 0/5/5 | 2/4/5 | 2/4/5 | 1/2/5 | yes |
| uk_faculty | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/3/5 | no |
| karate | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | yes |
| vdbunt_students | 4/4/5 | 0/5/5 | 2/5/5 | 3/5/5 | 4/5/5 | 4/4/5 | yes |
| chemnet | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 1/5/5 | 0/5/5 | yes |
| swiss_coauthor | 5/5/5 | 0/5/5 | 0/5/5 | 2/5/5 | 2/5/5 | 0/5/5 | yes |
| addhealth_c3 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 1/5/5 | 0/3/5 | yes |
| french_blogs | 0/2/5 | 0/2/5 | 0/5/5 | 0/4/5 | 0/4/5 | 0/3/5 | no |
| mcfarland_c508 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/4/5 | no |
| **all 17** | **33/78/85** | **8/81/85** | **11/83/85** | **21/80/85** | **22/72/85** | **19/63/85** | |

Networks on which no method reports an adequate model after 7 fits (8): lazega, manufacturing_emails, enron_emails, faux_dixon, faux_magnolia, uk_faculty, french_blogs, mcfarland_c508.
Networks on which every Forge run is adequate (5): lazega_partners, noordin_top, faux_mesa, karate, swiss_coauthor.
Networks on which Forge reports an adequate model and no other method does (0): .
Networks on which another method reports an adequate model and Forge does not (2): chemnet, addhealth_c3.

### 12 fits

Cell: adequate / usable / runs.

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | some method adequate |
|---|---|---|---|---|---|---|---|
| lazega_partners | 5/5/5 | 5/5/5 | 2/4/5 | 5/5/5 | 4/5/5 | 4/4/5 | yes |
| lazega | 0/5/5 | 0/4/5 | 0/5/5 | 0/5/5 | 0/3/5 | 1/5/5 | yes |
| noordin_top | 5/5/5 | 0/5/5 | 0/5/5 | 4/5/5 | 2/5/5 | 2/5/5 | yes |
| manufacturing_emails | 0/5/5 | 0/5/5 | 0/4/5 | 0/5/5 | 0/2/5 | 0/0/5 | no |
| enron_emails | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/3/5 | no |
| faux_mesa | 5/5/5 | 3/5/5 | 1/5/5 | 2/5/5 | 3/4/5 | 5/5/5 | yes |
| faux_dixon | 1/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/4/5 | yes |
| faux_magnolia | 0/0/5 | 0/3/5 | 0/5/5 | 0/2/5 | 0/3/5 | 0/5/5 | no |
| faux_desert | 5/5/5 | 0/5/5 | 0/5/5 | 2/5/5 | 2/4/5 | 3/3/5 | yes |
| uk_faculty | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/3/5 | no |
| karate | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | 5/5/5 | yes |
| vdbunt_students | 5/5/5 | 0/5/5 | 2/5/5 | 3/5/5 | 4/5/5 | 4/4/5 | yes |
| chemnet | 1/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 1/5/5 | 0/5/5 | yes |
| swiss_coauthor | 5/5/5 | 0/5/5 | 0/5/5 | 0/3/5 | 2/5/5 | 0/5/5 | yes |
| addhealth_c3 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 1/5/5 | 1/3/5 | yes |
| french_blogs | 0/4/5 | 0/3/5 | 0/4/5 | 0/3/5 | 0/4/5 | 0/5/5 | no |
| mcfarland_c508 | 2/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/5/5 | 0/3/5 | yes |
| **all 17** | **39/79/85** | **13/80/85** | **10/82/85** | **21/78/85** | **24/75/85** | **25/67/85** | |

Networks on which no method reports an adequate model after 12 fits (5): manufacturing_emails, enron_emails, faux_magnolia, uk_faculty, french_blogs.
Networks on which every Forge run is adequate (7): lazega_partners, noordin_top, faux_mesa, faux_desert, karate, vdbunt_students, swiss_coauthor.
Networks on which Forge reports an adequate model and no other method does (2): faux_dixon, mcfarland_c508.
Networks on which another method reports an adequate model and Forge does not (2): lazega, addhealth_c3.

### Mean rank under the adequacy-then-BIC order (reproduces `report_batch2.md`, 17 networks)

Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank.

| b | networks | scored | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | some method adequate | 8 | 5.78 | 21.96 (8/8) | 19.73 (7/8) | 14.72 (7/8) | 14.55 (8/8) | 16.26 (8/8) | 0.008–0.016 | 0.039–0.039 |
| 7 | all 17 | 17 | 8.69 | 19.06 (13/17) | 16.56 (11/17) | 15.26 (13/17) | 15.36 (16/17) | 18.06 (16/17) | 0.000–0.011 | 0.000–0.011 |
| 12 | some method adequate | 12 | 5.53 | 22.70 (12/12) | 18.64 (11/12) | 15.45 (12/12) | 14.57 (11/12) | 16.10 (12/12) | 0.000–0.001 | 0.002–0.002 |
| 12 | all 17 | 17 | 7.95 | 20.72 (15/17) | 16.98 (14/17) | 15.37 (15/17) | 15.16 (14/17) | 16.82 (16/17) | 0.000–0.003 | 0.001–0.005 |

## 2. Median BIC of the adequate reported models, networks where every Forge run is adequate (12 fits)

Cell: median BIC of the method's adequate reported models with a BIC (number of such models); – when it has none.

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE | Forge lowest |
|---|---|---|---|---|---|---|---|
| lazega_partners | 502.0 (5) | 533.9 (5) | 531.7 (2) | 539.6 (5) | 555.8 (4) | 529.1 (4) | yes |
| noordin_top | 1153.4 (5) | – | – | 1175.6 (3) | 1210.0 (2) | – | yes |
| faux_mesa | 1764.7 (5) | 1993.0 (3) | 1785.2 (1) | 1799.5 (1) | 1817.1 (3) | 1814.0 (5) | yes |
| faux_desert | 2634.0 (5) | – | – | 2888.8 (2) | 2911.3 (2) | 2734.7 (1) | yes |
| karate | 361.9 (5) | 411.6 (5) | 361.4 (5) | 361.2 (5) | 361.5 (5) | 365.1 (5) | no |
| vdbunt_students | 331.4 (5) | – | 416.6 (2) | 355.7 (3) | 362.3 (4) | 363.4 (4) | yes |
| swiss_coauthor | 1354.6 (5) | – | – | – | 1488.1 (2) | – | yes |

Forge has the lowest median BIC on 6 of these 7 networks.

## 3. BIC penalty and GOF threshold (final scoring only; `sensitivity.py` applied to 17 networks)

The same reported models are re-ordered; no run reports a different model. With log(dyads) and α = 0.05 the ranks equal those of the main table on every network (asserted). Dyad counts of the seven added networks are n(n−1) or n(n−1)/2 and were checked against (BIC + 2 loglik) / k of the stored records.

### 3a. Networks where some method reaches an adequate model

| b | penalty | α | networks | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max | Forge best mean rank |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | log(dyads) [main] | 0.05 | 8 | 5.78 | 21.96 (8/8) | 19.73 (7/8) | 14.72 (7/8) | 14.55 (8/8) | 16.26 (8/8) | 0.008–0.016 | 0.039–0.039 | yes |
| 7 | log(dyads) [main] | 0.01 | 14 | 6.86 | 19.14 (13/14) | 17.59 (12/14) | 15.92 (12/14) | 15.96 (14/14) | 17.53 (14/14) | 0.000–0.001 | 0.001–0.001 | yes |
| 7 | log(dyads) [main] | 0.10 | 7 | 6.97 | 21.43 (7/7) | 19.16 (6/7) | 14.14 (6/7) | 15.31 (6/7) | 15.99 (6/7) | 0.016–0.156 | 0.078–0.156 | yes |
| 7 | log(nodes) | 0.05 | 8 | 5.88 | 22.04 (8/8) | 19.70 (7/8) | 14.72 (7/8) | 14.65 (8/8) | 16.01 (7/8) | 0.008–0.016 | 0.039–0.047 | yes |
| 7 | log(nodes) | 0.01 | 14 | 6.96 | 19.31 (13/14) | 17.54 (12/14) | 15.94 (12/14) | 15.92 (14/14) | 17.34 (13/14) | 0.000–0.001 | 0.001–0.001 | yes |
| 7 | log(nodes) | 0.10 | 7 | 7.09 | 21.49 (7/7) | 19.13 (6/7) | 14.11 (6/7) | 15.43 (6/7) | 15.76 (6/7) | 0.016–0.156 | 0.078–0.156 | yes |
| 7 | log(edges) | 0.05 | 8 | 5.80 | 22.04 (8/8) | 19.68 (7/8) | 14.68 (7/8) | 14.65 (8/8) | 16.16 (8/8) | 0.008–0.016 | 0.039–0.039 | yes |
| 7 | log(edges) | 0.01 | 14 | 6.91 | 19.21 (13/14) | 17.59 (12/14) | 15.91 (12/14) | 15.92 (14/14) | 17.46 (14/14) | 0.000–0.001 | 0.001–0.001 | yes |
| 7 | log(edges) | 0.10 | 7 | 7.00 | 21.49 (7/7) | 19.10 (6/7) | 14.06 (6/7) | 15.43 (6/7) | 15.93 (6/7) | 0.016–0.156 | 0.078–0.156 | yes |
| 7 | AIC | 0.05 | 8 | 6.22 | 22.04 (8/8) | 19.88 (7/8) | 14.70 (7/8) | 14.35 (8/8) | 15.81 (7/8) | 0.008–0.016 | 0.039–0.047 | yes |
| 7 | AIC | 0.01 | 14 | 7.19 | 19.45 (13/14) | 17.61 (12/14) | 15.84 (12/14) | 15.72 (14/14) | 17.20 (13/14) | 0.000–0.001 | 0.001–0.001 | yes |
| 7 | AIC | 0.10 | 7 | 7.49 | 21.49 (7/7) | 19.24 (6/7) | 14.09 (6/7) | 15.09 (6/7) | 15.61 (6/7) | 0.016–0.156 | 0.078–0.219 | yes |
| 12 | log(dyads) [main] | 0.05 | 12 | 5.53 | 22.70 (12/12) | 18.64 (11/12) | 15.45 (12/12) | 14.57 (11/12) | 16.10 (12/12) | 0.000–0.001 | 0.002–0.002 | yes |
| 12 | log(dyads) [main] | 0.01 | 14 | 6.78 | 20.64 (13/14) | 16.88 (12/14) | 16.43 (13/14) | 15.51 (12/14) | 16.76 (13/14) | 0.000–0.005 | 0.001–0.012 | yes |
| 12 | log(dyads) [main] | 0.10 | 9 | 5.87 | 23.10 (9/9) | 18.42 (8/9) | 14.93 (8/9) | 15.17 (8/9) | 15.51 (9/9) | 0.004–0.012 | 0.020–0.023 | yes |
| 12 | log(nodes) | 0.05 | 12 | 5.70 | 22.78 (12/12) | 18.77 (11/12) | 15.28 (11/12) | 14.51 (11/12) | 15.95 (12/12) | 0.000–0.001 | 0.002–0.003 | yes |
| 12 | log(nodes) | 0.01 | 14 | 6.94 | 20.84 (13/14) | 17.04 (12/14) | 16.24 (12/14) | 15.40 (12/14) | 16.55 (13/14) | 0.000–0.007 | 0.001–0.012 | yes |
| 12 | log(nodes) | 0.10 | 9 | 6.04 | 23.21 (9/9) | 18.60 (8/9) | 14.71 (8/9) | 15.12 (8/9) | 15.31 (9/9) | 0.004–0.012 | 0.020–0.023 | yes |
| 12 | log(edges) | 0.05 | 12 | 5.70 | 22.70 (12/12) | 18.64 (11/12) | 15.42 (11/12) | 14.46 (11/12) | 16.08 (12/12) | 0.000–0.001 | 0.002–0.003 | yes |
| 12 | log(edges) | 0.01 | 14 | 6.94 | 20.75 (13/14) | 16.89 (12/14) | 16.37 (12/14) | 15.36 (12/14) | 16.69 (13/14) | 0.000–0.007 | 0.001–0.016 | yes |
| 12 | log(edges) | 0.10 | 9 | 6.04 | 23.10 (9/9) | 18.42 (8/9) | 14.89 (8/9) | 15.06 (8/9) | 15.49 (9/9) | 0.004–0.012 | 0.020–0.023 | yes |
| 12 | AIC | 0.05 | 12 | 6.13 | 22.98 (12/12) | 18.84 (11/12) | 14.98 (11/12) | 14.16 (11/12) | 15.90 (11/12) | 0.000–0.001 | 0.002–0.004 | yes |
| 12 | AIC | 0.01 | 14 | 7.32 | 21.05 (13/14) | 17.14 (12/14) | 15.94 (12/14) | 15.10 (12/14) | 16.45 (12/14) | 0.000–0.010 | 0.001–0.017 | yes |
| 12 | AIC | 0.10 | 9 | 6.58 | 23.48 (9/9) | 18.69 (8/9) | 14.36 (8/9) | 14.66 (8/9) | 15.24 (8/9) | 0.004–0.012 | 0.020–0.031 | yes |

### 3b. All 17 networks

| b | penalty | α | networks | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max | Forge best mean rank |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | log(dyads) [main] | 0.05 | 17 | 8.69 | 19.06 (13/17) | 16.56 (11/17) | 15.26 (13/17) | 15.36 (16/17) | 18.06 (16/17) | 0.000–0.011 | 0.000–0.011 | yes |
| 7 | log(dyads) [main] | 0.01 | 17 | 8.26 | 18.34 (14/17) | 16.46 (12/17) | 15.61 (13/17) | 16.08 (16/17) | 18.24 (16/17) | 0.000–0.007 | 0.000–0.007 | yes |
| 7 | log(dyads) [main] | 0.10 | 17 | 9.12 | 18.92 (13/17) | 16.59 (11/17) | 15.08 (13/17) | 15.42 (15/17) | 17.86 (15/17) | 0.001–0.017 | 0.003–0.022 | yes |
| 7 | log(nodes) | 0.05 | 17 | 8.74 | 19.09 (13/17) | 16.55 (11/17) | 15.26 (13/17) | 15.41 (16/17) | 17.95 (15/17) | 0.000–0.011 | 0.001–0.011 | yes |
| 7 | log(nodes) | 0.01 | 17 | 8.34 | 18.48 (14/17) | 16.42 (12/17) | 15.62 (13/17) | 16.05 (16/17) | 18.09 (15/17) | 0.000–0.006 | 0.000–0.006 | yes |
| 7 | log(nodes) | 0.10 | 17 | 9.16 | 18.94 (13/17) | 16.58 (11/17) | 15.07 (13/17) | 15.47 (15/17) | 17.77 (15/17) | 0.001–0.017 | 0.003–0.026 | yes |
| 7 | log(edges) | 0.05 | 17 | 8.71 | 19.09 (13/17) | 16.54 (11/17) | 15.24 (13/17) | 15.41 (16/17) | 18.02 (16/17) | 0.000–0.011 | 0.000–0.011 | yes |
| 7 | log(edges) | 0.01 | 17 | 8.31 | 18.40 (14/17) | 16.46 (12/17) | 15.60 (13/17) | 16.05 (16/17) | 18.18 (16/17) | 0.000–0.006 | 0.000–0.006 | yes |
| 7 | log(edges) | 0.10 | 17 | 9.13 | 18.94 (13/17) | 16.57 (11/17) | 15.05 (13/17) | 15.47 (15/17) | 17.84 (15/17) | 0.001–0.017 | 0.003–0.022 | yes |
| 7 | AIC | 0.05 | 17 | 8.91 | 19.09 (13/17) | 16.63 (11/17) | 15.25 (13/17) | 15.27 (16/17) | 17.85 (15/17) | 0.000–0.011 | 0.001–0.011 | yes |
| 7 | AIC | 0.01 | 17 | 8.53 | 18.60 (14/17) | 16.48 (12/17) | 15.54 (13/17) | 15.88 (16/17) | 17.97 (15/17) | 0.000–0.007 | 0.000–0.007 | yes |
| 7 | AIC | 0.10 | 17 | 9.33 | 18.94 (13/17) | 16.63 (11/17) | 15.06 (13/17) | 15.33 (15/17) | 17.71 (15/17) | 0.001–0.017 | 0.005–0.026 | yes |
| 12 | log(dyads) [main] | 0.05 | 17 | 7.95 | 20.72 (15/17) | 16.98 (14/17) | 15.37 (15/17) | 15.16 (14/17) | 16.82 (16/17) | 0.000–0.003 | 0.001–0.005 | yes |
| 12 | log(dyads) [main] | 0.01 | 17 | 7.82 | 19.77 (15/17) | 16.53 (14/17) | 15.91 (15/17) | 15.69 (14/17) | 17.28 (16/17) | 0.000–0.003 | 0.001–0.005 | yes |
| 12 | log(dyads) [main] | 0.10 | 17 | 8.05 | 20.72 (15/17) | 16.98 (14/17) | 15.37 (14/17) | 15.15 (14/17) | 16.72 (16/17) | 0.000–0.003 | 0.001–0.005 | yes |
| 12 | log(nodes) | 0.05 | 17 | 8.06 | 20.78 (15/17) | 17.07 (14/17) | 15.25 (14/17) | 15.12 (14/17) | 16.71 (16/17) | 0.000–0.003 | 0.001–0.005 | yes |
| 12 | log(nodes) | 0.01 | 17 | 7.95 | 19.94 (15/17) | 16.66 (14/17) | 15.76 (14/17) | 15.60 (14/17) | 17.10 (16/17) | 0.000–0.003 | 0.001–0.006 | yes |
| 12 | log(nodes) | 0.10 | 17 | 8.15 | 20.78 (15/17) | 17.07 (14/17) | 15.25 (14/17) | 15.13 (14/17) | 16.62 (16/17) | 0.000–0.003 | 0.001–0.005 | yes |
| 12 | log(edges) | 0.05 | 17 | 8.06 | 20.72 (15/17) | 16.98 (14/17) | 15.35 (14/17) | 15.08 (14/17) | 16.81 (16/17) | 0.000–0.004 | 0.001–0.005 | yes |
| 12 | log(edges) | 0.01 | 17 | 7.95 | 19.86 (15/17) | 16.54 (14/17) | 15.86 (14/17) | 15.56 (14/17) | 17.22 (16/17) | 0.000–0.004 | 0.001–0.006 | yes |
| 12 | log(edges) | 0.10 | 17 | 8.15 | 20.72 (15/17) | 16.98 (14/17) | 15.35 (14/17) | 15.09 (14/17) | 16.71 (16/17) | 0.000–0.004 | 0.001–0.005 | yes |
| 12 | AIC | 0.05 | 17 | 8.37 | 20.92 (15/17) | 17.12 (14/17) | 15.04 (14/17) | 14.87 (14/17) | 16.68 (15/17) | 0.000–0.004 | 0.001–0.008 | yes |
| 12 | AIC | 0.01 | 17 | 8.26 | 20.11 (15/17) | 16.74 (14/17) | 15.51 (14/17) | 15.35 (14/17) | 17.02 (15/17) | 0.000–0.004 | 0.001–0.008 | yes |
| 12 | AIC | 0.10 | 17 | 8.43 | 20.92 (15/17) | 17.12 (14/17) | 15.06 (14/17) | 14.88 (14/17) | 16.58 (15/17) | 0.000–0.004 | 0.001–0.008 | yes |

### 3c. Adequate reported models by threshold (of 85 runs per method; the penalty does not enter)

| b | α | Forge | stepwise | hill-climb from null | random local search | random | TPE | scored networks |
|---|---|---|---|---|---|---|---|---|
| 7 | 0.05 | 33 | 8 | 11 | 21 | 22 | 19 | 9 |
| 7 | 0.01 | 52 | 32 | 26 | 34 | 38 | 32 | 14 |
| 7 | 0.10 | 28 | 5 | 8 | 20 | 16 | 19 | 7 |
| 12 | 0.05 | 39 | 13 | 10 | 21 | 24 | 25 | 12 |
| 12 | 0.01 | 54 | 32 | 30 | 39 | 43 | 40 | 14 |
| 12 | 0.10 | 33 | 8 | 8 | 18 | 20 | 24 | 9 |

## 4. Density tolerance 15% (final scoring only; `sensitivity_density_nsim.py` applied to 17 networks)

| b | density tolerance | networks | scored | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max | adequate runs: Forge, stepwise, hill-climb from null, random local search, random, TPE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 15% | some method adequate | 8 | 5.78 | 21.89 (8/8) | 19.66 (7/8) | 15.01 (7/8) | 14.45 (8/8) | 16.21 (8/8) | 0.008–0.016 | 0.039–0.039 | 33, 8, 11, 20, 22, 19 |
| 7 | 15% | all 17 | 17 | 9.49 | 18.85 (12/17) | 16.35 (10/17) | 15.22 (12/17) | 15.19 (15/17) | 17.90 (16/17) | 0.000–0.035 | 0.000–0.035 | 33, 8, 11, 20, 22, 19 |
| 7 | 25% [main] | some method adequate | 8 | 5.78 | 21.96 (8/8) | 19.73 (7/8) | 14.72 (7/8) | 14.55 (8/8) | 16.26 (8/8) | 0.008–0.016 | 0.039–0.039 | 33, 8, 11, 21, 22, 19 |
| 7 | 25% [main] | all 17 | 17 | 8.69 | 19.06 (13/17) | 16.56 (11/17) | 15.26 (13/17) | 15.36 (16/17) | 18.06 (16/17) | 0.000–0.011 | 0.000–0.011 | 33, 8, 11, 21, 22, 19 |
| 12 | 15% | some method adequate | 12 | 5.92 | 22.62 (12/12) | 18.52 (11/12) | 15.50 (12/12) | 14.44 (11/12) | 16.00 (12/12) | 0.000–0.002 | 0.002–0.002 | 39, 13, 10, 20, 24, 25 |
| 12 | 15% | all 17 | 17 | 8.22 | 20.66 (15/17) | 16.89 (14/17) | 15.41 (15/17) | 15.07 (14/17) | 16.75 (16/17) | 0.000–0.003 | 0.001–0.008 | 39, 13, 10, 20, 24, 25 |
| 12 | 25% [main] | some method adequate | 12 | 5.53 | 22.70 (12/12) | 18.64 (11/12) | 15.45 (12/12) | 14.57 (11/12) | 16.10 (12/12) | 0.000–0.001 | 0.002–0.002 | 39, 13, 10, 21, 24, 25 |
| 12 | 25% [main] | all 17 | 17 | 7.95 | 20.72 (15/17) | 16.98 (14/17) | 15.37 (15/17) | 15.16 (14/17) | 16.82 (16/17) | 0.000–0.003 | 0.001–0.005 | 39, 13, 10, 21, 24, 25 |

## 5. Adequate reported models if one set of 100 simulations decided (of 85 runs)

Each of the ten sets in turn (five per seed block); the model must still be usable under both blocks. As in `sensitivity_density_nsim.md`, section 2b; a verdict from 50 or 200 simulations cannot be recomputed from the stored records.

| b | method | main rule | single set: minimum | median | maximum | usable reported models | sets disagree |
|---|---|---|---|---|---|---|---|
| 7 | Forge | 33 | 29 | 34 | 38 | 78 | 11 |
| 7 | stepwise | 8 | 5 | 8 | 9 | 81 | 10 |
| 7 | hill-climb from null | 11 | 10 | 11 | 12 | 83 | 4 |
| 7 | random local search | 21 | 21 | 22 | 23 | 80 | 3 |
| 7 | random | 22 | 21 | 22 | 26 | 72 | 11 |
| 7 | TPE | 19 | 18 | 20 | 22 | 63 | 7 |
| 12 | Forge | 39 | 40 | 42 | 45 | 79 | 14 |
| 12 | stepwise | 13 | 8 | 12 | 16 | 80 | 15 |
| 12 | hill-climb from null | 10 | 10 | 12 | 13 | 82 | 8 |
| 12 | random local search | 21 | 20 | 22 | 25 | 78 | 9 |
| 12 | random | 24 | 23 | 26 | 30 | 75 | 15 |
| 12 | TPE | 25 | 24 | 26 | 28 | 67 | 10 |

## 6. Forge: LLM calls, waiting time and cost per run (as `budget_evidence.md`, section 3)

| networks | runs | fits | LLM calls | LLM seconds | LLM cost (USD) | fit seconds | total seconds | LLM share of time |
|---|---|---|---|---|---|---|---|---|
| **17 test networks, mean per run** | 85 | 11.8 | 10.3 | 171 | 0.130 | 360 | 531 | 32% |
| **ten networks of report_main.md, mean per run** | 50 | 11.8 | 10.2 | 132 | 0.125 | 528 | 660 | 20% |
| **seven added networks, mean per run** | 35 | 11.9 | 10.4 | 226 | 0.136 | 120 | 346 | 65% |
| **4 development networks, mean per run** | 20 | 13.4 | 12.8 | 105 | 0.145 | 76 | 180 | 58% |
| **5 large networks, mean per run** | 15 | 7.0 | 4.7 | 46 | 0.129 | 23682 | 23729 | 0% |

All 120 Forge runs on real networks (17 test, 4 development, 5 large): LLM cost 15.86 USD in total, median 0.128, maximum 0.201 USD per run; 10.0 LLM calls per run on average. The 85 runs on the test networks cost 11.03 USD.


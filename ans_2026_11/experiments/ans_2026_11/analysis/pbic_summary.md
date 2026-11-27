# PBIC of the reported models, 17 test networks

Script: `code/pbic_report.py` (2026-11-26); values in `analysis/pbic_reported.jsonl` (from `code/pbic_reported.R`, R 4.3.1, ergm 4.9.0). PBIC = −2 log pseudo-likelihood at the maximum pseudo-likelihood estimate + k log(dyads), the BIC that ergm reports for a fit with `estimate = "MPLE"`. PROTOCOL section 8 lists PBIC among the quantities to report; no run computed it (`compute_pbic` was false), and it was computed on 2026-11-26, after all results had been seen. The models are the ones each method reported after 7 and after 12 fits; usability and adequacy are those of the main evaluation (S_eval-L). Sections 2 and 3 are post hoc uses.

Reported models: 588 distinct (network, specification) pairs; PBIC missing for 0.
Check: for the 108 reported models without a dependence term the pseudo-likelihood is the likelihood; the largest relative difference between PBIC and the stored BIC is 6.5e-15.

## 1. Median PBIC of the usable reported models

Cell: median PBIC (usable reported models / runs). A model is usable when it passed the convergence and density checks in both seed blocks.

### 7 fits

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 460.0 (5/5) | 486.4 (5/5) | 529.3 (4/5) | 482.8 (5/5) | 500.3 (5/5) | 475.0 (5/5) |
| lazega | 3142.9 (5/5) | 4622.8 (4/5) | 4349.1 (4/5) | 4199.9 (5/5) | 4017.7 (4/5) | 4279.1 (5/5) |
| noordin_top | 1055.1 (5/5) | 1261.4 (5/5) | 1331.1 (5/5) | 1130.3 (5/5) | 1148.0 (5/5) | 1257.0 (5/5) |
| manufacturing_emails | 28403.4 (5/5) | 27555.6 (5/5) | 27555.6 (5/5) | 28403.4 (5/5) | 26070.8 (2/5) | – (0/5) |
| enron_emails | 17830.7 (5/5) | 18817.6 (5/5) | 18817.6 (5/5) | 17830.7 (5/5) | 17524.8 (2/5) | 19466.5 (3/5) |
| faux_mesa | 1485.2 (5/5) | 1651.1 (5/5) | 1995.9 (5/5) | 1955.6 (4/5) | 1678.7 (4/5) | 1539.5 (4/5) |
| faux_dixon | 7411.8 (5/5) | 10345.9 (5/5) | 10363.2 (5/5) | 10373.1 (5/5) | 9958.8 (4/5) | 11629.8 (3/5) |
| faux_magnolia | 10862.3 (3/5) | 12395.9 (5/5) | 12395.9 (5/5) | 13312.9 (3/5) | 11260.6 (3/5) | 12832.5 (4/5) |
| faux_desert | 2375.0 (4/5) | 3644.1 (5/5) | 3389.4 (5/5) | 2785.1 (4/5) | 2958.6 (4/5) | 3108.2 (2/5) |
| uk_faculty | 2859.1 (5/5) | 4233.1 (5/5) | 4233.1 (5/5) | 4085.8 (5/5) | 3885.9 (5/5) | 3953.6 (3/5) |
| karate | 397.2 (5/5) | 411.6 (5/5) | 353.9 (5/5) | 348.2 (5/5) | 399.0 (5/5) | 359.3 (5/5) |
| vdbunt_students | 268.5 (4/5) | 421.2 (5/5) | 417.4 (5/5) | 337.9 (5/5) | 302.2 (5/5) | 304.1 (4/5) |
| chemnet | 729.5 (5/5) | 1142.5 (5/5) | 1109.1 (5/5) | 1060.8 (5/5) | 938.0 (5/5) | 943.8 (5/5) |
| swiss_coauthor | 1063.6 (5/5) | 1678.7 (5/5) | 1646.0 (5/5) | 1582.1 (5/5) | 1632.0 (5/5) | 1637.2 (5/5) |
| addhealth_c3 | 584.2 (5/5) | 682.1 (5/5) | 747.1 (5/5) | 737.2 (5/5) | 758.9 (5/5) | 616.2 (3/5) |
| french_blogs | 7318.1 (2/5) | 7809.5 (2/5) | 7809.5 (5/5) | 7296.4 (4/5) | 7589.9 (4/5) | 10026.0 (3/5) |
| mcfarland_c508 | 403.6 (5/5) | 685.7 (5/5) | 690.1 (5/5) | 628.4 (5/5) | 631.7 (5/5) | 625.4 (4/5) |

Networks on which the method has the lowest median PBIC (ties counted for each): Forge 13, stepwise 0, hill-climb from null 0, random local search 2, random 2, TPE 0. This count ignores adequacy.

### 12 fits

| network | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| lazega_partners | 460.0 (5/5) | 457.2 (5/5) | 474.9 (4/5) | 471.0 (5/5) | 484.7 (5/5) | 462.6 (4/5) |
| lazega | 3163.5 (5/5) | 4511.0 (4/5) | 4262.7 (5/5) | 4199.9 (5/5) | 4284.8 (3/5) | 4238.8 (5/5) |
| noordin_top | 1055.1 (5/5) | 1261.4 (5/5) | 1261.9 (5/5) | 1103.3 (5/5) | 1220.2 (5/5) | 1176.6 (5/5) |
| manufacturing_emails | 28403.4 (5/5) | 24622.6 (5/5) | 26841.6 (4/5) | 27555.6 (5/5) | 26070.8 (2/5) | – (0/5) |
| enron_emails | 17830.7 (5/5) | 18817.6 (5/5) | 17830.7 (5/5) | 17830.7 (5/5) | 17524.8 (5/5) | 17524.8 (3/5) |
| faux_mesa | 1485.2 (5/5) | 1603.4 (5/5) | 1995.9 (5/5) | 1658.3 (5/5) | 1552.5 (4/5) | 1542.5 (5/5) |
| faux_dixon | 7320.6 (5/5) | 10345.9 (5/5) | 10243.9 (5/5) | 10174.4 (5/5) | 9971.0 (5/5) | 10326.2 (4/5) |
| faux_magnolia | – (0/5) | 12395.9 (3/5) | 12277.7 (5/5) | 11761.8 (2/5) | 11235.5 (3/5) | 12394.1 (5/5) |
| faux_desert | 2377.7 (5/5) | 2861.0 (5/5) | 2844.2 (5/5) | 2859.1 (5/5) | 2778.1 (4/5) | 2733.8 (3/5) |
| uk_faculty | 2826.0 (5/5) | 4233.1 (5/5) | 4179.8 (5/5) | 4073.2 (5/5) | 3972.6 (5/5) | 3953.6 (3/5) |
| karate | 357.3 (5/5) | 411.6 (5/5) | 347.9 (5/5) | 348.2 (5/5) | 353.9 (5/5) | 359.1 (5/5) |
| vdbunt_students | 269.1 (5/5) | 420.7 (5/5) | 403.3 (5/5) | 337.9 (5/5) | 302.2 (5/5) | 304.1 (4/5) |
| chemnet | 729.5 (5/5) | 1102.4 (5/5) | 1036.4 (5/5) | 1069.1 (5/5) | 947.5 (5/5) | 943.8 (5/5) |
| swiss_coauthor | 1057.8 (5/5) | 1697.6 (5/5) | 1638.9 (5/5) | 1594.2 (3/5) | 1536.1 (5/5) | 1637.2 (5/5) |
| addhealth_c3 | 556.8 (5/5) | 682.1 (5/5) | 682.1 (5/5) | 701.1 (5/5) | 551.8 (5/5) | 624.4 (3/5) |
| french_blogs | 7079.2 (4/5) | 7809.5 (3/5) | 7643.3 (4/5) | 7561.7 (3/5) | 7589.9 (4/5) | 7539.2 (5/5) |
| mcfarland_c508 | 382.8 (5/5) | 685.7 (5/5) | 685.5 (5/5) | 626.5 (5/5) | 626.8 (5/5) | 629.6 (3/5) |

Networks on which the method has the lowest median PBIC (ties counted for each): Forge 11, stepwise 2, hill-climb from null 1, random local search 0, random 3, TPE 1. This count ignores adequacy.

## 2. Order of the main table with PBIC in place of BIC (post hoc)

Adequate models first, ordered by PBIC; then usable models that are not adequate, ordered by max|z|; then unusable ones. Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank. The rows with BIC are those of `test17_summary.md`.

| fits | criterion | α | networks | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | BIC | 0.05 | 8 | 5.78 | 21.96 (8/8) | 19.73 (7/8) | 14.72 (7/8) | 14.55 (8/8) | 16.26 (8/8) | 0.0078–0.0156 | 0.0391–0.0391 |
| 7 | PBIC | 0.05 | 8 | 6.65 | 21.66 (8/8) | 19.40 (7/8) | 14.49 (7/8) | 14.54 (8/8) | 16.26 (7/8) | 0.0078–0.0234 | 0.0391–0.0469 |
| 7 | BIC | 0.01 | 14 | 6.86 | 19.14 (13/14) | 17.59 (12/14) | 15.92 (12/14) | 15.96 (14/14) | 17.53 (14/14) | 0.0001–0.0012 | 0.0006–0.0012 |
| 7 | PBIC | 0.01 | 14 | 7.33 | 19.22 (13/14) | 17.44 (12/14) | 15.63 (12/14) | 15.86 (14/14) | 17.53 (13/14) | 0.0001–0.0009 | 0.0006–0.0017 |
| 7 | BIC | 0.10 | 7 | 6.97 | 21.43 (7/7) | 19.16 (6/7) | 14.14 (6/7) | 15.31 (6/7) | 15.99 (6/7) | 0.0156–0.1562 | 0.0781–0.1562 |
| 7 | PBIC | 0.10 | 7 | 7.86 | 21.09 (7/7) | 18.70 (6/7) | 13.87 (6/7) | 15.30 (6/7) | 16.19 (6/7) | 0.0156–0.2188 | 0.0781–0.2188 |
| 12 | BIC | 0.05 | 12 | 5.53 | 22.70 (12/12) | 18.64 (11/12) | 15.45 (12/12) | 14.57 (11/12) | 16.10 (12/12) | 0.0005–0.0015 | 0.0024–0.0024 |
| 12 | PBIC | 0.05 | 12 | 6.42 | 21.87 (11/12) | 18.76 (11/12) | 15.31 (11/12) | 14.68 (11/12) | 15.97 (12/12) | 0.0005–0.0015 | 0.0024–0.0039 |
| 12 | BIC | 0.01 | 14 | 6.78 | 20.64 (13/14) | 16.88 (12/14) | 16.43 (13/14) | 15.51 (12/14) | 16.76 (13/14) | 0.0002–0.0052 | 0.0012–0.0121 |
| 12 | PBIC | 0.01 | 14 | 7.54 | 20.18 (12/14) | 16.96 (12/14) | 16.19 (12/14) | 15.45 (12/14) | 16.68 (13/14) | 0.0006–0.0085 | 0.0031–0.0157 |
| 12 | BIC | 0.10 | 9 | 5.87 | 23.10 (9/9) | 18.42 (8/9) | 14.93 (8/9) | 15.17 (8/9) | 15.51 (9/9) | 0.0039–0.0117 | 0.0195–0.0234 |
| 12 | PBIC | 0.10 | 9 | 7.02 | 22.03 (8/9) | 18.58 (8/9) | 14.68 (8/9) | 15.36 (8/9) | 15.33 (9/9) | 0.0039–0.0117 | 0.0195–0.0312 |
| 7 | BIC, all 17 networks | 0.05 | 17 | 8.69 | 19.06 (13/17) | 16.56 (11/17) | 15.26 (13/17) | 15.36 (16/17) | 18.06 (16/17) | 0.0000–0.0110 | 0.0002–0.0110 |
| 7 | PBIC, all 17 networks | 0.05 | 17 | 9.11 | 18.92 (13/17) | 16.41 (11/17) | 15.15 (13/17) | 15.36 (16/17) | 18.06 (15/17) | 0.0001–0.0110 | 0.0005–0.0110 |
| 7 | BIC, all 17 networks | 0.01 | 17 | 8.26 | 18.34 (14/17) | 16.46 (12/17) | 15.61 (13/17) | 16.08 (16/17) | 18.24 (16/17) | 0.0000–0.0067 | 0.0002–0.0067 |
| 7 | PBIC, all 17 networks | 0.01 | 17 | 8.65 | 18.41 (14/17) | 16.34 (12/17) | 15.37 (13/17) | 15.99 (16/17) | 18.24 (15/17) | 0.0001–0.0056 | 0.0004–0.0056 |
| 7 | BIC, all 17 networks | 0.10 | 17 | 9.12 | 18.92 (13/17) | 16.59 (11/17) | 15.08 (13/17) | 15.42 (15/17) | 17.86 (15/17) | 0.0005–0.0174 | 0.0025–0.0220 |
| 7 | PBIC, all 17 networks | 0.10 | 17 | 9.48 | 18.78 (13/17) | 16.41 (11/17) | 14.97 (13/17) | 15.42 (15/17) | 17.95 (15/17) | 0.0005–0.0174 | 0.0025–0.0300 |
| 12 | BIC, all 17 networks | 0.05 | 17 | 7.95 | 20.72 (15/17) | 16.98 (14/17) | 15.37 (15/17) | 15.16 (14/17) | 16.82 (16/17) | 0.0002–0.0026 | 0.0011–0.0052 |
| 12 | PBIC, all 17 networks | 0.05 | 17 | 8.57 | 20.14 (14/17) | 17.06 (14/17) | 15.27 (14/17) | 15.24 (14/17) | 16.72 (16/17) | 0.0007–0.0038 | 0.0033–0.0067 |
| 12 | BIC, all 17 networks | 0.01 | 17 | 7.82 | 19.77 (15/17) | 16.53 (14/17) | 15.91 (15/17) | 15.69 (14/17) | 17.28 (16/17) | 0.0002–0.0032 | 0.0008–0.0052 |
| 12 | PBIC, all 17 networks | 0.01 | 17 | 8.44 | 19.39 (14/17) | 16.60 (14/17) | 15.72 (14/17) | 15.64 (14/17) | 17.21 (16/17) | 0.0005–0.0056 | 0.0025–0.0056 |
| 12 | BIC, all 17 networks | 0.10 | 17 | 8.05 | 20.72 (15/17) | 16.98 (14/17) | 15.37 (14/17) | 15.15 (14/17) | 16.72 (16/17) | 0.0002–0.0026 | 0.0011–0.0052 |
| 12 | PBIC, all 17 networks | 0.10 | 17 | 8.66 | 20.16 (14/17) | 17.06 (14/17) | 15.24 (14/17) | 15.25 (14/17) | 16.63 (16/17) | 0.0007–0.0038 | 0.0033–0.0077 |

## 3. BIC and PBIC of the same models (description)

Spearman rank correlation, within a network, over the distinct usable reported models (7 or 12 fits, all methods). BIC is the larger of the two seed blocks, as in the main table. Models with a dependence term are those for which the two can differ.

| network | usable reported models | with a dependence term | Spearman ρ, all | Spearman ρ, with a dependence term |
|---|---|---|---|---|
| lazega_partners | 35 | 30 | 0.91 | 0.86 |
| lazega | 41 | 30 | 1.00 | 0.99 |
| noordin_top | 35 | 21 | 0.96 | 0.89 |
| manufacturing_emails | 6 | 5 | 0.77 | 0.90 |
| enron_emails | 16 | 14 | 0.84 | 0.77 |
| faux_mesa | 26 | 22 | 0.91 | 0.94 |
| faux_dixon | 40 | 30 | 0.91 | 0.91 |
| faux_magnolia | 23 | 17 | 0.88 | 0.90 |
| faux_desert | 29 | 25 | 0.96 | 0.98 |
| uk_faculty | 28 | 27 | 0.88 | 0.89 |
| karate | 31 | 28 | 0.87 | 0.83 |
| vdbunt_students | 30 | 24 | 0.96 | 0.97 |
| chemnet | 43 | 34 | 0.97 | 0.97 |
| swiss_coauthor | 40 | 20 | 0.99 | 1.00 |
| addhealth_c3 | 34 | 33 | 0.92 | 0.91 |
| french_blogs | 21 | 17 | 0.97 | 0.96 |
| mcfarland_c508 | 28 | 21 | 0.99 | 0.98 |

Median over the 17 networks with a value: 0.92; range 0.77 to 1.00.

# Sensitivity to the density tolerance and to simulation noise (S_eval-L records; post hoc)

Rules written before the run: `paper_summaries_spec_2026-11-17.md`, section C. The searches used a tolerance of 25% when accepting edits and choosing the reported model; here only the final scoring changes, so every run reports the same model as in the main table.

Wilcoxon p-values: exact null distribution without a tie correction, which reproduces the values in `report_main.md`, `posthoc_checks.md` and `sensitivity.md`; the default of SciPy 1.15 handles tied differences differently and gives, for example, 0.051 instead of 0.064 for TPE at 12 fits on ten networks.

## 1. Density tolerance

15%: a model whose simulated edge count differs from the observed one by more than 15% under either seed block is unusable. 35%: see section 1c; models rejected at 25% have no GOF record, so the 35% rows equal the main setting except for the models listed there.

### 1a. Main table (PROTOCOL 8a): test networks where some method reaches an adequate model

Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank.

| b | density tolerance | networks | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 15% | 4 | 4.22 | 18.85 (4/4) | 19.25 (4/4) | 17.55 (4/4) | 16.18 (4/4) | 16.95 (4/4) | 0.125–0.125 | 0.625–0.625 |
| 7 | 25% [main] | 4 | 4.22 | 19.00 (4/4) | 19.38 (4/4) | 16.98 (4/4) | 16.38 (4/4) | 17.05 (4/4) | 0.125–0.125 | 0.625–0.625 |
| 12 | 15% | 6 | 5.75 | 21.50 (6/6) | 19.13 (6/6) | 14.65 (6/6) | 16.87 (6/6) | 15.10 (6/6) | 0.031–0.031 | 0.156–0.156 |
| 12 | 25% [main] | 6 | 4.97 | 21.67 (6/6) | 19.38 (6/6) | 14.55 (6/6) | 17.13 (6/6) | 15.30 (6/6) | 0.031–0.031 | 0.156–0.156 |

### 1b. Same order scored on all ten test networks (post hoc supplement)

Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank.

| b | density tolerance | networks | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 15% | 10 | 9.17 | 16.71 (7/10) | 15.61 (6/10) | 16.03 (8/10) | 16.66 (9/10) | 18.82 (10/10) | 0.002–0.131 | 0.010–0.148 |
| 7 | 25% [main] | 10 | 7.82 | 17.07 (8/10) | 15.96 (7/10) | 16.10 (9/10) | 16.95 (10/10) | 19.10 (10/10) | 0.002–0.027 | 0.010–0.039 |
| 12 | 15% | 10 | 8.63 | 19.12 (8/10) | 16.71 (9/10) | 14.93 (9/10) | 17.03 (9/10) | 16.58 (9/10) | 0.014–0.064 | 0.068–0.082 |
| 12 | 25% [main] | 10 | 8.16 | 19.22 (8/10) | 16.86 (9/10) | 14.87 (9/10) | 17.19 (9/10) | 16.70 (9/10) | 0.010–0.064 | 0.049–0.064 |

### 1d. Development networks, scored ones only (listed separately)

Mean rank (1 = best); in brackets the number of networks on which Forge has the better mean rank.

| b | density tolerance | networks | Forge | stepwise | hill-climb from null | random local search | random | TPE | Wilcoxon p, min–max | Holm p, min–max |
|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 15% | 4 | 11.67 | 17.22 (4/4) | 16.88 (4/4) | 15.50 (3/4) | 14.68 (2/4) | 17.05 (4/4) | 0.125–1.000 | 0.625–1.000 |
| 7 | 25% [main] | 4 | 11.67 | 17.22 (4/4) | 16.88 (4/4) | 15.50 (3/4) | 14.68 (2/4) | 17.05 (4/4) | 0.125–1.000 | 0.625–1.000 |
| 12 | 15% | 4 | 14.68 | 15.38 (3/4) | 15.35 (3/4) | 15.48 (1/4) | 14.50 (1/4) | 17.62 (2/4) | 0.625–0.875 | 1.000–1.000 |
| 12 | 25% [main] | 4 | 14.68 | 15.38 (3/4) | 15.35 (3/4) | 15.48 (1/4) | 14.50 (1/4) | 17.62 (2/4) | 0.625–0.875 | 1.000–1.000 |

### Reported models that are usable and adequate, by tolerance (test networks, 50 repetitions per method)

| b | density tolerance | Forge: adequate | usable | stepwise: adequate | usable | hill-climb from null: adequate | usable | random local search: adequate | usable | random: adequate | usable | TPE: adequate | usable |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 15% | 19/50 | 44/50 | 3/50 | 49/50 | 4/50 | 48/50 | 10/50 | 45/50 | 9/50 | 38/50 | 10/50 | 34/50 |
| 7 | 25% | 19/50 | 47/50 | 3/50 | 49/50 | 4/50 | 48/50 | 11/50 | 46/50 | 9/50 | 38/50 | 10/50 | 34/50 |
| 12 | 15% | 21/50 | 44/50 | 8/50 | 47/50 | 3/50 | 48/50 | 12/50 | 46/50 | 11/50 | 41/50 | 15/50 | 37/50 |
| 12 | 25% | 21/50 | 45/50 | 8/50 | 47/50 | 3/50 | 48/50 | 13/50 | 47/50 | 11/50 | 41/50 | 15/50 | 37/50 |

Reported models that are usable at 25% and unusable at 15% (per repetition; adequate ones in brackets):

- 7 fits: Forge 3 (0); stepwise 0 (0); hill-climb from null 0 (0); random local search 1 (1); random 0 (0); TPE 0 (0)
- 12 fits: Forge 1 (0); stepwise 0 (0); hill-climb from null 0 (0); random local search 1 (1); random 0 (0); TPE 0 (0)

### 1c. Tolerance 35%

A model rejected by the density check at 25% was not simulated for GOF (`eval_spec.R` stops there), so it has no max|z| and no adequacy verdict. Reported models (per repetition) that are unusable only because of the density check and whose error is at most 35% under both seed blocks, i.e. that a 35% tolerance would admit but that cannot be scored:

- test, 7 fits, lazega, stepwise: `edges + gwdsp(decay=0.5, fixed=TRUE)` (errors 0.256 / 0.051; status DENSITY_REJECT / OK)
- test, 12 fits, lazega, stepwise: `edges + gwdsp(decay=0.5, fixed=TRUE)` (errors 0.256 / 0.051; status DENSITY_REJECT / OK)
Total: 2. These stay unusable here, so for the methods and networks listed the 35% result is a lower bound; all other entries are identical to the main table.

## 2. Number of simulations: what the stored records allow

The adequacy verdict of the main table: under each seed block, five sets of 100 simulations give five Monte Carlo p-values; the block's p is their median; a model is adequate when p ≥ 0.05 under both blocks. The S_eval-L records on this computer hold the five p-values and the five max|z| values per block, not the statistics of the individual simulated networks (those are in the evaluation cache on CARC). **A verdict from 50 or from 200 simulations therefore cannot be recomputed from these records**; it could be recomputed on CARC from the cached simulations without refitting. The two tables below describe how much the verdict depends on which 100 simulations are used; they are not a substitute for that recomputation.

### 2a. Agreement of the ten single-set verdicts (usable reported models, test networks, per repetition)

| b | method | usable reported models | all ten sets say adequate | all ten say not adequate | sets disagree | of the disagreeing: adequate under the main rule |
|---|---|---|---|---|---|---|
| 7 | Forge | 47 | 19 | 26 | 2 | 0 |
| 7 | stepwise | 49 | 2 | 43 | 4 | 1 |
| 7 | hill-climb from null | 48 | 4 | 44 | 0 | 0 |
| 7 | random local search | 46 | 11 | 35 | 0 | 0 |
| 7 | random | 38 | 9 | 25 | 4 | 0 |
| 7 | TPE | 34 | 8 | 22 | 4 | 2 |
| 12 | Forge | 45 | 20 | 22 | 3 | 1 |
| 12 | stepwise | 47 | 5 | 37 | 5 | 3 |
| 12 | hill-climb from null | 48 | 3 | 43 | 2 | 0 |
| 12 | random local search | 47 | 11 | 31 | 5 | 2 |
| 12 | random | 41 | 11 | 25 | 5 | 0 |
| 12 | TPE | 37 | 11 | 20 | 6 | 4 |

### 2b. Adequate reported models if one set of 100 simulations decided (test networks, of 50 repetitions)

Each of the ten sets in turn (five per seed block); the model must still be usable under both blocks.

| b | method | main rule | single set: minimum | median | maximum |
|---|---|---|---|---|---|
| 7 | Forge | 19 | 19 | 20 | 20 |
| 7 | stepwise | 3 | 2 | 3 | 6 |
| 7 | hill-climb from null | 4 | 4 | 4 | 4 |
| 7 | random local search | 11 | 11 | 11 | 11 |
| 7 | random | 9 | 9 | 10 | 11 |
| 7 | TPE | 10 | 9 | 10 | 11 |
| 12 | Forge | 21 | 20 | 22 | 22 |
| 12 | stepwise | 8 | 5 | 8 | 10 |
| 12 | hill-climb from null | 3 | 3 | 4 | 4 |
| 12 | random local search | 13 | 12 | 13 | 15 |
| 12 | random | 11 | 11 | 13 | 14 |
| 12 | TPE | 15 | 13 | 15 | 16 |


# Post hoc checks on S_eval-L (2026-11-13; description only)

## 1. Reported models (b = 7 and 12, distinct models): S_eval versus S_eval-L

| networks | method | models | usable in both | unusable → usable | usable → unusable | unusable in both | adequate S_eval | adequate S_eval-L |
|---|---|---|---|---|---|---|---|---|
| test | Forge | 49 | 36 | 7 | 3 | 3 | 17 | 17 |
| test | stepwise | 44 | 40 | 2 | 0 | 2 | 2 | 3 |
| test | hill-climb from null | 76 | 68 | 4 | 2 | 2 | 6 | 7 |
| test | random local search | 76 | 67 | 3 | 2 | 4 | 19 | 20 |
| test | random | 60 | 47 | 6 | 4 | 3 | 12 | 13 |
| test | TPE | 66 | 52 | 5 | 6 | 3 | 18 | 19 |
| test | LLM start + random edits | 60 | 49 | 4 | 0 | 7 | 21 | 23 |
| development | Forge | 22 | 18 | 1 | 3 | 0 | 15 | 14 |
| development | stepwise | 17 | 17 | 0 | 0 | 0 | 6 | 5 |
| development | hill-climb from null | 26 | 25 | 0 | 1 | 0 | 14 | 12 |
| development | random local search | 34 | 31 | 1 | 0 | 2 | 22 | 23 |
| development | random | 28 | 23 | 2 | 1 | 2 | 20 | 21 |
| development | TPE | 26 | 18 | 1 | 5 | 2 | 16 | 15 |
| development | LLM start + random edits | 17 | 13 | 0 | 3 | 1 | 8 | 6 |

## 2. Reported models under S_eval-L without a BIC or with an infinite coefficient (per repetition)

| networks | b | method | repetitions | usable | usable with an infinite coefficient | usable without BIC | adequate without BIC (ranked by max\|z\| below every adequate model with a BIC) |
|---|---|---|---|---|---|---|---|
| test | 7 | Forge | 50 | 47 | 0 | 0 | 0 |
| test | 7 | stepwise | 50 | 49 | 3 | 0 | 0 |
| test | 7 | hill-climb from null | 50 | 48 | 6 | 2 | 1 |
| test | 7 | random local search | 50 | 46 | 4 | 4 | 1 |
| test | 7 | random | 50 | 38 | 4 | 1 | 0 |
| test | 7 | TPE | 50 | 34 | 8 | 3 | 1 |
| test | 12 | Forge | 50 | 45 | 0 | 0 | 0 |
| test | 12 | stepwise | 50 | 47 | 2 | 0 | 0 |
| test | 12 | hill-climb from null | 50 | 48 | 5 | 1 | 0 |
| test | 12 | random local search | 50 | 47 | 8 | 5 | 2 |
| test | 12 | random | 50 | 41 | 6 | 2 | 0 |
| test | 12 | TPE | 50 | 37 | 8 | 6 | 4 |
| development | 7 | Forge | 20 | 18 | 1 | 0 | 0 |
| development | 7 | stepwise | 20 | 20 | 0 | 0 | 0 |
| development | 7 | hill-climb from null | 20 | 19 | 1 | 0 | 0 |
| development | 7 | random local search | 20 | 18 | 4 | 3 | 2 |
| development | 7 | random | 20 | 18 | 4 | 1 | 1 |
| development | 7 | TPE | 20 | 16 | 6 | 1 | 1 |
| development | 12 | Forge | 20 | 17 | 1 | 0 | 0 |
| development | 12 | stepwise | 20 | 20 | 0 | 0 | 0 |
| development | 12 | hill-climb from null | 20 | 20 | 1 | 0 | 0 |
| development | 12 | random local search | 20 | 20 | 3 | 3 | 3 |
| development | 12 | random | 20 | 19 | 2 | 1 | 1 |
| development | 12 | TPE | 20 | 15 | 4 | 1 | 1 |

Where the adequate models without a BIC are:

- development, b = 7, glasgow_s50: random local search × 1, random × 1
- development, b = 7, krackhardt: random local search × 1, TPE × 1
- development, b = 12, glasgow_s50: random local search × 1, random × 1
- development, b = 12, krackhardt: random local search × 2, TPE × 1
- test, b = 7, faux_mesa: hill-climb from null × 1, random local search × 1
- test, b = 7, noordin_top: TPE × 1
- test, b = 12, faux_desert: TPE × 2
- test, b = 12, faux_mesa: random local search × 1
- test, b = 12, noordin_top: random local search × 1, TPE × 2

## 3. Sensitivity of the main comparison to the treatment of usable models without a BIC

Three treatments: as implemented (ranked by max|z| below every adequate model with a BIC); counted as unusable; adequate ones ranked ahead of every model with a BIC (the most favourable case for the methods that report them).

- as implemented, b = 7: 4 scored test networks; mean rank Forge 4.22; stepwise 19.00 (Forge better on 4/4, p = 0.125); hill-climb from null 19.38 (Forge better on 4/4, p = 0.125); random local search 16.98 (Forge better on 4/4, p = 0.125); random 16.38 (Forge better on 4/4, p = 0.125); TPE 17.05 (Forge better on 4/4, p = 0.125)
- as implemented, b = 12: 6 scored test networks; mean rank Forge 4.97; stepwise 21.67 (Forge better on 6/6, p = 0.031); hill-climb from null 19.38 (Forge better on 6/6, p = 0.031); random local search 14.55 (Forge better on 6/6, p = 0.031); random 17.13 (Forge better on 6/6, p = 0.031); TPE 15.30 (Forge better on 6/6, p = 0.031)
- without-BIC models unusable, b = 7: 4 scored test networks; mean rank Forge 4.20; stepwise 17.75 (Forge better on 4/4, p = 0.125); hill-climb from null 18.88 (Forge better on 4/4, p = 0.125); random local search 17.95 (Forge better on 4/4, p = 0.125); random 15.80 (Forge better on 4/4, p = 0.125); TPE 18.43 (Forge better on 4/4, p = 0.125)
- without-BIC models unusable, b = 12: 6 scored test networks; mean rank Forge 4.97; stepwise 19.87 (Forge better on 6/6, p = 0.031); hill-climb from null 17.80 (Forge better on 6/6, p = 0.031); random local search 15.85 (Forge better on 6/6, p = 0.031); random 16.88 (Forge better on 6/6, p = 0.031); TPE 17.63 (Forge better on 6/6, p = 0.031)
- adequate without-BIC models ranked first, b = 7: 4 scored test networks; mean rank Forge 4.97; stepwise 19.10 (Forge better on 4/4, p = 0.125); hill-climb from null 18.90 (Forge better on 4/4, p = 0.125); random local search 16.60 (Forge better on 4/4, p = 0.125); random 16.57 (Forge better on 4/4, p = 0.125); TPE 16.85 (Forge better on 4/4, p = 0.125)
- adequate without-BIC models ranked first, b = 12: 6 scored test networks; mean rank Forge 5.97; stepwise 21.77 (Forge better on 6/6, p = 0.031); hill-climb from null 19.42 (Forge better on 6/6, p = 0.031); random local search 14.05 (Forge better on 6/6, p = 0.031); random 17.57 (Forge better on 6/6, p = 0.031); TPE 14.23 (Forge better on 6/6, p = 0.031)

## 4. The adequacy-then-BIC order scored on all ten test networks (computed after the main table was seen)

The main table (PROTOCOL 8a) scores only the networks where some method reaches an adequate model: 4 networks at b = 7, 6 at b = 12. With 4 networks the smallest possible two-sided Wilcoxon p is 0.125, with 6 it is 0.031 (0.156 after Holm over five baselines), so that test cannot reach 0.05 even when Forge is better on every network. Below, the same order (inadequate models by max|z|, unusable last) is scored on all ten networks.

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

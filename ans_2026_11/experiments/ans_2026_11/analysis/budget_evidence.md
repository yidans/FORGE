# Evidence for the efficiency argument: budgets, anytime curves, time and cost

Post hoc (PROTOCOL change log 2026-11-16 18:25). CPU only; no LLM call was made for this file.

## 1. Real networks: Forge with 12 fits against the baselines with 12, 25 and 50 fits (S_eval-L)

Reported model of each run at b fits (6c order: adequate by BIC, then usable by max|z|), evaluated under S_eval-L (usable / adequate only if so under both seed blocks). A run that stopped before b fits keeps the model it had when it stopped (stepwise stops by its own rule; hill-climb and random local search stop when no untried edit is left). Five repetitions per method and network. The five large networks are not included: there the baselines (random and TPE only) have 7 fits and no longer runs exist.

### Test networks (10)

**Adequate reported models** (of 5 per network)

| network | Forge, 12 fits | stepwise, 12 | stepwise, 25 | stepwise, 50 | hill-climb from null, 12 | hill-climb from null, 25 | hill-climb from null, 50 | random local search, 12 | random local search, 25 | random local search, 50 | random, 12 | random, 25 | random, 50 | TPE, 12 | TPE, 25 | TPE, 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lazega_partners | 5/5 | 5/5 | 5/5 | 5/5 | 2/5 | 4/5 | 5/5 | 5/5 | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 4/5 | 5/5 |
| lazega | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 0/5 | 0/5 | 0/5 | 1/5 | 1/5 | 1/5 |
| noordin_top | 5/5 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 4/5 | 4/5 | 3/5 | 5/5 | 2/5 | 4/5 | 4/5 | 2/5 | 2/5 | 4/5 |
| manufacturing_emails | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 |
| enron_emails | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 |
| faux_mesa | 5/5 | 3/5 | 5/5 | 5/5 | 1/5 | 4/5 | 5/5 | 2/5 | 4/5 | 5/5 | 3/5 | 4/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| faux_dixon | 1/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 |
| faux_magnolia | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 1/5 |
| faux_desert | 5/5 | 0/5 | 0/5 | 0/5 | 0/5 | 3/5 | 3/5 | 2/5 | 4/5 | 5/5 | 2/5 | 4/5 | 5/5 | 3/5 | 4/5 | 5/5 |
| uk_faculty | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 | 0/5 |
| **total** | **21/50** | **8/50** | **10/50** | **10/50** | **3/50** | **12/50** | **17/50** | **13/50** | **15/50** | **21/50** | **11/50** | **16/50** | **18/50** | **15/50** | **17/50** | **21/50** |

**Mean rank under the 6c order** (Forge at 12 fits and the five baselines at b' fits, 30 runs ranked together per network, 1 = best; last row: mean over the networks, and on how many networks Forge has the better / equal / worse mean rank)

| network | b' | Forge, 12 fits | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|---|
| lazega_partners | 12 | 3.0 | 15.7 | 21.5 | 15.4 | 20.4 | 17.0 |
| lazega | 12 | 9.8 | 24.8 | 14.0 | 14.2 | 20.0 | 10.2 |
| noordin_top | 12 | 3.4 | 27.0 | 22.6 | 10.0 | 14.2 | 15.8 |
| manufacturing_emails | 12 | 12.5 | 6.4 | 12.8 | 13.4 | 21.9 | 26.0 |
| enron_emails | 12 | 8.6 | 23.1 | 19.3 | 12.6 | 13.9 | 15.5 |
| faux_mesa | 12 | 3.0 | 19.6 | 22.2 | 19.6 | 17.0 | 11.6 |
| faux_dixon | 12 | 7.6 | 19.7 | 17.4 | 15.5 | 13.4 | 19.4 |
| faux_magnolia | 12 | 24.5 | 15.6 | 10.5 | 17.9 | 14.8 | 9.7 |
| faux_desert | 12 | 3.0 | 23.2 | 18.6 | 12.6 | 17.8 | 17.8 |
| uk_faculty | 12 | 6.2 | 17.1 | 9.7 | 17.5 | 18.5 | 24.0 |
| lazega_partners | 25 | 3.0 | 17.5 | 18.4 | 17.1 | 20.8 | 16.2 |
| lazega | 25 | 17.2 | 23.8 | 15.8 | 11.8 | 13.4 | 11.0 |
| noordin_top | 25 | 5.8 | 26.4 | 19.6 | 12.4 | 11.8 | 17.0 |
| manufacturing_emails | 25 | 12.2 | 6.5 | 18.6 | 13.7 | 17.5 | 24.5 |
| enron_emails | 25 | 8.4 | 25.5 | 16.5 | 14.2 | 12.2 | 16.2 |
| faux_mesa | 25 | 3.0 | 25.0 | 15.0 | 15.4 | 20.8 | 13.8 |
| faux_dixon | 25 | 8.2 | 19.9 | 16.4 | 15.2 | 11.8 | 21.5 |
| faux_magnolia | 25 | 22.0 | 22.0 | 7.4 | 12.6 | 19.6 | 9.4 |
| faux_desert | 25 | 3.0 | 27.0 | 16.8 | 15.4 | 15.0 | 15.8 |
| uk_faculty | 25 | 11.0 | 21.5 | 12.8 | 12.4 | 14.7 | 20.6 |
| lazega_partners | 50 | 6.4 | 20.0 | 14.2 | 15.4 | 22.8 | 14.2 |
| lazega | 50 | 22.4 | 22.0 | 11.6 | 11.0 | 18.4 | 7.6 |
| noordin_top | 50 | 9.6 | 28.0 | 16.0 | 8.0 | 18.6 | 12.8 |
| manufacturing_emails | 50 | 13.8 | 7.5 | 21.5 | 14.5 | 16.0 | 19.7 |
| enron_emails | 50 | 6.9 | 20.5 | 14.8 | 18.1 | 15.0 | 17.7 |
| faux_mesa | 50 | 3.0 | 19.8 | 16.8 | 17.1 | 20.4 | 15.9 |
| faux_dixon | 50 | 8.6 | 17.5 | 19.5 | 14.2 | 13.0 | 20.2 |
| faux_magnolia | 50 | 21.5 | 21.5 | 7.0 | 15.3 | 19.6 | 8.1 |
| faux_desert | 50 | 3.8 | 27.8 | 19.0 | 15.2 | 12.2 | 15.0 |
| uk_faculty | 50 | 19.0 | 13.0 | 7.3 | 9.0 | 23.5 | 21.2 |
| **mean over networks** | **12** | **8.2** | **19.2** (8 / 0 / 2) | **16.9** (9 / 0 / 1) | **14.9** (9 / 0 / 1) | **17.2** (9 / 0 / 1) | **16.7** (9 / 0 / 1) |
| **mean over networks** | **25** | **9.4** | **21.5** (8 / 1 / 1) | **15.7** (8 / 0 / 2) | **14.0** (8 / 0 / 2) | **15.8** (8 / 0 / 2) | **16.6** (8 / 0 / 2) |
| **mean over networks** | **50** | **11.5** | **19.8** (6 / 1 / 3) | **14.8** (7 / 0 / 3) | **13.8** (6 / 0 / 4) | **17.9** (8 / 0 / 2) | **15.2** (8 / 0 / 2) |

### Development networks (4; used for tuning, shown apart)

**Adequate reported models** (of 5 per network)

| network | Forge, 12 fits | stepwise, 12 | stepwise, 25 | stepwise, 50 | hill-climb from null, 12 | hill-climb from null, 25 | hill-climb from null, 50 | random local search, 12 | random local search, 25 | random local search, 50 | random, 12 | random, 25 | random, 50 | TPE, 12 | TPE, 25 | TPE, 50 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| glasgow_s50 | 2/5 | 0/5 | 0/5 | 0/5 | 0/5 | 1/5 | 2/5 | 1/5 | 2/5 | 4/5 | 5/5 | 5/5 | 4/5 | 3/5 | 4/5 | 5/5 |
| krackhardt | 2/5 | 0/5 | 0/5 | 4/5 | 2/5 | 4/5 | 4/5 | 5/5 | 5/5 | 5/5 | 4/5 | 4/5 | 3/5 | 2/5 | 2/5 | 5/5 |
| florentine | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 | 5/5 |
| kapferer | 5/5 | 5/5 | 5/5 | 5/5 | 4/5 | 5/5 | 5/5 | 5/5 | 4/5 | 5/5 | 3/5 | 4/5 | 5/5 | 4/5 | 5/5 | 5/5 |
| **total** | **14/20** | **10/20** | **10/20** | **14/20** | **11/20** | **15/20** | **16/20** | **16/20** | **16/20** | **19/20** | **17/20** | **18/20** | **17/20** | **14/20** | **16/20** | **20/20** |

**Mean rank under the 6c order** (Forge at 12 fits and the five baselines at b' fits, 30 runs ranked together per network, 1 = best; last row: mean over the networks, and on how many networks Forge has the better / equal / worse mean rank)

| network | b' | Forge, 12 fits | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|---|
| glasgow_s50 | 12 | 17.6 | 19.4 | 19.0 | 15.4 | 7.2 | 14.4 |
| krackhardt | 12 | 16.0 | 21.2 | 16.8 | 7.4 | 9.6 | 22.0 |
| florentine | 12 | 4.3 | 14.4 | 11.7 | 20.3 | 24.1 | 18.2 |
| kapferer | 12 | 20.8 | 6.5 | 13.9 | 18.8 | 17.1 | 15.9 |
| glasgow_s50 | 25 | 17.9 | 22.2 | 16.0 | 14.6 | 12.0 | 10.3 |
| krackhardt | 25 | 19.8 | 23.3 | 10.3 | 7.8 | 12.6 | 19.2 |
| florentine | 25 | 7.5 | 10.3 | 13.4 | 18.1 | 21.5 | 22.2 |
| kapferer | 25 | 23.8 | 7.5 | 11.2 | 20.8 | 16.3 | 13.4 |
| glasgow_s50 | 50 | 19.1 | 23.0 | 15.4 | 11.6 | 16.9 | 7.0 |
| krackhardt | 50 | 22.8 | 22.0 | 10.0 | 7.0 | 19.8 | 11.4 |
| florentine | 50 | 12.0 | 8.0 | 10.0 | 20.2 | 25.2 | 17.6 |
| kapferer | 50 | 26.8 | 11.5 | 14.4 | 17.3 | 11.5 | 11.5 |
| **mean over networks** | **12** | **14.7** | **15.4** (3 / 0 / 1) | **15.3** (3 / 0 / 1) | **15.5** (1 / 0 / 3) | **14.5** (1 / 0 / 3) | **17.6** (2 / 0 / 2) |
| **mean over networks** | **25** | **17.2** | **15.8** (3 / 0 / 1) | **12.7** (1 / 0 / 3) | **15.3** (1 / 0 / 3) | **15.6** (1 / 0 / 3) | **16.3** (1 / 0 / 3) |
| **mean over networks** | **50** | **20.2** | **16.1** (1 / 0 / 3) | **12.4** (0 / 0 / 4) | **14.0** (1 / 0 / 3) | **18.4** (1 / 0 / 3) | **11.9** (1 / 0 / 3) |

## 2. Anytime curves

### Synthetic test set (120 nodes, neu description, 60 networks)

![anytime, synthetic](figures/anytime_synthetic.png)

Number of networks whose reported model has exactly the mechanisms of the generating model, against the number of fits (search-time reported model). Forge has 12 fits; the baselines 50 (`syntest50`).

| fits | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| 1 | 4 | 6 | 6 | 0 | 1 | 2 |
| 2 | 10 | 6 | 12 | 0 | 2 | 3 |
| 3 | 11 | 11 | 12 | 0 | 4 | 3 |
| 5 | 30 | 18 | 19 | 3 | 5 | 4 |
| 7 | 40 | 26 | 23 | 5 | 8 | 9 |
| 10 | 46 | 31 | 28 | 7 | 9 | 15 |
| 12 | 47 | 33 | 31 | 9 | 9 | 18 |
| 15 | – | 36 | 35 | 9 | 9 | 19 |
| 20 | – | 41 | 37 | 16 | 10 | 21 |
| 25 | – | 40 | 40 | 20 | 11 | 26 |
| 30 | – | 46 | 42 | 23 | 13 | 29 |
| 40 | – | 49 | 46 | 33 | 18 | 34 |
| 50 | – | 49 | 48 | 37 | 22 | 37 |

Fits a baseline needs to reach Forge's count (Forge: 40 at 7 fits, 47 at 12 fits):

| baseline | to reach Forge at 7 fits | to reach Forge at 12 fits | count at 50 fits |
|---|---|---|---|
| stepwise | 20 fits (2.9x) | 31 fits (2.6x) | 49/60 |
| hill-climb from null | 22 fits (3.1x) | 42 fits (3.5x) | 48/60 |
| random local search | not within 50 fits | not within 50 fits | 37/60 |
| random | not within 50 fits | not within 50 fits | 22/60 |
| TPE | not within 50 fits | not within 50 fits | 37/60 |

### Test networks (10 networks, 50 runs per method)

![anytime, real](figures/anytime_real.png)

Runs whose reported model at b fits is adequate under S_eval-L (both seed blocks). Every model is evaluated.

| fits | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| 1 | 19/50 | 0/50 | 0/50 | 5/50 | 2/50 | 0/50 |
| 2 | 20/50 | 0/50 | 0/50 | 6/50 | 4/50 | 3/50 |
| 3 | 20/50 | 2/50 | 0/50 | 9/50 | 6/50 | 5/50 |
| 5 | 19/50 | 3/50 | 3/50 | 9/50 | 8/50 | 6/50 |
| 7 | 19/50 | 3/50 | 4/50 | 11/50 | 9/50 | 10/50 |
| 10 | 20/50 | 6/50 | 3/50 | 12/50 | 11/50 | 13/50 |
| 12 | 21/50 | 8/50 | 3/50 | 13/50 | 11/50 | 15/50 |
| 15 | – | 8/50 | 4/50 | 13/50 | 15/50 | 15/50 |
| 20 | – | 9/50 | 7/50 | 14/50 | 16/50 | 15/50 |
| 25 | – | 10/50 | 12/50 | 15/50 | 16/50 | 17/50 |
| 30 | – | 10/50 | 13/50 | 14/50 | 17/50 | 21/50 |
| 40 | – | 10/50 | 15/50 | 17/50 | 18/50 | 22/50 |
| 50 | – | 10/50 | 17/50 | 21/50 | 18/50 | 21/50 |

Fits a baseline needs to reach Forge's number of adequate runs (Forge: 19/50 at 7 fits, 21/50 at 12 fits):

| baseline | to reach Forge at 7 fits | to reach Forge at 12 fits | adequate at 50 fits | usable at 50 fits |
|---|---|---|---|---|
| stepwise | not within 50 fits | not within 50 fits | 10/50 | 45/50 |
| hill-climb from null | not within 50 fits | not within 50 fits | 17/50 | 46/50 |
| random local search | 45 fits (6.4x) | 50 fits (4.2x) | 21/50 | 44/50 |
| random | 41 fits (5.9x) | not within 50 fits | 18/50 | 41/50 |
| TPE | 29 fits (4.1x) | 29 fits (2.4x) | 21/50 | 44/50 |

Forge: usable 47/50 at 7 fits, 45/50 at 12 fits.

### Development networks (4 networks, 20 runs per method; used for tuning)

![anytime, real](figures/anytime_real_dev.png)

Runs whose reported model at b fits is adequate under S_eval-L (both seed blocks). Every model is evaluated.

| fits | Forge | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|
| 1 | 10/20 | 5/20 | 5/20 | 6/20 | 6/20 | 5/20 |
| 2 | 10/20 | 6/20 | 6/20 | 7/20 | 10/20 | 6/20 |
| 3 | 11/20 | 8/20 | 8/20 | 10/20 | 10/20 | 6/20 |
| 5 | 14/20 | 7/20 | 7/20 | 11/20 | 13/20 | 12/20 |
| 7 | 15/20 | 7/20 | 9/20 | 12/20 | 15/20 | 12/20 |
| 10 | 12/20 | 9/20 | 9/20 | 13/20 | 17/20 | 13/20 |
| 12 | 14/20 | 10/20 | 11/20 | 16/20 | 17/20 | 14/20 |
| 15 | – | 10/20 | 12/20 | 16/20 | 17/20 | 14/20 |
| 20 | – | 10/20 | 14/20 | 16/20 | 18/20 | 17/20 |
| 25 | – | 10/20 | 15/20 | 16/20 | 18/20 | 16/20 |
| 30 | – | 10/20 | 15/20 | 17/20 | 18/20 | 16/20 |
| 40 | – | 10/20 | 16/20 | 18/20 | 17/20 | 18/20 |
| 50 | – | 14/20 | 16/20 | 19/20 | 17/20 | 20/20 |

Fits a baseline needs to reach Forge's number of adequate runs (Forge: 15/20 at 7 fits, 14/20 at 12 fits):

| baseline | to reach Forge at 7 fits | to reach Forge at 12 fits | adequate at 50 fits | usable at 50 fits |
|---|---|---|---|---|
| stepwise | not within 50 fits | 50 fits (4.2x) | 14/20 | 20/20 |
| hill-climb from null | 23 fits (3.3x) | 19 fits (1.6x) | 16/20 | 20/20 |
| random local search | 12 fits (1.7x) | 11 fits (0.9x) | 19/20 | 20/20 |
| random | 7 fits (1.0x) | 6 fits (0.5x) | 17/20 | 18/20 |
| TPE | 13 fits (1.9x) | 12 fits (1.0x) | 20/20 | 20/20 |

Forge: usable 18/20 at 7 fits, 17/20 at 12 fits.

### What Forge's fits 2 to 12 add on the real networks

Added after the curves were seen (2026-11-16 21:25; not in the 18:25 specification). For every Forge run: the S_eval-L verdict of the reported model after 1 fit (the first Stage I candidate; "none" = that fit failed, so no model could be reported) and after 12 fits, and, where both are adequate and the model changed, the change in search-time BIC.

| networks | runs | adequate after 1 fit | adequate after 12 | not adequate after 1 → adequate after 12 | adequate after 1 → not adequate after 12 | no usable model after 1 → usable, not adequate after 12 | adequate at both and model changed | of these, BIC lower at 12 | median BIC change |
|---|---|---|---|---|---|---|---|---|---|
| test (10) | 50 | 19 | 21 | 2 | 0 | 17 | 18 | 18 | -17.6 |
| development (4) | 20 | 10 | 14 | 4 | 0 | 1 | 10 | 10 | -10.8 |

## 3. Time and cost

From the existing search records. Seconds per fit = the estimation time recorded for each model fitted during search (SA estimation, density check and GOF simulation; a fit served from the cache counts with the time of its original estimation). One fit runs on one core. Searches on the four development networks ran on the laptop, all others on CARC, so times are comparable between methods on one network but not between those two groups of networks. A fit that hits the time limit counts with the limit.

### Mean seconds per fit, by method and network

| network | where | Forge | stepwise | hill-climb from null | random local search | random | TPE | LLM start + random edits |
|---|---|---|---|---|---|---|---|---|
| glasgow_s50 | laptop | 6 (n = 75) | 5 (n = 250) | 8 (n = 250) | 6 (n = 250) | 8 (n = 250) | 8 (n = 250) | 7 (n = 75) |
| krackhardt | laptop | 7 (n = 74) | 4 (n = 250) | 6 (n = 250) | 8 (n = 250) | 6 (n = 250) | 7 (n = 250) | 9 (n = 75) |
| florentine | laptop | 2 (n = 60) | 2 (n = 250) | 2 (n = 250) | 2 (n = 250) | 2 (n = 250) | 2 (n = 250) | not run |
| kapferer | laptop | 8 (n = 60) | 5 (n = 110) | 6 (n = 157) | 7 (n = 197) | 7 (n = 250) | 7 (n = 250) | not run |
| lazega_partners | CARC | 5 (n = 60) | 5 (n = 250) | 6 (n = 250) | 7 (n = 250) | 6 (n = 250) | 6 (n = 250) | 5 (n = 60) |
| lazega | CARC | 13 (n = 60) | 8 (n = 250) | 19 (n = 250) | 26 (n = 250) | 18 (n = 250) | 22 (n = 250) | 14 (n = 60) |
| noordin_top | CARC | 7 (n = 56) | 4 (n = 250) | 7 (n = 250) | 7 (n = 250) | 7 (n = 250) | 8 (n = 250) | 7 (n = 60) |
| manufacturing_emails | CARC | 108 (n = 60) | 126 (n = 210) | 121 (n = 250) | 136 (n = 240) | 171 (n = 250) | 162 (n = 250) | 95 (n = 60) |
| enron_emails | CARC | 63 (n = 60) | 98 (n = 250) | 95 (n = 250) | 105 (n = 250) | 181 (n = 250) | 145 (n = 250) | 53 (n = 60) |
| faux_mesa | CARC | 7 (n = 60) | 12 (n = 250) | 13 (n = 250) | 19 (n = 250) | 20 (n = 250) | 21 (n = 250) | 9 (n = 60) |
| faux_dixon | CARC | 48 (n = 60) | 54 (n = 250) | 67 (n = 250) | 72 (n = 250) | 144 (n = 250) | 136 (n = 250) | 65 (n = 60) |
| faux_magnolia | CARC | 158 (n = 58) | 152 (n = 230) | 90 (n = 250) | 131 (n = 250) | 134 (n = 250) | 123 (n = 250) | 95 (n = 60) |
| faux_desert | CARC | 11 (n = 58) | 12 (n = 250) | 18 (n = 250) | 31 (n = 250) | 31 (n = 250) | 31 (n = 250) | 13 (n = 60) |
| uk_faculty | CARC | 26 (n = 60) | 20 (n = 250) | 27 (n = 250) | 28 (n = 250) | 34 (n = 250) | 30 (n = 250) | 27 (n = 60) |
| caltech_36 | CARC | 1179 (n = 21) | not run | not run | not run | 2297 (n = 21) | 2380 (n = 21) | not run |
| email_eu_core | CARC | 2602 (n = 21) | not run | not run | not run | 5113 (n = 21) | 7424 (n = 21) | not run |
| college_msg | CARC | 2836 (n = 21) | not run | not run | not run | 4125 (n = 21) | 7628 (n = 21) | not run |
| bitcoin_alpha | CARC | 4443 (n = 21) | not run | not run | not run | 7285 (n = 21) | 7854 (n = 21) | not run |
| twitch_ru | CARC | 5857 (n = 21) | not run | not run | not run | 5918 (n = 21) | 5008 (n = 21) | not run |

### Forge: LLM calls, waiting time and cost per run

Per run (mean over the repetitions): fits, LLM calls, seconds spent waiting for the LLM (sum over the calls), LLM cost as charged, seconds spent fitting, and the share of the run's time that is LLM waiting. Runs on the development networks glasgow_s50 and krackhardt had a budget of 15 fits; all others 12 (7 on the large networks).

| network | runs | fits | LLM calls | LLM seconds | LLM cost (USD) | fit seconds | total seconds | LLM share of time |
|---|---|---|---|---|---|---|---|---|
| glasgow_s50 | 5 | 15.0 | 14.6 | 124 | 0.176 | 83 | 208 | 60% |
| krackhardt | 5 | 14.8 | 14.2 | 127 | 0.166 | 107 | 234 | 54% |
| florentine | 5 | 12.0 | 11.0 | 82 | 0.115 | 21 | 103 | 80% |
| kapferer | 5 | 12.0 | 11.6 | 84 | 0.122 | 92 | 176 | 48% |
| lazega_partners | 5 | 12.0 | 10.2 | 81 | 0.120 | 62 | 143 | 57% |
| lazega | 5 | 12.0 | 10.8 | 217 | 0.158 | 162 | 379 | 57% |
| noordin_top | 5 | 11.2 | 10.2 | 88 | 0.141 | 83 | 171 | 52% |
| manufacturing_emails | 5 | 12.0 | 9.0 | 70 | 0.104 | 1293 | 1364 | 5% |
| enron_emails | 5 | 12.0 | 9.2 | 147 | 0.104 | 754 | 900 | 16% |
| faux_mesa | 5 | 12.0 | 10.6 | 83 | 0.113 | 81 | 163 | 51% |
| faux_dixon | 5 | 12.0 | 9.8 | 216 | 0.122 | 575 | 791 | 27% |
| faux_magnolia | 5 | 11.6 | 10.4 | 84 | 0.133 | 1831 | 1915 | 4% |
| faux_desert | 5 | 11.6 | 11.6 | 118 | 0.140 | 127 | 245 | 48% |
| uk_faculty | 5 | 12.0 | 10.6 | 216 | 0.119 | 310 | 527 | 41% |
| caltech_36 | 3 | 7.0 | 4.0 | 44 | 0.182 | 8250 | 8294 | 1% |
| email_eu_core | 3 | 7.0 | 5.3 | 48 | 0.141 | 18214 | 18262 | 0% |
| college_msg | 3 | 7.0 | 5.7 | 51 | 0.111 | 19850 | 19901 | 0% |
| bitcoin_alpha | 3 | 7.0 | 4.7 | 44 | 0.102 | 31101 | 31145 | 0% |
| twitch_ru | 3 | 7.0 | 4.0 | 45 | 0.109 | 40997 | 41042 | 0% |
| **10 test networks, mean per run** | 50 | 11.8 | 10.2 | 132 | 0.125 | 528 | 660 | 20% |
| **4 development networks, mean per run** | 20 | 13.4 | 12.8 | 105 | 0.145 | 76 | 180 | 58% |
| **5 large networks, mean per run** | 15 | 7.0 | 4.7 | 46 | 0.129 | 23682 | 23729 | 0% |

All 85 Forge runs on real networks: LLM cost 11.10 USD in total (sum of the per-call charges; the run summaries give 11.10), median 0.124, maximum 0.201 USD per run; 9.9 LLM calls per run on average.

### Time per run: Forge with 12 fits against a baseline with 12, 25 and 50 fits (small networks)

Mean seconds per run: Forge = fitting + LLM waiting, whole run; baseline = fitting time of its first b fits (a baseline has no LLM time; the time of its own proposal step is negligible). In brackets: baseline time divided by Forge's time on that network.

| network | Forge (fit + LLM) | stepwise, 12 | stepwise, 25 | stepwise, 50 | hill-climb from null, 12 | hill-climb from null, 25 | hill-climb from null, 50 | TPE, 12 | TPE, 25 | TPE, 50 |
|---|---|---|---|---|---|---|---|---|---|---|
| glasgow_s50 | 208 | 53 (0.3x) | 108 (0.5x) | 261 (1.3x) | 56 (0.3x) | 136 (0.7x) | 378 (1.8x) | 110 (0.5x) | 195 (0.9x) | 408 (2.0x) |
| krackhardt | 234 | 38 (0.2x) | 79 (0.3x) | 196 (0.8x) | 49 (0.2x) | 120 (0.5x) | 303 (1.3x) | 70 (0.3x) | 160 (0.7x) | 343 (1.5x) |
| florentine | 103 | 21 (0.2x) | 46 (0.4x) | 92 (0.9x) | 20 (0.2x) | 45 (0.4x) | 93 (0.9x) | 32 (0.3x) | 62 (0.6x) | 115 (1.1x) |
| kapferer | 176 | 53 (0.3x) | 106 (0.6x) | 106 (0.6x) | 68 (0.4x) | 140 (0.8x) | 183 (1.0x) | 89 (0.5x) | 174 (1.0x) | 328 (1.9x) |
| lazega_partners | 143 | 47 (0.3x) | 94 (0.7x) | 264 (1.8x) | 56 (0.4x) | 133 (0.9x) | 310 (2.2x) | 72 (0.5x) | 155 (1.1x) | 322 (2.3x) |
| lazega | 379 | 62 (0.2x) | 170 (0.4x) | 421 (1.1x) | 121 (0.3x) | 316 (0.8x) | 968 (2.6x) | 165 (0.4x) | 487 (1.3x) | 1114 (2.9x) |
| noordin_top | 171 | 41 (0.2x) | 100 (0.6x) | 187 (1.1x) | 42 (0.2x) | 125 (0.7x) | 350 (2.0x) | 72 (0.4x) | 181 (1.1x) | 410 (2.4x) |
| manufacturing_emails | 1364 | 888 (0.7x) | 1979 (1.5x) | 5286 (3.9x) | 745 (0.5x) | 2418 (1.8x) | 6034 (4.4x) | 2277 (1.7x) | 5026 (3.7x) | 8092 (5.9x) |
| enron_emails | 900 | 423 (0.5x) | 948 (1.1x) | 4894 (5.4x) | 679 (0.8x) | 1866 (2.1x) | 4741 (5.3x) | 2236 (2.5x) | 4331 (4.8x) | 7237 (8.0x) |
| faux_mesa | 163 | 70 (0.4x) | 152 (0.9x) | 608 (3.7x) | 65 (0.4x) | 268 (1.6x) | 631 (3.9x) | 191 (1.2x) | 437 (2.7x) | 1063 (6.5x) |
| faux_dixon | 791 | 256 (0.3x) | 1218 (1.5x) | 2704 (3.4x) | 355 (0.4x) | 1243 (1.6x) | 3349 (4.2x) | 1861 (2.4x) | 3445 (4.4x) | 6820 (8.6x) |
| faux_magnolia | 1915 | 275 (0.1x) | 946 (0.5x) | 6970 (3.6x) | 882 (0.5x) | 2215 (1.2x) | 4508 (2.4x) | 1625 (0.8x) | 3143 (1.6x) | 6138 (3.2x) |
| faux_desert | 245 | 123 (0.5x) | 274 (1.1x) | 591 (2.4x) | 130 (0.5x) | 336 (1.4x) | 906 (3.7x) | 327 (1.3x) | 686 (2.8x) | 1550 (6.3x) |
| uk_faculty | 527 | 122 (0.2x) | 276 (0.5x) | 1011 (1.9x) | 218 (0.4x) | 545 (1.0x) | 1362 (2.6x) | 369 (0.7x) | 795 (1.5x) | 1518 (2.9x) |
| **median ratio over the 14 networks** | 1 | **0.3x** | **0.6x** | **1.9x** | **0.4x** | **1.0x** | **2.5x** | **0.6x** | **1.4x** | **2.9x** |

### Synthetic test set (120 nodes, neu, 60 networks; all on CARC): time per run

Forge, mean per run: 11.6 fits, 60 s fitting (5.2 s per fit), 11.2 LLM calls, 205 s waiting for the LLM, 265 s in total (77% LLM), LLM cost 0.113 USD (6.80 USD for the 60 runs).

| baseline | seconds per fit | time for 12 fits | 25 fits | 50 fits | fits to reach Forge's exact recovery at 12 fits | time for that many fits | relative to Forge's run |
|---|---|---|---|---|---|---|---|
| stepwise | 4.7 | 46 s | 100 s | 129 s | 31 | 112 s | 0.42x |
| hill-climb from null | 5.1 | 53 s | 114 s | 164 s | 42 | 153 s | 0.57x |
| random local search | 5.6 | 73 s | 144 s | 237 s | not within 50 fits | – | – |
| random | 6.1 | 72 s | 149 s | 306 s | not within 50 fits | – | – |
| TPE | 5.6 | 68 s | 140 s | 278 s | not within 50 fits | – | – |


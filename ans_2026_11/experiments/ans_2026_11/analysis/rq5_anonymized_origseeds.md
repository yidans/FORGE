# RQ5: Forge on anonymized inputs (five RQ4 networks), second set: seeds of the original networks

**Second set (PROTOCOL change log 2026-11-16).** Same anonymized inputs as the first set (`analysis/rq5_anonymized.md`), but every search-time fit used the seeds that the same specification gets on the original network (`code/run_search_seedalias.py`; no frozen file changed). These runs therefore differ from the original Forge runs in the input only. Sections (a) to (c) are computed as for the first set; section (d) checks the seeds; section (e) puts the two sets side by side. Both sets are kept.

Frozen Forge (same prompts, model and pipeline) was run on copies of the five networks in which the data set name, the description, the attribute names and the category labels were replaced by neutral ones (`code/make_anon.py`, PROTOCOL change log 2026-11-15). Node and edge counts and all statistics are the same. The reported models were put back on the original attribute names and evaluated on the original network under S_eval-L, like every other method. Description only: five networks, five repetitions each.

Runs found: lazega_partners 5/5, faux_mesa 5/5, faux_magnolia 5/5, faux_dixon 5/5, faux_desert 5/5.

## (a) Mechanism overlap with the published / generating model

Same definitions as `analysis/rq4_mechanisms.md`. Level 1 = term family + attribute (primary); level 2 = coarser grouping.

### lazega_partners

Reference, level 1 (3): gwesp, nodematch:Office, nodematch:Practice.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 4.0 | 0.75 | 1.00 | 0.75 | 0/5 | 0.75 | 1.00 | 0.75 | 0/5 |
| Forge | 7 | 5/5 | 4.0 | 0.65 | 0.87 | 0.61 | 0/5 | 0.75 | 1.00 | 0.75 | 0/5 |
| Forge | 12 | 5/5 | 4.0 | 0.65 | 0.87 | 0.61 | 0/5 | 0.75 | 1.00 | 0.75 | 0/5 |
| Forge, anonymized input, seeds of the original network, first Stage I candidate (before any fit) | 1 | – | 4.4 | 0.68 | 1.00 | 0.69 | 0/5 | 0.75 | 1.00 | 0.75 | 0/5 |
| Forge, anonymized input, seeds of the original network | 7 | 5/5 | 3.2 | 0.81 | 0.87 | 0.75 | 2/5 | 0.94 | 1.00 | 0.95 | 4/5 |
| Forge, anonymized input, seeds of the original network | 12 | 5/5 | 3.8 | 0.63 | 0.80 | 0.56 | 0/5 | 0.79 | 1.00 | 0.80 | 1/5 |
| stepwise | 7 | 5/5 | 1.0 | 0.60 | 0.20 | 0.20 | 0/5 | 0.80 | 0.27 | 0.27 | 0/5 |
| stepwise | 12 | 5/5 | 1.0 | 1.00 | 0.33 | 0.33 | 0/5 | 1.00 | 0.33 | 0.33 | 0/5 |
| hill-climb from null | 7 | 4/5 | 1.8 | 0.33 | 0.20 | 0.17 | 0/5 | 0.44 | 0.27 | 0.21 | 0/5 |
| hill-climb from null | 12 | 4/5 | 2.0 | 0.40 | 0.27 | 0.25 | 0/5 | 0.50 | 0.33 | 0.29 | 0/5 |
| random local search | 7 | 5/5 | 4.6 | 0.30 | 0.47 | 0.23 | 0/5 | 0.33 | 0.47 | 0.25 | 0/5 |
| random local search | 12 | 5/5 | 4.8 | 0.42 | 0.67 | 0.35 | 0/5 | 0.43 | 0.67 | 0.36 | 0/5 |
| random | 7 | 5/5 | 4.2 | 0.29 | 0.40 | 0.20 | 0/5 | 0.30 | 0.40 | 0.21 | 0/5 |
| random | 12 | 5/5 | 4.4 | 0.32 | 0.47 | 0.24 | 0/5 | 0.36 | 0.53 | 0.27 | 0/5 |
| TPE | 7 | 5/5 | 4.4 | 0.41 | 0.60 | 0.35 | 0/5 | 0.43 | 0.60 | 0.35 | 0/5 |
| TPE | 12 | 4/5 | 4.2 | 0.48 | 0.67 | 0.43 | 0/5 | 0.50 | 0.67 | 0.43 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodefactor:Office ×5 (not in reference); nodematch:Office ×5; nodematch:Practice ×3; nodemix:Practice ×2 (not in reference). Reference mechanisms never reported: none.

Forge, anonymized input, seeds of the original network, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodematch:Office ×5; nodefactor:Office ×3 (not in reference); nodemix:Practice ×3 (not in reference); nodematch:Practice ×2; nodecov:Age ×1 (not in reference). Reference mechanisms never reported: none.

### faux_mesa

Reference, level 1 (9): gwdegree, gwdsp, gwesp, nodefactor:Grade, nodefactor:Race, nodefactor:Sex, nodematch:Grade, nodematch:Race, nodematch:Sex.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 4.2 | 0.95 | 0.44 | 0.44 | 0/5 | 1.00 | 0.47 | 0.47 | 0/5 |
| Forge | 7 | 5/5 | 3.0 | 1.00 | 0.33 | 0.33 | 0/5 | 1.00 | 0.33 | 0.33 | 0/5 |
| Forge | 12 | 5/5 | 3.0 | 1.00 | 0.33 | 0.33 | 0/5 | 1.00 | 0.33 | 0.33 | 0/5 |
| Forge, anonymized input, seeds of the original network, first Stage I candidate (before any fit) | 1 | – | 3.6 | 0.89 | 0.36 | 0.34 | 0/5 | 1.00 | 0.38 | 0.38 | 0/5 |
| Forge, anonymized input, seeds of the original network | 7 | 5/5 | 3.0 | 1.00 | 0.33 | 0.33 | 0/5 | 1.00 | 0.33 | 0.33 | 0/5 |
| Forge, anonymized input, seeds of the original network | 12 | 5/5 | 3.0 | 1.00 | 0.33 | 0.33 | 0/5 | 1.00 | 0.33 | 0.33 | 0/5 |
| stepwise | 7 | 5/5 | 1.0 | 1.00 | 0.11 | 0.11 | 0/5 | 1.00 | 0.11 | 0.11 | 0/5 |
| stepwise | 12 | 5/5 | 1.0 | 1.00 | 0.11 | 0.11 | 0/5 | 1.00 | 0.11 | 0.11 | 0/5 |
| hill-climb from null | 7 | 5/5 | 2.0 | 0.80 | 0.18 | 0.17 | 0/5 | 1.00 | 0.22 | 0.22 | 0/5 |
| hill-climb from null | 12 | 5/5 | 2.4 | 0.83 | 0.22 | 0.21 | 0/5 | 1.00 | 0.27 | 0.27 | 0/5 |
| random local search | 7 | 4/5 | 4.0 | 0.80 | 0.36 | 0.32 | 0/5 | 1.00 | 0.42 | 0.42 | 0/5 |
| random local search | 12 | 5/5 | 4.6 | 0.78 | 0.40 | 0.36 | 0/5 | 1.00 | 0.47 | 0.47 | 0/5 |
| random | 7 | 4/5 | 3.2 | 0.62 | 0.22 | 0.21 | 0/5 | 1.00 | 0.31 | 0.31 | 0/5 |
| random | 12 | 4/5 | 4.0 | 0.90 | 0.40 | 0.38 | 0/5 | 1.00 | 0.42 | 0.42 | 0/5 |
| TPE | 7 | 4/5 | 5.4 | 0.74 | 0.44 | 0.40 | 0/5 | 1.00 | 0.56 | 0.56 | 0/5 |
| TPE | 12 | 5/5 | 5.2 | 0.65 | 0.38 | 0.32 | 0/5 | 1.00 | 0.51 | 0.51 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodematch:Grade ×5; nodematch:Sex ×5. Reference mechanisms never reported: gwdegree, gwdsp, nodefactor:Grade, nodefactor:Race, nodefactor:Sex, nodematch:Race.

Forge, anonymized input, seeds of the original network, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodematch:Grade ×5; nodematch:Sex ×5. Reference mechanisms never reported: gwdegree, gwdsp, nodefactor:Grade, nodefactor:Race, nodefactor:Sex, nodematch:Race.

### faux_magnolia

Reference, level 1 (5): absdiff:Grade, gwesp, nodematch:Grade, nodematch:Race, nodematch:Sex.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 5.4 | 0.81 | 0.88 | 0.73 | 0/5 | 0.80 | 1.00 | 0.80 | 0/5 |
| Forge | 7 | 3/5 | 5.4 | 0.78 | 0.84 | 0.68 | 0/5 | 0.76 | 0.95 | 0.73 | 0/5 |
| Forge | 12 | 0/5 | 5.6 | 0.75 | 0.84 | 0.66 | 0/5 | 0.79 | 0.95 | 0.76 | 0/5 |
| Forge, anonymized input, seeds of the original network, first Stage I candidate (before any fit) | 1 | – | 4.8 | 0.75 | 0.72 | 0.59 | 0/5 | 0.78 | 0.90 | 0.72 | 0/5 |
| Forge, anonymized input, seeds of the original network | 7 | 2/5 | 5.8 | 0.66 | 0.76 | 0.54 | 0/5 | 0.73 | 0.95 | 0.71 | 0/5 |
| Forge, anonymized input, seeds of the original network | 12 | 4/5 | 5.8 | 0.66 | 0.76 | 0.54 | 0/5 | 0.68 | 0.95 | 0.65 | 0/5 |
| stepwise | 7 | 5/5 | 1.0 | 1.00 | 0.20 | 0.20 | 0/5 | 1.00 | 0.25 | 0.25 | 0/5 |
| stepwise | 12 | 3/5 | 1.0 | 1.00 | 0.20 | 0.20 | 0/5 | 1.00 | 0.25 | 0.25 | 0/5 |
| hill-climb from null | 7 | 5/5 | 1.4 | 0.71 | 0.20 | 0.20 | 0/5 | 1.00 | 0.35 | 0.35 | 0/5 |
| hill-climb from null | 12 | 5/5 | 1.6 | 0.88 | 0.28 | 0.28 | 0/5 | 1.00 | 0.40 | 0.40 | 0/5 |
| random local search | 7 | 3/5 | 2.6 | 0.46 | 0.24 | 0.19 | 0/5 | 0.58 | 0.35 | 0.29 | 0/5 |
| random local search | 12 | 2/5 | 2.6 | 0.46 | 0.24 | 0.18 | 0/5 | 0.46 | 0.30 | 0.21 | 0/5 |
| random | 7 | 3/5 | 3.2 | 0.56 | 0.36 | 0.28 | 0/5 | 0.56 | 0.45 | 0.34 | 0/5 |
| random | 12 | 3/5 | 3.4 | 0.65 | 0.44 | 0.36 | 0/5 | 0.65 | 0.55 | 0.44 | 0/5 |
| TPE | 7 | 4/5 | 3.2 | 0.44 | 0.28 | 0.20 | 0/5 | 0.47 | 0.35 | 0.25 | 0/5 |
| TPE | 12 | 5/5 | 3.4 | 0.41 | 0.28 | 0.21 | 0/5 | 0.53 | 0.40 | 0.30 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodematch:Race ×5; gwdegree ×4 (not in reference); nodematch:Grade ×4; nodematch:Sex ×4; absdiff:Grade ×3; isolates ×2 (not in reference); twopath ×1 (not in reference). Reference mechanisms never reported: none.

Forge, anonymized input, seeds of the original network, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodematch:Sex ×5; gwdegree ×4 (not in reference); gwdsp ×4 (not in reference); nodematch:Grade ×4; nodematch:Race ×4; isolates ×2 (not in reference); absdiff:Grade ×1. Reference mechanisms never reported: none.

### faux_dixon

Reference, level 1 (11): absdiff:grade, gwesp, idegree, mutual, nodefactor:grade, nodefactor:race, nodefactor:sex, nodematch:grade, nodematch:race, nodematch:sex, odegree.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 5.4 | 0.81 | 0.40 | 0.37 | 0/5 | 1.00 | 0.53 | 0.53 | 0/5 |
| Forge | 7 | 5/5 | 4.2 | 0.90 | 0.35 | 0.33 | 0/5 | 0.95 | 0.44 | 0.44 | 0/5 |
| Forge | 12 | 5/5 | 4.4 | 0.86 | 0.35 | 0.33 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |
| Forge, anonymized input, seeds of the original network, first Stage I candidate (before any fit) | 1 | – | 5.8 | 0.69 | 0.36 | 0.31 | 0/5 | 1.00 | 0.56 | 0.56 | 0/5 |
| Forge, anonymized input, seeds of the original network | 7 | 1/5 | 5.8 | 0.69 | 0.36 | 0.31 | 0/5 | 1.00 | 0.56 | 0.56 | 0/5 |
| Forge, anonymized input, seeds of the original network | 12 | 1/5 | 5.8 | 0.69 | 0.36 | 0.31 | 0/5 | 1.00 | 0.56 | 0.56 | 0/5 |
| stepwise | 7 | 5/5 | 1.0 | 0.80 | 0.07 | 0.07 | 0/5 | 1.00 | 0.11 | 0.11 | 0/5 |
| stepwise | 12 | 5/5 | 1.0 | 0.80 | 0.07 | 0.07 | 0/5 | 1.00 | 0.11 | 0.11 | 0/5 |
| hill-climb from null | 7 | 5/5 | 1.8 | 0.78 | 0.13 | 0.12 | 0/5 | 0.89 | 0.18 | 0.17 | 0/5 |
| hill-climb from null | 12 | 5/5 | 2.4 | 0.58 | 0.13 | 0.12 | 0/5 | 0.92 | 0.24 | 0.24 | 0/5 |
| random local search | 7 | 5/5 | 1.4 | 0.57 | 0.07 | 0.07 | 0/5 | 1.00 | 0.16 | 0.16 | 0/5 |
| random local search | 12 | 5/5 | 2.4 | 0.92 | 0.20 | 0.20 | 0/5 | 1.00 | 0.24 | 0.24 | 0/5 |
| random | 7 | 4/5 | 3.5 | 0.57 | 0.15 | 0.13 | 0/5 | 0.93 | 0.29 | 0.28 | 0/5 |
| random | 12 | 5/5 | 3.2 | 0.56 | 0.16 | 0.14 | 0/5 | 0.94 | 0.33 | 0.32 | 0/5 |
| TPE | 7 | 3/5 | 1.3 | 0.50 | 0.04 | 0.03 | 0/5 | 1.00 | 0.09 | 0.09 | 0/5 |
| TPE | 12 | 4/5 | 2.5 | 0.50 | 0.09 | 0.08 | 0/5 | 1.00 | 0.18 | 0.18 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): mutual ×5; gwesp ×4; nodematch:race ×4; nodematch:grade ×3; gwodegree ×2 (not in reference); absdiff:grade ×1; isolates ×1 (not in reference); nodematch:sex ×1; odegree ×1. Reference mechanisms never reported: idegree, nodefactor:grade, nodefactor:race, nodefactor:sex.

Forge, anonymized input, seeds of the original network, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; gwodegree ×5 (not in reference); mutual ×5; nodematch:race ×5; gwidegree ×4 (not in reference); nodematch:grade ×4; absdiff:grade ×1. Reference mechanisms never reported: idegree, nodefactor:grade, nodefactor:race, nodefactor:sex, nodematch:sex, odegree.

### faux_desert

Reference, level 1 (11): absdiff:grade, gwesp, idegree, mutual, nodefactor:grade, nodefactor:race, nodefactor:sex, nodematch:grade, nodematch:race, nodematch:sex, odegree.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 4.8 | 0.83 | 0.36 | 0.34 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |
| Forge | 7 | 4/5 | 5.2 | 0.69 | 0.33 | 0.29 | 0/5 | 0.96 | 0.49 | 0.48 | 0/5 |
| Forge | 12 | 5/5 | 5.2 | 0.81 | 0.38 | 0.36 | 0/5 | 0.96 | 0.51 | 0.50 | 0/5 |
| Forge, anonymized input, seeds of the original network, first Stage I candidate (before any fit) | 1 | – | 4.0 | 0.75 | 0.27 | 0.25 | 0/5 | 1.00 | 0.42 | 0.42 | 0/5 |
| Forge, anonymized input, seeds of the original network | 7 | 5/5 | 4.8 | 0.67 | 0.29 | 0.26 | 0/5 | 1.00 | 0.44 | 0.44 | 0/5 |
| Forge, anonymized input, seeds of the original network | 12 | 5/5 | 4.2 | 0.76 | 0.29 | 0.27 | 0/5 | 0.95 | 0.44 | 0.44 | 0/5 |
| stepwise | 7 | 5/5 | 1.0 | 0.80 | 0.07 | 0.07 | 0/5 | 0.80 | 0.09 | 0.09 | 0/5 |
| stepwise | 12 | 5/5 | 1.0 | 0.60 | 0.05 | 0.05 | 0/5 | 0.80 | 0.09 | 0.09 | 0/5 |
| hill-climb from null | 7 | 5/5 | 2.0 | 0.70 | 0.13 | 0.12 | 0/5 | 0.80 | 0.18 | 0.17 | 0/5 |
| hill-climb from null | 12 | 5/5 | 2.6 | 0.69 | 0.16 | 0.15 | 0/5 | 0.85 | 0.24 | 0.24 | 0/5 |
| random local search | 7 | 4/5 | 4.6 | 0.70 | 0.29 | 0.26 | 0/5 | 0.84 | 0.36 | 0.34 | 0/5 |
| random local search | 12 | 5/5 | 4.8 | 0.62 | 0.27 | 0.23 | 0/5 | 0.85 | 0.38 | 0.36 | 0/5 |
| random | 7 | 4/5 | 3.4 | 0.65 | 0.20 | 0.17 | 0/5 | 0.85 | 0.24 | 0.23 | 0/5 |
| random | 12 | 4/5 | 4.4 | 0.64 | 0.25 | 0.22 | 0/5 | 0.89 | 0.36 | 0.34 | 0/5 |
| TPE | 7 | 2/5 | 4.0 | 0.60 | 0.22 | 0.19 | 0/5 | 0.78 | 0.31 | 0.28 | 0/5 |
| TPE | 12 | 3/5 | 4.2 | 0.57 | 0.22 | 0.19 | 0/5 | 0.79 | 0.33 | 0.31 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; mutual ×5; absdiff:grade ×4; gwodegree ×3 (not in reference); nodematch:grade ×2; nodematch:sex ×2; odegree ×2; gwdsp ×1 (not in reference); gwidegree ×1 (not in reference); nodematch:race ×1. Reference mechanisms never reported: idegree, nodefactor:grade, nodefactor:race, nodefactor:sex.

Forge, anonymized input, seeds of the original network, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; mutual ×5; gwodegree ×4 (not in reference); absdiff:grade ×3; nodematch:grade ×2; gwdsp ×1 (not in reference); odegree ×1. Reference mechanisms never reported: idegree, nodefactor:grade, nodefactor:race, nodefactor:sex, nodematch:race, nodematch:sex.

### Summary: mean Jaccard over the five networks

In brackets: on how many networks anonymized Forge is higher / equal / lower than that method.

**Level 1** (primary)

| b | Forge | Forge, anonymized input, seeds of the original network | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|---|
| first candidate | 0.53 (0 / 0 / 5) | 0.44 | – | – | – | – | – |
| 7 | 0.45 (1 / 1 / 3) | 0.44 | 0.13 (5 / 0 / 0) | 0.16 (5 / 0 / 0) | 0.21 (5 / 0 / 0) | 0.20 (5 / 0 / 0) | 0.24 (4 / 0 / 1) |
| 12 | 0.46 (0 / 1 / 4) | 0.40 | 0.15 (5 / 0 / 0) | 0.20 (5 / 0 / 0) | 0.26 (4 / 0 / 1) | 0.27 (4 / 0 / 1) | 0.25 (5 / 0 / 0) |

**Level 2** (supplement)

| b | Forge | Forge, anonymized input, seeds of the original network | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|---|
| first candidate | 0.61 (1 / 1 / 3) | 0.57 | – | – | – | – | – |
| 7 | 0.55 (2 / 1 / 2) | 0.60 | 0.17 (5 / 0 / 0) | 0.22 (5 / 0 / 0) | 0.29 (4 / 0 / 1) | 0.27 (5 / 0 / 0) | 0.31 (4 / 0 / 1) |
| 12 | 0.57 (2 / 1 / 2) | 0.56 | 0.18 (5 / 0 / 0) | 0.29 (5 / 0 / 0) | 0.33 (4 / 0 / 1) | 0.36 (4 / 0 / 1) | 0.35 (4 / 0 / 1) |

Per network, level 1 Jaccard (original Forge → anonymized Forge; best baseline in brackets):

| network | first candidate | b = 7 | b = 12 |
|---|---|---|---|
| lazega_partners | 0.75 → 0.69 | 0.61 → 0.75 (0.35) | 0.61 → 0.56 (0.43) |
| faux_mesa | 0.44 → 0.34 | 0.33 → 0.33 (0.40) | 0.33 → 0.33 (0.38) |
| faux_magnolia | 0.73 → 0.59 | 0.68 → 0.54 (0.28) | 0.66 → 0.54 (0.36) |
| faux_dixon | 0.37 → 0.31 | 0.33 → 0.31 (0.13) | 0.33 → 0.31 (0.20) |
| faux_desert | 0.34 → 0.25 | 0.29 → 0.26 (0.26) | 0.36 → 0.27 (0.23) |

## (b) Reported models under S_eval-L

Adequate reported models out of 5 (median BIC of the adequate ones; otherwise median max|z| of the usable ones). Mean rank: the 35 runs of the seven methods ranked together under the 6c order (1 = best).

**b = 7**

| network | Forge | Forge, anonymized input, seeds of the original network | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.0 [3.2] | 5/5 · 509.8 [7.8] | 2/5 · 533.9 [25.2] | 2/5 · 534.1 [25.9] | 5/5 · 561.6 [22.6] | 4/5 · 562.4 [24.0] | 5/5 · 533.9 [17.3] |
| faux_mesa | 5/5 · 1764.7 [5.5] | 5/5 · 1764.7 [5.5] | 1/5 · 1993.0 [22.2] | 2/5 · 1771.1 [23.2] | 1/5 (max\|z\| 21.9) [26.8] | 1/5 · 1813.2 [23.0] | 3/5 · 1813.1 [19.8] |
| faux_magnolia | 0/5 (max\|z\| 10.2) [18.2] | 0/5 (max\|z\| 5.8) [18.9] | 0/5 (max\|z\| 14.0) [12.9] | 0/5 (max\|z\| 15.9) [14.8] | 0/5 (max\|z\| 164.8) [22.2] | 0/5 (max\|z\| 20.8) [20.5] | 0/5 (max\|z\| 89.8) [18.5] |
| faux_dixon | 0/5 (max\|z\| 9.3) [8.5] | 0/5 (max\|z\| 6.8) [26.3] | 0/5 (max\|z\| 52.3) [16.4] | 0/5 (max\|z\| 43.1) [16.5] | 0/5 (max\|z\| 43.1) [17.6] | 0/5 (max\|z\| 19.3) [13.4] | 0/5 (max\|z\| 94.7) [27.3] |
| faux_desert | 4/5 · 2635.4 [10.2] | 5/5 · 2634.0 [5.3] | 0/5 (max\|z\| 41.1) [22.4] | 0/5 (max\|z\| 32.8) [20.8] | 2/5 · 2888.8 [18.7] | 2/5 · 2911.3 [21.3] | 1/5 · 2779.3 [27.3] |
| **all five: adequate, mean of mean ranks** | 14/25 [9.1] | 15/25 [12.8] | 3/25 [19.8] | 4/25 [20.2] | 8/25 [21.6] | 7/25 [20.4] | 9/25 [22.0] |

**b = 12**

| network | Forge | Forge, anonymized input, seeds of the original network | stepwise | hill-climb from null | random local search | random | TPE |
|---|---|---|---|---|---|---|---|
| lazega_partners | 5/5 · 502.0 [6.0] | 5/5 · 502.0 [5.0] | 5/5 · 533.9 [20.7] | 2/5 · 531.7 [26.5] | 5/5 · 539.6 [20.4] | 4/5 · 555.8 [25.4] | 4/5 · 529.1 [22.0] |
| faux_mesa | 5/5 · 1764.7 [5.5] | 5/5 · 1764.7 [5.5] | 3/5 · 1993.0 [24.6] | 1/5 · 1785.2 [27.2] | 2/5 · 1799.5 [24.6] | 3/5 · 1817.1 [22.0] | 5/5 · 1814.0 [16.6] |
| faux_magnolia | 0/5 (none eligible) [29.0] | 0/5 (max\|z\| 5.1) [8.0] | 0/5 (max\|z\| 14.0) [19.8] | 0/5 (max\|z\| 15.9) [14.5] | 0/5 (max\|z\| 18.0) [22.0] | 0/5 (max\|z\| 15.9) [19.0] | 0/5 (max\|z\| 14.1) [13.7] |
| faux_dixon | 1/5 · 8463.4 [8.1] | 0/5 (max\|z\| 6.8) [27.3] | 0/5 (max\|z\| 52.3) [20.7] | 0/5 (max\|z\| 29.5) [18.4] | 0/5 (max\|z\| 26.0) [16.5] | 0/5 (max\|z\| 21.3) [14.2] | 0/5 (max\|z\| 40.8) [20.8] |
| faux_desert | 5/5 · 2634.0 [6.3] | 5/5 · 2614.5 [4.7] | 0/5 (max\|z\| 6.9) [28.2] | 0/5 (max\|z\| 6.6) [23.6] | 2/5 · 2888.8 [17.6] | 2/5 · 2911.3 [22.8] | 3/5 · 2734.7 [22.8] |
| **all five: adequate, mean of mean ranks** | 16/25 [11.0] | 15/25 [10.1] | 8/25 [22.8] | 3/25 [22.0] | 9/25 [20.2] | 9/25 [20.7] | 12/25 [19.2] |

## (c) Supplement (added 2026-11-15 after the comparisons were fixed): words in the LLM's answers

Number of logged answers (Stage I and Stage III, all repetitions) on the anonymized network that contain the word. The first list would show that the data set was recognised; the second only that the LLM guessed a setting. Short words (`age`, `race`, `sex`, `law`, `firm`, `grade`, `office`, `mesa`, `desert`) are matched as whole words, the others at the start of a word. Generic uses (for example `partner` for the other end of a tie) can still occur, so the answers themselves were read before any conclusion.

| network (as shown to the LLM) | answers | data set recognised | setting guessed |
|---|---|---|---|
| lazega_partners (network_13635) | 55 | none | partner ×11 |
| faux_mesa (network_56815) | 54 | none | partner ×27 |
| faux_magnolia (network_82085) | 52 | none | partner ×41 |
| faux_dixon (network_60612) | 50 | none | partner ×50 |
| faux_desert (network_64946) | 56 | none | partner ×38 |

## (d) Check: the same specification on the original and on the anonymized network, same seeds

Every specification fitted during search both on the original network (any method) and in these anonymized runs (terms put back). With the same seeds the two results should be the same number for number where the input to the estimator is the same. On Lazega partners the numeric attributes are standardized in the anonymized copy, so models with those terms follow another numerical path and agree only approximately (stated before the runs).

| network | specifications fitted on both sides | q and BIC identical | same verdict (usable and adequate), numbers differ | verdict differs | largest difference in q among those not identical |
|---|---|---|---|---|---|
| lazega_partners | 17 | 14 | 3 | 0 | 0.076 |
| faux_mesa | 22 | 22 | 0 | 0 | – |
| faux_magnolia | 12 | 12 | 0 | 0 | – |
| faux_dixon | 10 | 10 | 0 | 0 | – |
| faux_desert | 18 | 18 | 0 | 0 | – |

## (e) The two anonymized sets side by side

First set: seeds derived from the anonymized network name. Second set: seeds of the original network. Level 1 Jaccard with the reference; reported models usable / adequate under S_eval-L (both seed blocks) out of 5; median max|z| of the usable reported models.

| network | b | original Forge: Jaccard | usable | adequate | max abs z | first set: Jaccard | usable | adequate | max abs z | second set: Jaccard | usable | adequate | max abs z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lazega_partners | first candidate | 0.75 | – | – | – | 0.72 | – | – | – | 0.69 | – | – | – |
| lazega_partners | 7 | 0.61 | 5/5 | 5/5 | 2.4 | 0.53 | 5/5 | 5/5 | 1.9 | 0.75 | 5/5 | 5/5 | 1.9 |
| lazega_partners | 12 | 0.61 | 5/5 | 5/5 | 2.4 | 0.53 | 5/5 | 5/5 | 1.9 | 0.56 | 5/5 | 5/5 | 2.2 |
| faux_mesa | first candidate | 0.44 | – | – | – | 0.34 | – | – | – | 0.34 | – | – | – |
| faux_mesa | 7 | 0.33 | 5/5 | 5/5 | 3.7 | 0.36 | 5/5 | 5/5 | 3.7 | 0.33 | 5/5 | 5/5 | 3.7 |
| faux_mesa | 12 | 0.33 | 5/5 | 5/5 | 3.7 | 0.33 | 5/5 | 5/5 | 3.7 | 0.33 | 5/5 | 5/5 | 3.7 |
| faux_magnolia | first candidate | 0.73 | – | – | – | 0.52 | – | – | – | 0.59 | – | – | – |
| faux_magnolia | 7 | 0.68 | 3/5 | 0/5 | 10.2 | 0.54 | 3/5 | 0/5 | 9.9 | 0.54 | 2/5 | 0/5 | 5.8 |
| faux_magnolia | 12 | 0.66 | 0/5 | 0/5 | – | 0.54 | 3/5 | 0/5 | 7.3 | 0.54 | 4/5 | 0/5 | 5.1 |
| faux_dixon | first candidate | 0.37 | – | – | – | 0.31 | – | – | – | 0.31 | – | – | – |
| faux_dixon | 7 | 0.33 | 5/5 | 0/5 | 9.3 | 0.04 | 5/5 | 0/5 | 105.3 | 0.31 | 1/5 | 0/5 | 6.8 |
| faux_dixon | 12 | 0.33 | 5/5 | 1/5 | 6.8 | 0.09 | 5/5 | 0/5 | 105.1 | 0.31 | 1/5 | 0/5 | 6.8 |
| faux_desert | first candidate | 0.34 | – | – | – | 0.23 | – | – | – | 0.25 | – | – | – |
| faux_desert | 7 | 0.29 | 4/5 | 4/5 | 2.6 | 0.27 | 5/5 | 5/5 | 2.8 | 0.26 | 5/5 | 5/5 | 2.6 |
| faux_desert | 12 | 0.36 | 5/5 | 5/5 | 2.5 | 0.28 | 5/5 | 5/5 | 2.5 | 0.27 | 5/5 | 5/5 | 2.0 |
| **all five (mean Jaccard, totals)** | first candidate | 0.53 | – | – | – | 0.43 | – | – | – | 0.44 | – | – | – |
| **all five (mean Jaccard, totals)** | 7 | 0.45 | 22/25 | 14/25 | – | 0.35 | 23/25 | 15/25 | – | 0.44 | 18/25 | 15/25 | – |
| **all five (mean Jaccard, totals)** | 12 | 0.46 | 20/25 | 16/25 | – | 0.35 | 23/25 | 15/25 | – | 0.40 | 20/25 | 15/25 | – |

Same first Stage I candidate in the two anonymized sets (same repetition, same LLM call seed, same prompt): lazega_partners 4/5, faux_mesa 1/5, faux_magnolia 1/5, faux_dixon 3/5, faux_desert 2/5.



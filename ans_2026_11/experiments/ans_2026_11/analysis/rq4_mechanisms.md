# RQ4: mechanisms of the reported models against the published / generating model (run 2026-11-15)

Description only. Level 1 is the comparison fixed in PROTOCOL 7 (term family + attribute); level 2 is a coarser grouping defined on 2026-11-15. Precision = share of a method's mechanisms that are in the reference; recall = share of the reference's mechanisms that the method has; both pooled over the 5 repetitions. Jaccard = mean over repetitions (a repetition without a reported model counts 0). `edges` is left out on both sides.

## lazega_partners — published model

Reference, level 1 (3): gwesp, nodematch:Office, nodematch:Practice.
Reference, level 2 (3): closure, homophily:Office, homophily:Practice.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 4.0 | 0.75 | 1.00 | 0.75 | 0/5 | 0.75 | 1.00 | 0.75 | 0/5 |
| Forge | 7 | 5/5 | 4.0 | 0.65 | 0.87 | 0.61 | 0/5 | 0.75 | 1.00 | 0.75 | 0/5 |
| Forge | 12 | 5/5 | 4.0 | 0.65 | 0.87 | 0.61 | 0/5 | 0.75 | 1.00 | 0.75 | 0/5 |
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
| LLM start + random edits | 7 | 5/5 | 4.0 | 0.70 | 0.93 | 0.68 | 0/5 | 0.70 | 0.93 | 0.68 | 0/5 |
| LLM start + random edits | 12 | 5/5 | 4.2 | 0.67 | 0.93 | 0.65 | 0/5 | 0.67 | 0.93 | 0.65 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodefactor:Office ×5 (not in reference); nodematch:Office ×5; nodematch:Practice ×3; nodemix:Practice ×2 (not in reference). Reference mechanisms never reported: none.

## faux_mesa — generating model, 10 terms (above the cap of 8)

Reference, level 1 (9): gwdegree, gwdsp, gwesp, nodefactor:Grade, nodefactor:Race, nodefactor:Sex, nodematch:Grade, nodematch:Race, nodematch:Sex.
Reference, level 2 (9): activity:Grade, activity:Race, activity:Sex, closure, degree, homophily:Grade, homophily:Race, homophily:Sex, two-path.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 4.2 | 0.95 | 0.44 | 0.44 | 0/5 | 1.00 | 0.47 | 0.47 | 0/5 |
| Forge | 7 | 5/5 | 3.0 | 1.00 | 0.33 | 0.33 | 0/5 | 1.00 | 0.33 | 0.33 | 0/5 |
| Forge | 12 | 5/5 | 3.0 | 1.00 | 0.33 | 0.33 | 0/5 | 1.00 | 0.33 | 0.33 | 0/5 |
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
| LLM start + random edits | 7 | 5/5 | 4.4 | 1.00 | 0.49 | 0.49 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |
| LLM start + random edits | 12 | 5/5 | 4.4 | 1.00 | 0.49 | 0.49 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodematch:Grade ×5; nodematch:Sex ×5. Reference mechanisms never reported: gwdegree, gwdsp, nodefactor:Grade, nodefactor:Race, nodefactor:Sex, nodematch:Race.

## faux_magnolia — generating model

Reference, level 1 (5): absdiff:Grade, gwesp, nodematch:Grade, nodematch:Race, nodematch:Sex.
Reference, level 2 (4): closure, homophily:Grade, homophily:Race, homophily:Sex.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 5.4 | 0.81 | 0.88 | 0.73 | 0/5 | 0.80 | 1.00 | 0.80 | 0/5 |
| Forge | 7 | 3/5 | 5.4 | 0.78 | 0.84 | 0.68 | 0/5 | 0.76 | 0.95 | 0.73 | 0/5 |
| Forge | 12 | 0/5 | 5.6 | 0.75 | 0.84 | 0.66 | 0/5 | 0.79 | 0.95 | 0.76 | 0/5 |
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
| LLM start + random edits | 7 | 4/5 | 5.8 | 0.62 | 0.72 | 0.50 | 0/5 | 0.67 | 0.80 | 0.57 | 0/5 |
| LLM start + random edits | 12 | 3/5 | 5.8 | 0.55 | 0.64 | 0.43 | 0/5 | 0.65 | 0.75 | 0.54 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; nodematch:Race ×5; gwdegree ×4 (not in reference); nodematch:Grade ×4; nodematch:Sex ×4; absdiff:Grade ×3; isolates ×2 (not in reference); twopath ×1 (not in reference). Reference mechanisms never reported: none.

## faux_dixon — generating model, not expressible in the library

Reference, level 1 (11): absdiff:grade, gwesp, idegree, mutual, nodefactor:grade, nodefactor:race, nodefactor:sex, nodematch:grade, nodematch:race, nodematch:sex, odegree.
Reference, level 2 (9): activity:grade, activity:race, activity:sex, closure, degree, homophily:grade, homophily:race, homophily:sex, reciprocity.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 5.4 | 0.81 | 0.40 | 0.37 | 0/5 | 1.00 | 0.53 | 0.53 | 0/5 |
| Forge | 7 | 5/5 | 4.2 | 0.90 | 0.35 | 0.33 | 0/5 | 0.95 | 0.44 | 0.44 | 0/5 |
| Forge | 12 | 5/5 | 4.4 | 0.86 | 0.35 | 0.33 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |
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
| LLM start + random edits | 7 | 3/5 | 5.4 | 0.81 | 0.40 | 0.37 | 0/5 | 1.00 | 0.56 | 0.56 | 0/5 |
| LLM start + random edits | 12 | 3/5 | 5.6 | 0.79 | 0.40 | 0.37 | 0/5 | 0.96 | 0.56 | 0.54 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): mutual ×5; gwesp ×4; nodematch:race ×4; nodematch:grade ×3; gwodegree ×2 (not in reference); absdiff:grade ×1; isolates ×1 (not in reference); nodematch:sex ×1; odegree ×1. Reference mechanisms never reported: idegree, nodefactor:grade, nodefactor:race, nodefactor:sex.

## faux_desert — generating model, not expressible in the library

Reference, level 1 (11): absdiff:grade, gwesp, idegree, mutual, nodefactor:grade, nodefactor:race, nodefactor:sex, nodematch:grade, nodematch:race, nodematch:sex, odegree.
Reference, level 2 (9): activity:grade, activity:race, activity:sex, closure, degree, homophily:grade, homophily:race, homophily:sex, reciprocity.

| method | b | reported models usable under S_eval-L | mechanisms per model | level 1: precision | recall | Jaccard | exact | level 2: precision | recall | Jaccard | exact |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Forge, first Stage I candidate (before any fit) | 1 | – | 4.8 | 0.83 | 0.36 | 0.34 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |
| Forge | 7 | 4/5 | 5.2 | 0.69 | 0.33 | 0.29 | 0/5 | 0.96 | 0.49 | 0.48 | 0/5 |
| Forge | 12 | 5/5 | 5.2 | 0.81 | 0.38 | 0.36 | 0/5 | 0.96 | 0.51 | 0.50 | 0/5 |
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
| LLM start + random edits | 7 | 5/5 | 4.8 | 0.75 | 0.33 | 0.29 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |
| LLM start + random edits | 12 | 5/5 | 5.0 | 0.76 | 0.35 | 0.31 | 0/5 | 1.00 | 0.49 | 0.49 | 0/5 |

Forge, b = 12, mechanisms over 5 repetitions (level 1): gwesp ×5; mutual ×5; absdiff:grade ×4; gwodegree ×3 (not in reference); nodematch:grade ×2; nodematch:sex ×2; odegree ×2; gwdsp ×1 (not in reference); gwidegree ×1 (not in reference); nodematch:race ×1. Reference mechanisms never reported: idegree, nodefactor:grade, nodefactor:race, nodefactor:sex.

## Summary over the five networks: mean Jaccard, and on how many networks Forge is higher

**Level 1**

| b | Forge | stepwise | hill-climb from null | random local search | random | TPE | LLM start + random edits |
|---|---|---|---|---|---|---|---|
| 7 | 0.45 | 0.13 (Forge higher 5, equal 0, lower 0 of 5) | 0.16 (Forge higher 5, equal 0, lower 0 of 5) | 0.21 (Forge higher 5, equal 0, lower 0 of 5) | 0.20 (Forge higher 5, equal 0, lower 0 of 5) | 0.24 (Forge higher 4, equal 0, lower 1 of 5) | 0.47 (Forge higher 1, equal 0, lower 4 of 5) |
| 12 | 0.46 | 0.15 (Forge higher 5, equal 0, lower 0 of 5) | 0.20 (Forge higher 5, equal 0, lower 0 of 5) | 0.26 (Forge higher 4, equal 0, lower 1 of 5) | 0.27 (Forge higher 4, equal 0, lower 1 of 5) | 0.25 (Forge higher 5, equal 0, lower 0 of 5) | 0.45 (Forge higher 2, equal 0, lower 3 of 5) |

**Level 2**

| b | Forge | stepwise | hill-climb from null | random local search | random | TPE | LLM start + random edits |
|---|---|---|---|---|---|---|---|
| 7 | 0.55 | 0.17 (Forge higher 5, equal 0, lower 0 of 5) | 0.22 (Forge higher 5, equal 0, lower 0 of 5) | 0.29 (Forge higher 4, equal 0, lower 1 of 5) | 0.27 (Forge higher 5, equal 0, lower 0 of 5) | 0.31 (Forge higher 4, equal 0, lower 1 of 5) | 0.56 (Forge higher 2, equal 0, lower 3 of 5) |
| 12 | 0.57 | 0.18 (Forge higher 5, equal 0, lower 0 of 5) | 0.29 (Forge higher 5, equal 0, lower 0 of 5) | 0.33 (Forge higher 4, equal 0, lower 1 of 5) | 0.36 (Forge higher 4, equal 0, lower 1 of 5) | 0.35 (Forge higher 4, equal 0, lower 1 of 5) | 0.54 (Forge higher 3, equal 0, lower 2 of 5) |


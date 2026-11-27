# Diagnosis on the large networks: mechanisms or estimability?

Post hoc (PROTOCOL change log 2026-11-17 10:57: rules and reading written before the run). CPU only, no LLM call, Forge unchanged, S_eval-L settings unchanged. Every model Forge proposed (Stage I answers, fitted models, Stage III edits, fitted or not) is reduced by removing its dependence terms; the reduced first Stage I model of every Forge run is ranked with the reported models of random and TPE (6c order under S_eval-L). A reduced model is not the product of any Forge run and is not a result of Forge.

Rule for a network: **supports** = the reduced model is usable in most runs and its mean rank is better than that of random and of TPE; **does not support** = unusable in most runs, or mean rank worse than both; otherwise unclear. The diagnosis "the failure is one of estimability, not of mechanism" counts as supported when at least three of the four testable large networks support it.

| network | R1 (main) | R2 (secondary) |
|---|---|---|
| caltech_36 | unclear | unclear |
| email_eu_core | supports | does not support |
| college_msg | supports | does not support |
| bitcoin_alpha | not testable (the reduced model is edges only) | does not support |
| twitch_ru | unclear | unclear |
| manufacturing_emails | not testable (the reduced model is edges only) | supports |
| enron_emails | not testable (the reduced model is edges only) | does not support |

**Verdict under the rule written before the run: 2 of the 4 testable large networks support the diagnosis (email_eu_core, college_msg), so it is NOT supported.**

## 1. Main comparison, R1: only edges and attribute or covariate terms are kept

### caltech_36: unclear

Edges-only model: max\|z\| 21,354.0. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 4.0 | 3/3 | 3× `edges + nodematch("status") + nodematch("house") + nodematch("year")`: max\|z\| 10,700.0 |
| random, reported at 7 fits | 7.7 | 2/3 | 1× `edges + nodematch("year")`: max\|z\| 21,354.0<br>1× `no model`: –<br>1× `edges + nodematch("house") + nodematch("highschool")`: max\|z\| 21,354.0 |
| TPE, reported at 7 fits | 3.3 | 3/3 | 1× `edges + nodematch("gender")`: max\|z\| 21,354.0<br>1× `edges + nodefactor("gender") + nodefactor("year")`: max\|z\| 982.7<br>1× `edges + nodefactor("year")`: max\|z\| 1,009.7 |

### email_eu_core: supports

Edges-only model: max\|z\| 433,182.0. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 4.5 | 3/3 | 3× `edges + nodematch("department")`: max\|z\| 433,182.0 |
| random, reported at 7 fits | 4.8 | 2/3 | 1× `edges + mutual`: max\|z\| 433,182.0<br>1× `edges + isolates`: max\|z\| 352,049.2<br>1× `no model`: – |
| TPE, reported at 7 fits | 5.7 | 1/3 | 1× `edges + odegree(0)`: max\|z\| 63,710.0<br>2× `no model`: – |

### college_msg: supports

Edges-only model: max\|z\| 2,433.7. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 2.0 | 3/3 | 1× `edges + nodeicov("days_active") + absdiff("days_active")`: max\|z\| 1,995.7<br>1× `edges + nodecov("days_active") + absdiff("days_active")`: max\|z\| 1,800.2<br>1× `edges + nodeicov("days_active") + nodeocov("days_active") + absdiff("days_active")`: max\|z\| 1,764.2 |
| random, reported at 7 fits | 5.5 | 2/3 | 1× `no model`: –<br>1× `edges + nodeicov("days_active")`: max\|z\| 2,100.9<br>1× `edges + isolates`: max\|z\| 2,879.6 |
| TPE, reported at 7 fits | 7.5 | 0/3 | 3× `no model`: – |

### bitcoin_alpha: not testable (the reduced model is edges only)

Edges-only model: max\|z\| 3,396.8. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 4.0 | 3/3 | 3× `edges`: max\|z\| 3,396.8 |
| random, reported at 7 fits | 3.5 | 2/3 | 1× `edges + gwodegree(decay=0.25)`: max\|z\| 3,358.0<br>1× `no model`: –<br>1× `edges + gwidegree(decay=0.5)`: max\|z\| 3,383.5 |
| TPE, reported at 7 fits | 7.5 | 0/3 | 3× `no model`: – |

### twitch_ru: unclear

Edges-only model: max\|z\| 28,362.0. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 5.0 | 2/3 | 1× `edges + nodecov("days") + nodemix("partner") + nodecov("views")`: max\|z\| 26,649.6<br>1× `edges + nodecov("days") + nodematch("partner") + nodefactor("partner") + nodecov("views")`: unusable (CRASH / CRASH)<br>1× `edges + absdiff("days") + nodematch("partner") + nodecov("views")`: max\|z\| 27,835.0 |
| random, reported at 7 fits | 5.0 | 2/3 | 1× `edges + nodecov("days")`: max\|z\| 14,996.6<br>1× `no model`: –<br>1× `edges + isolates`: max\|z\| 28,362.0 |
| TPE, reported at 7 fits | 5.0 | 2/3 | 1× `no model`: –<br>1× `edges + nodecov("days") + nodemix("mature") + nodefactor("partner") + absdiff("views")`: max\|z\| 19,710.7<br>1× `edges + nodemix("mature") + nodematch("partner")`: max\|z\| 27,956.3 |

### manufacturing_emails: not testable (the reduced model is edges only)

Edges-only model: max\|z\| 13,158.0. 35 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 21.0 | 5/5 | 5× `edges`: max\|z\| 13,158.0 |
| Forge, reported at 12 fits | 14.0 | 5/5 | 2× `edges + gwesp(decay=0.5)`: max\|z\| 388.0<br>3× `edges`: max\|z\| 13,158.0 |
| stepwise, reported at 12 fits | 6.4 | 5/5 | 1× `edges + odegree(0)`: max\|z\| 8,709.2<br>3× `edges + gwesp(decay=0.5)`: max\|z\| 388.0<br>1× `edges + idegree(0)`: max\|z\| 4,194.0 |
| hill-climb from null, reported at 12 fits | 13.8 | 4/5 | 1× `edges + gwesp(decay=0.5) + isolates`: max\|z\| 388.0<br>2× `edges + odegree(0)`: max\|z\| 8,709.2<br>1× `edges + idegree(0)`: max\|z\| 4,194.0<br>1× `edges + odegree(0) + dgwesp(decay=0.5, type="ITP")`: unusable (DENSITY_REJECT / DENSITY_REJECT) |
| random local search, reported at 12 fits | 14.4 | 5/5 | 2× `edges + idegree(0)`: max\|z\| 4,194.0<br>2× `edges`: max\|z\| 13,158.0<br>1× `edges + odegree(0)`: max\|z\| 8,709.2 |
| random, reported at 12 fits | 25.4 | 2/5 | 1× `edges + odegree(0)`: max\|z\| 8,709.2<br>1× `edges + dgwesp(decay=0.5, type="ISP")`: max\|z\| 13,158.0<br>3× `no model`: – |
| TPE, reported at 12 fits | 31.0 | 0/5 | 5× `no model`: – |

### enron_emails: not testable (the reduced model is edges only)

Edges-only model: max\|z\| 4,342.0. 35 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 29.0 | 5/5 | 5× `edges`: max\|z\| 4,342.0 |
| Forge, reported at 12 fits | 8.6 | 5/5 | 3× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>2× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1 |
| stepwise, reported at 12 fits | 24.1 | 5/5 | 1× `edges + dgwesp(decay=0.5, type="ITP")`: max\|z\| 312.5<br>2× `edges + dgwesp(decay=0.5, type="ISP")`: max\|z\| 4,342.0<br>1× `edges + gwidegree(decay=1)`: max\|z\| 350.2<br>1× `edges + gwdsp(decay=1)`: max\|z\| 273.8 |
| hill-climb from null, reported at 12 fits | 19.8 | 5/5 | 1× `edges + gwdsp(decay=0.5) + gwodegree(decay=0.25) + nodematch("role")`: max\|z\| 221.8<br>1× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>1× `edges + gwdsp(decay=1) + odegree(0)`: max\|z\| 276.3<br>1× `edges + dgwesp(decay=0.5, type="ISP")`: max\|z\| 4,342.0<br>1× `edges + gwodegree(decay=1)`: max\|z\| 348.5 |
| random local search, reported at 12 fits | 12.6 | 5/5 | 1× `edges + gwdsp(decay=1)`: max\|z\| 273.8<br>1× `edges + gwdsp(decay=0.25) + gwidegree(decay=1)`: max\|z\| 223.5<br>2× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>1× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1 |
| random, reported at 12 fits | 14.4 | 5/5 | 1× `edges + mutual + dgwesp(decay=0.5, type="ISP")`: max\|z\| 1,015.6<br>1× `edges + nodeofactor("role")`: max\|z\| 4,342.0<br>1× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>2× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1 |
| TPE, reported at 12 fits | 17.5 | 3/5 | 2× `no model`: –<br>1× `edges + gwdsp(decay=0.25) + isolates`: max\|z\| 214.9<br>1× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1<br>1× `edges + gwdsp(decay=0.5) + gwidegree(decay=0.25)`: max\|z\| 213.2 |

## 2. Secondary comparison, R2: mutual and single degree counts are kept as well

### caltech_36: unclear

Edges-only model: max\|z\| 21,354.0. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 4.0 | 3/3 | 3× `edges + nodematch("status") + nodematch("house") + nodematch("year")`: max\|z\| 10,700.0 |
| random, reported at 7 fits | 7.7 | 2/3 | 1× `edges + nodematch("year")`: max\|z\| 21,354.0<br>1× `no model`: –<br>1× `edges + nodematch("house") + nodematch("highschool")`: max\|z\| 21,354.0 |
| TPE, reported at 7 fits | 3.3 | 3/3 | 1× `edges + nodematch("gender")`: max\|z\| 21,354.0<br>1× `edges + nodefactor("gender") + nodefactor("year")`: max\|z\| 982.7<br>1× `edges + nodefactor("year")`: max\|z\| 1,009.7 |

### email_eu_core: does not support

Edges-only model: max\|z\| 433,182.0. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 6.5 | 0/3 | 3× `edges + mutual + nodematch("department")`: unusable (OK / NOT_CONVERGED) |
| random, reported at 7 fits | 3.8 | 2/3 | 1× `edges + mutual`: max\|z\| 433,182.0<br>1× `edges + isolates`: max\|z\| 352,049.2<br>1× `no model`: – |
| TPE, reported at 7 fits | 4.7 | 1/3 | 1× `edges + odegree(0)`: max\|z\| 63,710.0<br>2× `no model`: – |

### college_msg: does not support

Edges-only model: max\|z\| 2,433.7. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 6.0 | 0/3 | 1× `edges + mutual + nodeicov("days_active") + absdiff("days_active")`: unusable (NOT_CONVERGED / NOT_CONVERGED)<br>1× `edges + mutual + nodecov("days_active") + absdiff("days_active")`: unusable (NOT_CONVERGED / NOT_CONVERGED)<br>1× `edges + mutual + nodeicov("days_active") + nodeocov("days_active") + absdiff("days_active")`: unusable (NOT_CONVERGED / NOT_CONVERGED) |
| random, reported at 7 fits | 3.0 | 2/3 | 1× `no model`: –<br>1× `edges + nodeicov("days_active")`: max\|z\| 2,100.9<br>1× `edges + isolates`: max\|z\| 2,879.6 |
| TPE, reported at 7 fits | 6.0 | 0/3 | 3× `no model`: – |

### bitcoin_alpha: does not support

Edges-only model: max\|z\| 3,396.8. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 6.0 | 0/3 | 3× `edges + mutual`: unusable (OK / NOT_CONVERGED) |
| random, reported at 7 fits | 3.0 | 2/3 | 1× `edges + gwodegree(decay=0.25)`: max\|z\| 3,358.0<br>1× `no model`: –<br>1× `edges + gwidegree(decay=0.5)`: max\|z\| 3,383.5 |
| TPE, reported at 7 fits | 6.0 | 0/3 | 3× `no model`: – |

### twitch_ru: unclear

Edges-only model: max\|z\| 28,362.0. 9 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 5.0 | 2/3 | 1× `edges + nodecov("days") + nodemix("partner") + nodecov("views")`: max\|z\| 26,649.6<br>1× `edges + nodecov("days") + nodematch("partner") + nodefactor("partner") + nodecov("views")`: unusable (CRASH / CRASH)<br>1× `edges + absdiff("days") + nodematch("partner") + nodecov("views")`: max\|z\| 27,835.0 |
| random, reported at 7 fits | 5.0 | 2/3 | 1× `edges + nodecov("days")`: max\|z\| 14,996.6<br>1× `no model`: –<br>1× `edges + isolates`: max\|z\| 28,362.0 |
| TPE, reported at 7 fits | 5.0 | 2/3 | 1× `no model`: –<br>1× `edges + nodecov("days") + nodemix("mature") + nodefactor("partner") + absdiff("views")`: max\|z\| 19,710.7<br>1× `edges + nodemix("mature") + nodematch("partner")`: max\|z\| 27,956.3 |

### manufacturing_emails: supports

Edges-only model: max\|z\| 13,158.0. 35 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 21.0 | 5/5 | 5× `edges + mutual`: max\|z\| 13,158.0 |
| Forge, reported at 12 fits | 14.0 | 5/5 | 2× `edges + gwesp(decay=0.5)`: max\|z\| 388.0<br>3× `edges`: max\|z\| 13,158.0 |
| stepwise, reported at 12 fits | 6.4 | 5/5 | 1× `edges + odegree(0)`: max\|z\| 8,709.2<br>3× `edges + gwesp(decay=0.5)`: max\|z\| 388.0<br>1× `edges + idegree(0)`: max\|z\| 4,194.0 |
| hill-climb from null, reported at 12 fits | 13.8 | 4/5 | 1× `edges + gwesp(decay=0.5) + isolates`: max\|z\| 388.0<br>2× `edges + odegree(0)`: max\|z\| 8,709.2<br>1× `edges + idegree(0)`: max\|z\| 4,194.0<br>1× `edges + odegree(0) + dgwesp(decay=0.5, type="ITP")`: unusable (DENSITY_REJECT / DENSITY_REJECT) |
| random local search, reported at 12 fits | 14.4 | 5/5 | 2× `edges + idegree(0)`: max\|z\| 4,194.0<br>2× `edges`: max\|z\| 13,158.0<br>1× `edges + odegree(0)`: max\|z\| 8,709.2 |
| random, reported at 12 fits | 25.4 | 2/5 | 1× `edges + odegree(0)`: max\|z\| 8,709.2<br>1× `edges + dgwesp(decay=0.5, type="ISP")`: max\|z\| 13,158.0<br>3× `no model`: – |
| TPE, reported at 12 fits | 31.0 | 0/5 | 5× `no model`: – |

### enron_emails: does not support

Edges-only model: max\|z\| 4,342.0. 35 models ranked together (1 = best).

| group | mean rank | usable | models (one per run) |
|---|---|---|---|
| Forge, first Stage I model, reduced | 29.0 | 5/5 | 5× `edges + mutual`: max\|z\| 4,342.0 |
| Forge, reported at 12 fits | 8.6 | 5/5 | 3× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>2× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1 |
| stepwise, reported at 12 fits | 24.1 | 5/5 | 1× `edges + dgwesp(decay=0.5, type="ITP")`: max\|z\| 312.5<br>2× `edges + dgwesp(decay=0.5, type="ISP")`: max\|z\| 4,342.0<br>1× `edges + gwidegree(decay=1)`: max\|z\| 350.2<br>1× `edges + gwdsp(decay=1)`: max\|z\| 273.8 |
| hill-climb from null, reported at 12 fits | 19.8 | 5/5 | 1× `edges + gwdsp(decay=0.5) + gwodegree(decay=0.25) + nodematch("role")`: max\|z\| 221.8<br>1× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>1× `edges + gwdsp(decay=1) + odegree(0)`: max\|z\| 276.3<br>1× `edges + dgwesp(decay=0.5, type="ISP")`: max\|z\| 4,342.0<br>1× `edges + gwodegree(decay=1)`: max\|z\| 348.5 |
| random local search, reported at 12 fits | 12.6 | 5/5 | 1× `edges + gwdsp(decay=1)`: max\|z\| 273.8<br>1× `edges + gwdsp(decay=0.25) + gwidegree(decay=1)`: max\|z\| 223.5<br>2× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>1× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1 |
| random, reported at 12 fits | 14.4 | 5/5 | 1× `edges + mutual + dgwesp(decay=0.5, type="ISP")`: max\|z\| 1,015.6<br>1× `edges + nodeofactor("role")`: max\|z\| 4,342.0<br>1× `edges + gwdsp(decay=0.5)`: max\|z\| 219.3<br>2× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1 |
| TPE, reported at 12 fits | 17.5 | 3/5 | 2× `no model`: –<br>1× `edges + gwdsp(decay=0.25) + isolates`: max\|z\| 214.9<br>1× `edges + gwdsp(decay=0.25)`: max\|z\| 210.1<br>1× `edges + gwdsp(decay=0.5) + gwidegree(decay=0.25)`: max\|z\| 213.2 |

## 3. Every reduced model (supplement; not part of the verdict)

"Proposals" = how many of Forge's proposed models (all runs, fitted or not) reduce to this model under the rule. The best reduced model of a network is picked after the evaluation and is marked for description only.

### caltech_36

| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |
|---|---|---|---|
| `edges + nodematch("status") + nodematch("house") + nodematch("year")` **(best)** | 8 | 8 | max\|z\| 10,700.0 |
| `edges + nodematch("status") + nodematch("house") + nodematch("year") + nodematch("highschool")` | 2 | 2 | max\|z\| 10,700.0 |
| `edges + nodematch("status") + nodematch("major") + nodematch("house") + nodematch("year")` | 4 | 4 | max\|z\| 10,700.0 |
| `edges + nodematch("status") + nodematch("major") + nodematch("house") + nodematch("year") + nodematch("highschool")` | 4 | 4 | max\|z\| 10,700.0 |
| `edges` | 39 | 39 | max\|z\| 21,354.0 |

### email_eu_core

| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |
|---|---|---|---|
| `edges + odegree(0)` **(best)** | – | 1 | max\|z\| 63,710.0 |
| `edges + isolates` | – | 2 | max\|z\| 352,049.2 |
| `edges + nodematch("department")` | 14 | – | max\|z\| 433,182.0 |
| `edges` | 55 | 42 | max\|z\| 433,182.0 |
| `edges + mutual` | – | 10 | max\|z\| 433,182.0 |
| `edges + mutual + nodematch("department") + isolates` | – | 2 | max\|z\| 433,182.0 |
| `edges + mutual + nodematch("department")` | – | 12 | unusable (OK / NOT_CONVERGED) |

### college_msg

| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |
|---|---|---|---|
| `edges + nodeicov("days_active") + nodeocov("days_active") + absdiff("days_active")` **(best)** | 5 | – | max\|z\| 1,764.2 |
| `edges + nodecov("days_active") + absdiff("days_active")` | 3 | – | max\|z\| 1,800.2 |
| `edges + nodeicov("days_active") + absdiff("days_active")` | 5 | – | max\|z\| 1,995.7 |
| `edges` | 59 | 42 | max\|z\| 2,433.7 |
| `edges + mutual + nodecov("days_active") + absdiff("days_active")` | – | 3 | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| `edges + mutual + nodeicov("days_active") + nodeocov("days_active") + absdiff("days_active")` | – | 5 | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| `edges + mutual` | – | 12 | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| `edges + idegree(0)` | – | 1 | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| `edges + mutual + nodeicov("days_active") + absdiff("days_active")` | – | 5 | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| `edges + odegree(0)` | – | 4 | unusable (NOT_CONVERGED / NOT_CONVERGED) |

### bitcoin_alpha

| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |
|---|---|---|---|
| `edges` **(best)** | 63 | 36 | max\|z\| 3,396.8 |
| `edges + mutual` | – | 27 | unusable (OK / NOT_CONVERGED) |

### twitch_ru

| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |
|---|---|---|---|
| `edges + nodecov("days") + nodemix("partner") + nodecov("views")` **(best)** | 2 | 2 | max\|z\| 26,649.6 |
| `edges + nodecov("days") + nodematch("mature") + nodemix("partner") + nodecov("views")` | 2 | 2 | max\|z\| 26,763.9 |
| `edges + nodecov("days") + nodematch("partner") + nodecov("views")` | 2 | 2 | max\|z\| 27,249.3 |
| `edges + nodemix("partner") + nodecov("views")` | 2 | 2 | max\|z\| 27,469.6 |
| `edges + absdiff("days") + nodematch("partner") + nodecov("views")` | 6 | 6 | max\|z\| 27,835.0 |
| `edges` | 39 | 39 | max\|z\| 28,362.0 |
| `edges + nodecov("days") + nodematch("mature") + nodematch("partner") + nodecov("views")` | 2 | 2 | unusable (CRASH / CRASH) |
| `edges + nodecov("days") + nodematch("partner") + nodefactor("partner") + nodecov("views")` | 2 | 2 | unusable (CRASH / CRASH) |

### manufacturing_emails

| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |
|---|---|---|---|
| `edges + idegree(0)` **(best)** | – | 2 | max\|z\| 4,194.0 |
| `edges + odegree(0)` | – | 1 | max\|z\| 8,709.2 |
| `edges + mutual` | – | 59 | max\|z\| 13,158.0 |
| `edges` | 195 | 130 | max\|z\| 13,158.0 |
| `edges + isolates` | – | 3 | max\|z\| 13,158.0 |

### enron_emails

| reduced model | proposals reducing to it, R1 | R2 | S_eval-L |
|---|---|---|---|
| `edges + odegree(0)` **(best)** | – | 11 | max\|z\| 2,858.6 |
| `edges + idegree(0)` | – | 1 | max\|z\| 3,244.0 |
| `edges` | 188 | 119 | max\|z\| 4,342.0 |
| `edges + mutual` | – | 53 | max\|z\| 4,342.0 |
| `edges + isolates` | – | 2 | max\|z\| 4,342.0 |
| `edges + mutual + nodematch("role")` | – | 10 | max\|z\| 4,342.0 |
| `edges + mutual + isolates` | – | 2 | max\|z\| 4,342.0 |
| `edges + nodematch("role")` | 10 | – | max\|z\| 4,342.0 |

## 4. Stage I candidates as Forge fitted them, evaluated again under S_eval-L (five large networks)

Unreduced models. At search time none was usable. S_eval-L uses the same chain lengths as the search on the large networks; it allows 8 restarts instead of 2, takes 4000 instead of 1000 phase-3 samples and has a 12 h instead of a 3 h limit per model. Statuses are those of the two seed blocks.

| network | candidates | usable under both seed blocks | adequate | statuses (seed block 1 / 2) |
|---|---|---|---|---|
| caltech_36 | 5 | 0 | 0 | 3× NOT_CONVERGED / NOT_CONVERGED; 1× NOT_CONVERGED / OK; 1× TIMEOUT / TIMEOUT |
| email_eu_core | 4 | 0 | 0 | 1× DENSITY_RUNAWAY / DENSITY_REJECT; 1× DENSITY_REJECT / DENSITY_REJECT; 1× TIMEOUT / TIMEOUT; 1× NOT_CONVERGED / DENSITY_REJECT |
| college_msg | 4 | 0 | 0 | 3× DENSITY_REJECT / DENSITY_REJECT; 1× DENSITY_RUNAWAY / DENSITY_RUNAWAY |
| bitcoin_alpha | 6 | 0 | 0 | 2× DENSITY_REJECT / TIMEOUT; 2× DENSITY_REJECT / DENSITY_REJECT; 1× NOT_CONVERGED / DENSITY_REJECT; 1× DENSITY_REJECT / DENSITY_RUNAWAY |
| twitch_ru | 8 | 0 | 0 | 2× NOT_CONVERGED / DENSITY_REJECT; 2× NOT_CONVERGED / NOT_CONVERGED; 2× DENSITY_REJECT / NOT_CONVERGED; 1× TIMEOUT / TIMEOUT; 1× NOT_CONVERGED / TIMEOUT |
| **total** | **27** | **0** | **0** | |

| network | candidate | S_eval-L |
|---|---|---|
| caltech_36 | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodematch("status") + nodematch("house") + nodematch("year")` | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| caltech_36 | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodematch("status") + nodematch("house") + nodematch("year") + nodematch("highschool")` | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| caltech_36 | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodematch("status") + nodematch("major") + nodematch("house") + nodematch("year")` | unusable (NOT_CONVERGED / OK) |
| caltech_36 | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodematch("status") + nodematch("major") + nodematch("house") + nodematch("year") + nodematch("highschool")` | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| caltech_36 | `edges + gwesp(decay=0.5) + gwdsp(decay=0.5) + gwdegree(decay=0.5) + nodematch("status") + nodematch("house") + nodematch("year")` | unusable (TIMEOUT / TIMEOUT) |
| email_eu_core | `edges + gwesp(decay=0.5) + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + nodematch("department")` | unusable (DENSITY_RUNAWAY / DENSITY_REJECT) |
| email_eu_core | `edges + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + nodematch("department") + dgwesp(decay=0.5, type="OSP")` | unusable (DENSITY_REJECT / DENSITY_REJECT) |
| email_eu_core | `edges + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + ttriple + nodematch("department")` | unusable (TIMEOUT / TIMEOUT) |
| email_eu_core | `edges + mutual + gwodegree(decay=0.5) + nodematch("department") + isolates + dgwesp(decay=0.5, type="OSP")` | unusable (NOT_CONVERGED / DENSITY_REJECT) |
| college_msg | `edges + gwdsp(decay=0.5) + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + nodeicov("days_active") + absdiff("days_active")` | unusable (DENSITY_REJECT / DENSITY_REJECT) |
| college_msg | `edges + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + nodecov("days_active") + absdiff("days_active")` | unusable (DENSITY_REJECT / DENSITY_REJECT) |
| college_msg | `edges + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + nodeicov("days_active") + nodeocov("days_active") + absdiff("days_active")` | unusable (DENSITY_REJECT / DENSITY_REJECT) |
| college_msg | `edges + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + ttriple + nodeicov("days_active") + absdiff("days_active")` | unusable (DENSITY_RUNAWAY / DENSITY_RUNAWAY) |
| bitcoin_alpha | `edges + gwdsp(decay=0.5) + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5)` | unusable (NOT_CONVERGED / DENSITY_REJECT) |
| bitcoin_alpha | `edges + gwesp(decay=0.5) + gwdsp(decay=0.5) + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5)` | unusable (DENSITY_REJECT / TIMEOUT) |
| bitcoin_alpha | `edges + gwesp(decay=0.5) + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5)` | unusable (DENSITY_REJECT / DENSITY_REJECT) |
| bitcoin_alpha | `edges + gwesp(decay=0.5) + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + ctriple` | unusable (DENSITY_REJECT / TIMEOUT) |
| bitcoin_alpha | `edges + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + ttriple` | unusable (DENSITY_REJECT / DENSITY_RUNAWAY) |
| bitcoin_alpha | `edges + mutual + gwidegree(decay=0.5) + gwodegree(decay=0.5) + twopath` | unusable (DENSITY_REJECT / DENSITY_REJECT) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + absdiff("days") + nodematch("partner") + nodecov("views")` | unusable (TIMEOUT / TIMEOUT) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodecov("days") + nodematch("mature") + nodematch("partner") + nodecov("views")` | unusable (NOT_CONVERGED / DENSITY_REJECT) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodecov("days") + nodematch("mature") + nodemix("partner") + nodecov("views")` | unusable (NOT_CONVERGED / DENSITY_REJECT) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodecov("days") + nodematch("partner") + nodecov("views")` | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodecov("days") + nodematch("partner") + nodefactor("partner") + nodecov("views")` | unusable (DENSITY_REJECT / NOT_CONVERGED) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdegree(decay=0.5) + nodecov("days") + nodemix("partner") + nodecov("views")` | unusable (NOT_CONVERGED / NOT_CONVERGED) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdsp(decay=0.5) + gwdegree(decay=0.5) + absdiff("days") + nodematch("partner") + nodecov("views")` | unusable (DENSITY_REJECT / NOT_CONVERGED) |
| twitch_ru | `edges + gwesp(decay=0.5) + gwdsp(decay=0.5) + gwdegree(decay=0.5) + nodemix("partner") + nodecov("views")` | unusable (NOT_CONVERGED / TIMEOUT) |


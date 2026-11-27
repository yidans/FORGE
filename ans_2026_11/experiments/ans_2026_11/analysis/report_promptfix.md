# Prompt-change validation on the large networks (experiment B)

Decided on 2026-11-17 after the frozen Forge results on the large networks had been seen and diagnosed (PROTOCOL change log 2026-11-17 09:15 and 11:44). Two changes only: Stage I is additionally given the mean degree of the nodes at each value of every categorical attribute, and one sentence of the Stage III prompt is replaced. Model (GPT-5.4), flow, budget (7 fits), seeds and evaluation are those of frozen Forge. Three runs per network. The runs were made once and the prompts were not adjusted afterwards. The diagnosis came from these same five networks, so this is not a test on new data, and the changed version is not a new version of Forge and does not enter the main table.

## (a) Behaviour: are main effects of categorical attributes fitted?

A fit counts if its specification contains a `nodefactor`-family term, whatever the outcome of the fit. Only Caltech and Twitch have such terms in their library.

| network | version | runs with at least one such fit | fits with such a term | fits with any attribute term | runs whose reported model has such a term | terms fitted (status of those fits during search) |
|---|---|---|---|---|---|---|
| caltech_36 | changed prompts | 1/3 | 1/21 | 16/21 | 0/3 | rep1: nodefactor("status") (NOT_CONVERGED) |
| caltech_36 | frozen Forge | 0/3 | 0/21 | 9/21 | 0/3 | – |
| twitch_ru | changed prompts | 2/3 | 6/21 | 10/21 | 0/3 | rep2: nodefactor("partner") (DENSITY_REJECT, DENSITY_REJECT, NOT_CONVERGED); rep3: nodefactor("partner") (NOT_CONVERGED, DENSITY_REJECT, TIMEOUT) |
| twitch_ru | frozen Forge | 1/3 | 1/21 | 9/21 | 0/3 | rep2: nodefactor("partner") (NOT_CONVERGED) |

Share of fits with any attribute term on the other three networks (no categorical main effect exists there):

| network | changed prompts | frozen Forge |
|---|---|---|
| email_eu_core | 9/21 | 6/21 |
| college_msg | 9/21 | 8/21 |
| bitcoin_alpha | 6/21 | 3/21 |

## (b) Outcome: reported models at 7 fits under S_eval-L, adequacy-then-BIC order

Cell: runs whose reported model is adequate / runs · median BIC of those (or median max|z| of the usable reported models when none is adequate); mean rank in brackets (1 = best). All runs of the four columns are ranked together within a network.

| network | Forge, changed prompts | frozen Forge | random | TPE | an adequate model exists | changed vs frozen |
|---|---|---|---|---|---|---|
| caltech_36 | 0/3 (max\|z\| 21354.0) [7.0] | 0/3 (max\|z\| 21354.0) [7.0] | 0/3 (max\|z\| 21354.0) [8.7] | 0/3 (max\|z\| 1009.7) [3.3] | no | equal |
| email_eu_core | 0/3 (max\|z\| 63710.0) [2.5] | 0/3 (max\|z\| 433182.0) [7.2] | 0/3 (max\|z\| 392615.6) [8.2] | 0/3 (max\|z\| 63710.0) [8.2] | no | better |
| college_msg | 0/3 (max\|z\| 2433.7) [4.0] | 0/3 (max\|z\| 2433.7) [6.0] | 0/3 (max\|z\| 2490.2) [6.0] | 0/3 (none eligible) [10.0] | no | better |
| bitcoin_alpha | 0/3 (max\|z\| 3396.8) [5.5] | 0/3 (max\|z\| 3396.8) [5.5] | 0/3 (max\|z\| 3370.8) [4.5] | 0/3 (none eligible) [10.5] | no | equal |
| twitch_ru | 0/3 (max\|z\| 28362.0) [7.0] | 0/3 (max\|z\| 28362.0) [7.0] | 0/3 (max\|z\| 21679.3) [6.5] | 0/3 (max\|z\| 23833.5) [5.5] | no | equal |

Reported model of each run (terms; S_eval-L status under the two seed blocks):

| network | version | run | reported model | status s1 / s2 | adequate |
|---|---|---|---|---|---|
| caltech_36 | changed prompts | 1 | `edges` | OK / OK | no |
| caltech_36 | changed prompts | 2 | `edges` | OK / OK | no |
| caltech_36 | changed prompts | 3 | `edges` | OK / OK | no |
| caltech_36 | frozen Forge | 1 | `edges` | OK / OK | no |
| caltech_36 | frozen Forge | 2 | `edges` | OK / OK | no |
| caltech_36 | frozen Forge | 3 | `edges` | OK / OK | no |
| email_eu_core | changed prompts | 1 | `edges + odegree(0)` | OK / OK | no |
| email_eu_core | changed prompts | 2 | `edges + odegree(0)` | OK / OK | no |
| email_eu_core | changed prompts | 3 | `edges + odegree(0)` | OK / OK | no |
| email_eu_core | frozen Forge | 1 | `edges` | OK / OK | no |
| email_eu_core | frozen Forge | 2 | `edges` | OK / OK | no |
| email_eu_core | frozen Forge | 3 | `edges + isolates` | OK / OK | no |
| college_msg | changed prompts | 1 | `edges` | OK / OK | no |
| college_msg | changed prompts | 2 | `edges` | OK / OK | no |
| college_msg | changed prompts | 3 | `edges` | OK / OK | no |
| college_msg | frozen Forge | 1 | `edges + dgwesp(decay=0.5, fixed=TRUE, type="ITP")` | NOT_CONVERGED / OK | no |
| college_msg | frozen Forge | 2 | `edges` | OK / OK | no |
| college_msg | frozen Forge | 3 | `edges` | OK / OK | no |
| bitcoin_alpha | changed prompts | 1 | `edges` | OK / OK | no |
| bitcoin_alpha | changed prompts | 2 | `edges` | OK / OK | no |
| bitcoin_alpha | changed prompts | 3 | `edges` | OK / OK | no |
| bitcoin_alpha | frozen Forge | 1 | `edges` | OK / OK | no |
| bitcoin_alpha | frozen Forge | 2 | `edges` | OK / OK | no |
| bitcoin_alpha | frozen Forge | 3 | `edges` | OK / OK | no |
| twitch_ru | changed prompts | 1 | `edges` | OK / OK | no |
| twitch_ru | changed prompts | 2 | `edges` | OK / OK | no |
| twitch_ru | changed prompts | 3 | `edges` | OK / OK | no |
| twitch_ru | frozen Forge | 1 | `edges` | OK / OK | no |
| twitch_ru | frozen Forge | 2 | `edges` | OK / OK | no |
| twitch_ru | frozen Forge | 3 | `edges` | OK / OK | no |

## Calls and cost

| network | changed prompts: calls (unparseable), USD | frozen Forge: calls (unparseable), USD |
|---|---|---|
| caltech_36 | 12 (0), 0.680 | 12 (0), 0.547 |
| email_eu_core | 15 (0), 0.428 | 16 (0), 0.422 |
| college_msg | 12 (0), 0.327 | 17 (0), 0.332 |
| bitcoin_alpha | 15 (0), 0.311 | 14 (0), 0.307 |
| twitch_ru | 12 (0), 0.372 | 12 (0), 0.327 |

## Statement required by the pre-specified rule

- (a) "The blind spot comes from the prompt": **partly supported** (runs with a categorical main effect fitted, changed prompts: caltech_36 1/3, twitch_ru 2/3; at least 2 of 3 required on both).
- (b) Mean rank of the changed version against frozen Forge over the five networks: better on 2, equal on 3, worse on 0 (better on at least 3 required): **not improved**.

**The results did not improve; the explanation that the blind spot comes from the prompt is partly supported.**


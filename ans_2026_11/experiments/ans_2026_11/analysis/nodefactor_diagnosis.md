# Diagnosis: attribute main effects (nodefactor / nodecov families) in Forge's models

Post hoc, from existing runs only (PROTOCOL change log 2026-11-16). A main effect makes ties more or less likely for nodes with a given attribute value: `nodefactor`, `nodeifactor`, `nodeofactor`, `nodecov`, `nodeicov`, `nodeocov`. All counts use the search-time records; nothing is re-estimated.

## Real networks

Forge: 5 repetitions per network (3 on the five large networks). Baselines: the five search baselines pooled (25 runs; on the large networks only random and TPE were run, 6 runs). Reported model = the one each run selected during search, at b = 12 (b = 7 on the five large networks). "Reference" = the published or generating model where the protocol has one.

| network | main-effect terms in the library (of all terms) | reference has main effects | Forge: first Stage I candidate | Forge: any of the Stage I candidates | Forge: fitted at least once in the run | Forge: share of all fits | Forge: reported | baselines: share of all fits | baselines: reported | LLM start + random edits: reported |
|---|---|---|---|---|---|---|---|---|---|---|
| glasgow_s50 | 8 of 43 | no reference | 0/5 | 0/5 | 1/5 | 1% (1/75) | 0/5 | 42% (126/300) | 9/25 | 0/5 |
| krackhardt | 8 of 39 | no reference | 0/5 | 1/5 | 4/5 | 20% (15/74) | 1/5 | 46% (137/300) | 13/25 | 2/5 |
| florentine | 3 of 20 | no reference | 0/5 | 5/5 | 5/5 | 62% (37/60) | 3/5 | 33% (99/300) | 11/25 | – |
| kapferer | 0 of 13 | no reference | 0/5 | 0/5 | 0/5 | 0% (0/60) | 0/5 | 0% (0/300) | 0/25 | – |
| lazega_partners | 6 of 31 | no | 0/5 | 0/5 | 5/5 | 57% (34/60) | 5/5 | 47% (141/300) | 10/25 | 3/5 |
| lazega | 19 of 61 | no reference | 0/5 | 0/5 | 0/5 | 0% (0/60) | 0/5 | 63% (188/300) | 19/25 | 4/5 |
| noordin_top | 15 of 57 | no reference | 0/5 | 2/5 | 5/5 | 48% (27/56) | 2/5 | 61% (183/300) | 23/25 | 1/5 |
| manufacturing_emails | 0 of 23 | no reference | 0/5 | 0/5 | 0/5 | 0% (0/60) | 0/5 | 0% (0/300) | 0/25 | 0/5 |
| enron_emails | 2 of 26 | no reference | 0/5 | 0/5 | 0/5 | 0% (0/60) | 0/5 | 18% (54/300) | 1/25 | 0/5 |
| faux_mesa | 3 of 25 | yes: nodefactor("Grade"), nodefactor("Race"), nodefactor("Sex") | 0/5 | 0/5 | 4/5 | 12% (7/60) | 0/5 | 33% (100/300) | 9/25 | 1/5 |
| faux_dixon | 6 of 39 | yes: nodefactor("race"), nodefactor("grade"), nodefactor("sex") | 0/5 | 0/5 | 0/5 | 0% (0/60) | 0/5 | 31% (94/300) | 7/25 | 0/5 |
| faux_magnolia | 3 of 25 | no | 0/5 | 0/5 | 0/5 | 0% (0/58) | 0/5 | 27% (80/300) | 4/25 | 0/5 |
| faux_desert | 6 of 38 | yes: nodefactor("race"), nodefactor("grade"), nodefactor("sex") | 0/5 | 0/5 | 1/5 | 3% (2/58) | 0/5 | 40% (121/300) | 11/25 | 0/5 |
| uk_faculty | 2 of 27 | no reference | 0/5 | 0/5 | 0/5 | 0% (0/60) | 0/5 | 21% (62/300) | 6/25 | 1/5 |
| caltech_36 | 4 of 26 | no reference | 0/3 | 0/3 | 0/3 | 0% (0/21) | 0/3 | 52% (22/42) | 2/6 | – |
| email_eu_core | 0 of 24 | no reference | 0/3 | 0/3 | 0/3 | 0% (0/21) | 0/3 | 0% (0/42) | 0/6 | – |
| college_msg | 3 of 27 | no reference | 3/3 | 3/3 | 3/3 | 19% (4/21) | 0/3 | 50% (21/42) | 1/6 | – |
| bitcoin_alpha | 0 of 23 | no reference | 0/3 | 0/3 | 0/3 | 0% (0/21) | 0/3 | 0% (0/42) | 0/6 | – |
| twitch_ru | 4 of 25 | no reference | 3/3 | 3/3 | 3/3 | 43% (9/21) | 0/3 | 43% (18/42) | 2/6 | – |
| **15 networks whose library has main effects** | | | 6/69 | 14/69 | 31/69 | 17% (136/804) | 11/69 | 39% (1446/3726) | 128/318 | 12/55 |

### Networks whose reference model has main effects: what was reported (b = 12)

| network | reference main effects | Forge reported (of 5) | baselines reported (of 25) |
|---|---|---|---|
| faux_mesa | nodefactor("Grade"), nodefactor("Race"), nodefactor("Sex") | none | nodefactor("Race") ×5; nodefactor("Grade") ×2; nodefactor("Sex") ×2 |
| faux_dixon | nodefactor("race"), nodefactor("grade"), nodefactor("sex") | none | nodeifactor("grade") ×3; nodeofactor("grade") ×2; nodeifactor("race") ×1; nodeifactor("sex") ×1; nodeofactor("race") ×1; nodeofactor("sex") ×1 |
| faux_desert | nodefactor("race"), nodefactor("grade"), nodefactor("sex") | none | nodeifactor("race") ×5; nodeofactor("sex") ×3; nodeifactor("grade") ×1; nodeifactor("sex") ×1; nodeofactor("grade") ×1; nodeofactor("race") ×1 |

### Forge's fits with and without a main effect, all real networks, search-time verdict

| | fits | usable | adequate |
|---|---|---|---|
| with a main effect | 136 | 116 (85%) | 111 (82%) |
| without | 830 | 526 (63%) | 251 (30%) |

The two rows are not comparable network by network: 98 of the 136 fits with a main effect come from florentine (37), lazega_partners (34), noordin_top (27), three small networks on which most models are usable.

### Forge's Stage III fits, by whether the run already had an adequate model (added 2026-11-17)

Search-time verdict; a fit counts as "with a main effect" when the fitted model contains one.

| when the edit was proposed | Stage III fits | with a main effect |
|---|---|---|
| the run already had an adequate model | 364 | 114 (31%) |
| no adequate model yet | 332 | 0 (0%) |

The Stage III prompt has two branches. While the current model is not adequate it asks for a term for the statistic family with the largest residuals and states that "attribute and covariate terms rarely repair a structural misfit on their own"; only once the model is adequate does it ask for mechanisms "that the domain description or the attribute and dyadic-covariate evidence points to". The goodness-of-fit statistics are degree, shared partners and geodesic distance, so no residual points to an attribute either. On a network where no model becomes adequate (all five large networks, Faux Magnolia, Faux Dixon, Enron, UK faculty), Stage III therefore never tries a main effect.

### What Forge is shown about an attribute (reading of the inputs, not a test)

For a categorical attribute the evidence given to Stage I is: the number of nodes per level, the share of ties within a level, the share expected by chance, and their ratio. For a numeric attribute: mean, sd, min, median, max. Nothing in the evidence says whether nodes with a given value have more or fewer ties (for example mean degree per level, or the correlation between a numeric attribute and degree). Homophily therefore has a statistic that points to it and a main effect has none; Stage I can only propose a main effect from the description. Forge is frozen, so this is recorded as a limitation and not changed.

## Synthetic test set (120 nodes, replicates 01-06)

No generating model contains a main effect, so the synthetic set cannot show whether Forge would recover one. The library offers two main-effect terms per network (`nodecov` on the two numeric attributes; there is no `nodefactor`). Every main effect reported here is therefore a false positive.

| method | description | runs | first Stage I candidate has a main effect | fitted at least once | share of all fits | reported, b = 7 | reported, b = 12 |
|---|---|---|---|---|---|---|---|
| Forge | con | 60 | 0/60 | 56/60 | 14% (98/692) | 0/60 | 0/60 |
| Forge | mis | 60 | 0/60 | 58/60 | 14% (94/693) | 0/60 | 1/60 |
| Forge | neu | 60 | 0/60 | 58/60 | 15% (106/695) | 0/60 | 0/60 |
| hill-climb from null | neu | 60 | – | 57/60 | 22% (156/720) | 5/60 | 4/60 |
| LLM start + random edits | neu | 60 | 0/60 | 57/60 | 21% (154/720) | 3/60 | 4/60 |
| random local search | neu | 60 | – | 60/60 | 48% (344/720) | 21/60 | 18/60 |
| random | neu | 60 | – | 60/60 | 55% (399/720) | 25/60 | 21/60 |
| stepwise | neu | 60 | – | 60/60 | 16% (118/720) | 2/60 | 0/60 |
| TPE | neu | 60 | – | 60/60 | 49% (353/720) | 18/60 | 12/60 |


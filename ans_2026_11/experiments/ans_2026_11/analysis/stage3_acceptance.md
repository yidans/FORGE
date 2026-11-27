# Stage III: how often an edit is accepted, and what an accepted edit changes

Post hoc (rules: `paper_summaries_spec_2026-11-17.md`, section B). Search-time records (acceptance is decided during search). An edit is accepted when the fitted model becomes the run's current best model under the 6c order (strictly better than the previous best). "Other" = the run had no usable model before the edit, or one side lacks a BIC. Edit type: as proposed by the LLM; for random edits, from the difference to the previous best model.

## Forge (edits proposed by the LLM)

| runs | number of runs | edits fitted | usable | accepted | add: accepted / fitted | remove | replace | accepted: not adequate → adequate | accepted, adequate at both ends (median BIC change) | accepted, not adequate at both ends (median change in max\|z\|) | accepted, other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test networks (10) | 50 | 431 | 276/431 (64%) | 78/431 (18%) | 20/172 (12%) | 15/33 (45%) | 43/226 (19%) | 3 | 33 (-5.9) | 42 (-3.65) | 0 |
| development networks (4) | 20 | 209 | 190/209 (91%) | 62/209 (30%) | 9/74 (12%) | 24/36 (67%) | 29/99 (29%) | 4 | 49 (-4.2) | 9 (-1.27) | 0 |
| large networks (5) | 15 | 56 | 5/56 (9%) | 2/56 (4%) | 2/54 (4%) | 0/0 | 0/2 (0%) | 0 | 0 | 2 (-42302.79) | 0 |
| synthetic 120 nodes, neutral description | 60 | 515 | 512/515 (99%) | 101/515 (20%) | 21/355 (6%) | 65/69 (94%) | 15/91 (16%) | 1 | 99 (-7.7) | 1 (-0.76) | 0 |
| synthetic 120 nodes, consistent description | 60 | 512 | 511/512 (100%) | 84/512 (16%) | 10/363 (3%) | 62/75 (83%) | 12/74 (16%) | 0 | 84 (-7.2) | 0 | 0 |
| synthetic 120 nodes, misleading description | 60 | 513 | 510/513 (99%) | 109/513 (21%) | 6/338 (2%) | 81/99 (82%) | 22/76 (29%) | 0 | 109 (-7.3) | 0 | 0 |
| synthetic 500 nodes, neutral description | 50 | 437 | 437/437 (100%) | 83/437 (19%) | 16/320 (5%) | 57/63 (90%) | 10/54 (19%) | 0 | 83 (-11.2) | 0 | 0 |

## Random single edits under the same acceptance rule, first 12 fits of each run (for comparison)

| runs | number of runs | edits fitted | usable | accepted | add: accepted / fitted | remove | replace | accepted: not adequate → adequate | accepted, adequate at both ends (median BIC change) | accepted, not adequate at both ends (median change in max\|z\|) | accepted, other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LLM start + random edits, test networks | 50 | 443 | 270/443 (61%) | 73/443 (16%) | 22/97 (23%) | 4/18 (22%) | 47/328 (14%) | 4 | 20 (-5.8) | 49 (-6.15) | 0 |
| random local search, test networks | 50 | 436 | 266/436 (61%) | 109/436 (25%) | 36/154 (23%) | 4/7 (57%) | 69/275 (25%) | 5 | 22 (-10.9) | 80 (-6.33) | 2 |
| hill-climb from null, test networks | 50 | 550 | 357/550 (65%) | 156/550 (28%) | 110/277 (40%) | 1/7 (14%) | 45/266 (17%) | 5 | 4 (-2.5) | 144 (-9.31) | 3 |
| LLM start + random edits, synthetic 120 nodes, neutral | 60 | 540 | 532/540 (99%) | 78/540 (14%) | 10/153 (7%) | 15/32 (47%) | 53/355 (15%) | 0 | 78 (-2.2) | 0 | 0 |
| random local search, synthetic 120 nodes, neutral | 60 | 540 | 531/540 (98%) | 146/540 (27%) | 8/126 (6%) | 37/55 (67%) | 101/359 (28%) | 3 | 140 (-2.3) | 3 (-2.75) | 0 |
| hill-climb from null, synthetic 120 nodes, neutral | 60 | 660 | 645/660 (98%) | 137/660 (21%) | 98/414 (24%) | 5/10 (50%) | 34/236 (14%) | 30 | 62 (-27.7) | 45 (-1.34) | 0 |

## Forge on the test networks, by network

| runs | number of runs | edits fitted | usable | accepted | add: accepted / fitted | remove | replace | accepted: not adequate → adequate | accepted, adequate at both ends (median BIC change) | accepted, not adequate at both ends (median change in max\|z\|) | accepted, other |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lazega_partners | 5 | 45 | 45/45 (100%) | 14/45 (31%) | 5/22 (23%) | 4/11 (36%) | 5/12 (42%) | 0 | 14 (-6.8) | 0 | 0 |
| lazega | 5 | 45 | 43/45 (96%) | 12/45 (27%) | 0/2 (0%) | 0/0 | 12/43 (28%) | 0 | 0 | 12 (-1.82) | 0 |
| noordin_top | 5 | 41 | 36/41 (88%) | 4/41 (10%) | 2/18 (11%) | 2/3 (67%) | 0/20 (0%) | 0 | 4 (-9.4) | 0 | 0 |
| manufacturing_emails | 5 | 40 | 4/40 (10%) | 2/40 (5%) | 2/38 (5%) | 0/0 | 0/2 (0%) | 0 | 0 | 2 (-12770.00) | 0 |
| enron_emails | 5 | 40 | 17/40 (42%) | 5/40 (12%) | 5/35 (14%) | 0/0 | 0/5 (0%) | 0 | 0 | 5 (-4149.17) | 0 |
| faux_mesa | 5 | 45 | 36/45 (80%) | 6/45 (13%) | 0/19 (0%) | 6/8 (75%) | 0/18 (0%) | 0 | 6 (-2.6) | 0 | 0 |
| faux_dixon | 5 | 44 | 11/44 (25%) | 8/44 (18%) | 3/16 (19%) | 0/0 | 5/28 (18%) | 1 | 0 | 7 (-1.29) | 0 |
| faux_magnolia | 5 | 43 | 30/43 (70%) | 10/43 (23%) | 3/7 (43%) | 1/2 (50%) | 6/34 (18%) | 1 | 1 (-3.0) | 8 (-2.30) | 0 |
| faux_desert | 5 | 43 | 25/43 (58%) | 9/43 (21%) | 0/10 (0%) | 2/9 (22%) | 7/24 (29%) | 1 | 8 (-4.7) | 0 | 0 |
| uk_faculty | 5 | 45 | 29/45 (64%) | 8/45 (18%) | 0/5 (0%) | 0/0 | 8/40 (20%) | 0 | 0 | 8 (-8.81) | 0 |

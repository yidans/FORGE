# Stage IV: interpretation of fitted models, prompt versions v1, v2 and v3 side by side

Protocol: `PROTOCOL.md`, change log of 2026-11-24 (entries 19:45, 20:00, 21:55, 23:39, 23:41, 23:43). All three versions are post hoc additions to the ANS experiments. Stages I–III were not rerun; no selected model, coefficient or goodness-of-fit result changed.

- **v1**: terms and estimates in, labels, direction and one sentence per term out. Run first.
- **v2**: v1 plus a fixed reading of the geometrically weighted degree terms and a definition of direction as the sign of the coefficient. Written after the v1 sentences on the 52 test models had been read.
- **v3**: coding of every attribute in the input, a table of standard readings by type of term, and two layers of output (a technical reading per term with a reading code; a plain summary without term names or statistical vocabulary). The reading table and the scoring were written before any v3 call; the prompt was adjusted in three rounds on the 10 Forge models of the development networks and then frozen.

## 1. The three original scores on the 52 test models

Same models, same two language models, same scoring function (`report_stage4.score`, unchanged since v1).

| prompt | language model | models | label F1 | terms cited exactly | direction per term | direction per mechanism | term label |
|---|---|---|---|---|---|---|---|
| v1 | GPT-5.4 | 52 | 1.000 | 239/239 (100.0%) | 236/239 (98.7%) | 177/184 (96.2%) | 239/239 (100.0%) |
| v1 | Claude Sonnet 5.5 | 52 | 1.000 | 218/239 (91.2%) | 216/239 (90.4%) | 178/184 (96.7%) | 218/239 (91.2%) |
| v2 | GPT-5.4 | 52 | 1.000 | 240/240 (100.0%) | 239/239 (100.0%) | 182/184 (98.9%) | 238/239 (99.6%) |
| v2 | Claude Sonnet 5.5 | 52 | 1.000 | 227/239 (95.0%) | 227/239 (95.0%) | 184/184 (100.0%) | 227/239 (95.0%) |
| v3 | GPT-5.4 | 52 | 1.000 | 239/239 (100.0%) | 239/239 (100.0%) | 184/184 (100.0%) | 239/239 (100.0%) |
| v3 | Claude Sonnet 5.5 | 52 | 1.000 | 239/239 (100.0%) | 239/239 (100.0%) | 184/184 (100.0%) | 239/239 (100.0%) |

For v3 this is an **evaluation after iteration**: the rules of v2 and the reading table of v3 were written after replies on these 52 models had been read. The v3 input also lists each term next to its coefficients, which is why Claude Sonnet 5.5 no longer cites coefficient names in place of terms.

## 2. v3: scores on the three sets

`reading code per term` checks only that the reply chose the row and sign of the reading table that the term type, the number of categories and the sign of the coefficient determine. Whether the sentence itself is right is left to the two human judges (section 6). The three screens are fixed keyword lists; every hit is listed in `stage4v3_<set>_flagged.csv` and a hit is counted whether or not it is a false alarm.

| set | language model | models | answered | reading code per term | no causal wording | no significance claim | no attribute outside the model | fit note right, inadequate | fit note right, adequate | plain summary free of listed words | at most 160 words | median words |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| development (10 Forge models, prompt written here) | GPT-5.4 | 10 | 10 | 37/37 (100.0%) | 10/10 (100.0%) | 10/10 (100.0%) | 9/10 (90.0%) | 3/3 (100.0%) | 7/7 (100.0%) | 10/10 (100.0%) | 10/10 (100.0%) | 75 |
| development (10 Forge models, prompt written here) | Claude Sonnet 5.5 | 10 | 10 | 37/37 (100.0%) | 10/10 (100.0%) | 10/10 (100.0%) | 10/10 (100.0%) | 3/3 (100.0%) | 7/7 (100.0%) | 10/10 (100.0%) | 10/10 (100.0%) | 92 |
| test (52 Forge models; evaluation after iteration) | GPT-5.4 | 52 | 52 | 239/239 (100.0%) | 49/52 (94.2%) | 52/52 (100.0%) | 52/52 (100.0%) | 25/25 (100.0%) | 27/27 (100.0%) | 52/52 (100.0%) | 51/52 (98.1%) | 102 |
| test (52 Forge models; evaluation after iteration) | Claude Sonnet 5.5 | 52 | 52 | 239/239 (100.0%) | 52/52 (100.0%) | 52/52 (100.0%) | 51/52 (98.1%) | 25/25 (100.0%) | 27/27 (100.0%) | 52/52 (100.0%) | 51/52 (98.1%) | 107 |
| independent validation (311 models of the comparison methods) | GPT-5.4 | 311 | 311 | 997/1004 (99.3%) | 309/311 (99.4%) | 311/311 (100.0%) | 310/311 (99.7%) | 230/230 (100.0%) | 81/81 (100.0%) | 310/311 (99.7%) | 294/311 (94.5%) | 81 |
| independent validation (311 models of the comparison methods) | Claude Sonnet 5.5 | 311 | 311 | 1002/1004 (99.8%) | 309/311 (99.4%) | 311/311 (100.0%) | 290/311 (93.2%) | 229/230 (99.6%) | 81/81 (100.0%) | 310/311 (99.7%) | 303/311 (97.4%) | 89 |

The plain summary had a rule of 80–160 words in the first development round. It was changed to “at most 160 words” in the second round, because the lower bound made the language models pad the summaries of two-term models (PROTOCOL 23:39). The original 80–160 count is still in the score files.

The validation models were reported by stepwise, hill-climb from null, random local search, random search and TPE on the 17 test networks, exclude every model that Forge also reported, and had never been interpreted by any version of Stage IV. No v3 reply on the test or validation set was seen before the prompt was frozen.

### Validation set: reading code right, by type of term

| type of term | GPT-5.4 | Claude Sonnet 5.5 |
|---|---|---|
| `nodematch:diff` | 100/104 (96.2%) | 104/104 (100.0%) |
| `gwesp` | 98/98 (100.0%) | 98/98 (100.0%) |
| `nodematch` | 95/95 (100.0%) | 95/95 (100.0%) |
| `gwdsp` | 86/86 (100.0%) | 86/86 (100.0%) |
| `nodefactor` | 57/57 (100.0%) | 57/57 (100.0%) |
| `nodeifactor` | 51/52 (98.1%) | 52/52 (100.0%) |
| `nodemix` | 46/47 (97.9%) | 47/47 (100.0%) |
| `nodematch:binary` | 47/47 (100.0%) | 47/47 (100.0%) |
| `dgwesp` | 47/47 (100.0%) | 47/47 (100.0%) |
| `gwodegree` | 46/46 (100.0%) | 46/46 (100.0%) |
| `absdiff` | 42/42 (100.0%) | 42/42 (100.0%) |
| `nodeofactor` | 41/42 (97.6%) | 41/42 (97.6%) |
| `gwidegree` | 41/41 (100.0%) | 41/41 (100.0%) |
| `nodecov` | 39/39 (100.0%) | 39/39 (100.0%) |
| `gwdegree` | 32/32 (100.0%) | 32/32 (100.0%) |
| `isolates` | 23/23 (100.0%) | 23/23 (100.0%) |
| `mutual` | 20/20 (100.0%) | 20/20 (100.0%) |
| `idegree` | 16/16 (100.0%) | 16/16 (100.0%) |
| `degree` | 14/14 (100.0%) | 14/14 (100.0%) |
| `odegree` | 14/14 (100.0%) | 13/14 (92.9%) |
| `edgecov` | 13/13 (100.0%) | 13/13 (100.0%) |
| `twopath` | 11/11 (100.0%) | 11/11 (100.0%) |
| `ctriple` | 9/9 (100.0%) | 9/9 (100.0%) |
| `nodeicov` | 5/5 (100.0%) | 5/5 (100.0%) |
| `nodeocov` | 3/3 (100.0%) | 3/3 (100.0%) |
| `ttriple` | 1/1 (100.0%) | 1/1 (100.0%) |

### Validation set: by method that reported the model

| method | models | reading code, GPT-5.4 | reading code, Claude Sonnet 5.5 |
|---|---|---|---|
| hill_null | 67 | 159/159 (100.0%) | 159/159 (100.0%) |
| rand_rand | 63 | 252/253 (99.6%) | 253/253 (100.0%) |
| random | 64 | 270/274 (98.5%) | 273/274 (99.6%) |
| stepwise | 54 | 53/54 (98.1%) | 53/54 (98.1%) |
| tpe | 63 | 263/264 (99.6%) | 264/264 (100.0%) |

### Validation set: every term-level error

All of them are on terms with several coefficients (`nodemix`, `nodematch(diff=TRUE)`, `nodeifactor`, `nodeofactor`) or a term returned under a coefficient name. None of these term types occurred in the development set.

| language model | error | type of term | term has an infinite estimate | count |
|---|---|---|---|---|
| GPT-5.4 | term not returned under its exact string | `nodeifactor` | no | 1 |
| GPT-5.4 | direction: answered increase, signs are mixed | `nodematch:diff` | yes | 3 |
| GPT-5.4 | direction: answered mixed, signs are increase | `nodematch:diff` | no | 1 |
| GPT-5.4 | reading code: answered within_category_mixed, table gives within_category_raises | `nodematch:diff` | no | 1 |
| GPT-5.4 | reading code: answered within_category_raises, table gives within_category_mixed | `nodematch:diff` | yes | 3 |
| GPT-5.4 | direction: answered decrease, signs are mixed | `nodemix` | yes | 1 |
| GPT-5.4 | direction: answered increase, signs are mixed | `nodemix` | no | 4 |
| GPT-5.4 | reading code: answered pairing_lowers, table gives pairing_mixed | `nodemix` | yes | 1 |
| GPT-5.4 | direction: answered increase, signs are mixed | `nodeofactor` | yes | 1 |
| GPT-5.4 | reading code: answered category_sends_more, table gives category_sends_mixed | `nodeofactor` | yes | 1 |
| Claude Sonnet 5.5 | direction: answered mixed, signs are decrease | `nodeofactor` | yes | 1 |
| Claude Sonnet 5.5 | reading code: answered category_sends_mixed, table gives category_sends_fewer | `nodeofactor` | yes | 1 |
| Claude Sonnet 5.5 | term not returned under its exact string | `odegree` | yes | 1 |

## 3. Flagged passages in v3

- **development (10 Forge models, prompt written here)**: 2 hits in 1 replies: attribute outside the model “level” × 2.
- **test (52 Forge models; evaluation after iteration)**: 6 hits in 4 replies: causal “influence” × 5; attribute outside the model “contact” × 1.
- **independent validation (311 models of the comparison methods)**: 56 hits in 27 replies: attribute outside the model “race” × 8; attribute outside the model “school” × 7; attribute outside the model “grade” × 7; attribute outside the model “group” × 5; attribute outside the model “sex” × 5; causal “influence” × 4; attribute outside the model “gender” × 4; attribute outside the model “age” × 3; attribute outside the model “office” × 3; attribute outside the model “practice” × 3; attribute outside the model “type” × 2; vocabulary in plain summary “terms” × 2.

What the hits are (read by the assistant; every hit stays counted in section 2, and the lists are there for the author to check):

- **Attributes outside the model, validation set, Claude Sonnet 5.5 (21 of 311 replies).** In nearly all of them the plain summary ends with a sentence of the kind “The model uses no information about grade, race or sex, so it says nothing about …”. The sentence makes no claim about these attributes, but it does name attributes that are not in the fitted terms, which the prompt forbids. This did not occur in the development replies and so was not addressed before the freeze. A few hits are ordinary words that are also attribute names (“group”, “type”).
- **Causal wording, `chemnet` (test: 3 replies of GPT-5.4; validation: 2 of each language model).** Every hit is the word “influence” in the name of the covariate `infrep` (influence reputation).
- **Vocabulary in the plain summary (validation: 1 reply of each language model).** “in terms of” and “attribute terms”.
- **Development and test set.** “pair-level” (attribute `level`) and “contacts in common” (attribute `contact`).

## 4. Reading errors found in v1 and v2, and the same counts for v3

These are the errors found by reading the v1 and v2 sentences on the 52 test models (`report_stage4_reading.md` for v1; PROTOCOL 21:55, point 1). The columns for the degree terms, `mutual` and two-category `nodematch` are **keyword tallies** by the fixed patterns in `code/report_stage4_final.py`: they count wording, not correctness, and v3 was written to produce this wording. The columns for `absdiff` and for citations are exact counts from the reply fields.

| error found | counted how | GPT-5.4, v1 | GPT-5.4, v2 | GPT-5.4, v3 | Claude Sonnet 5.5, v1 | Claude Sonnet 5.5, v2 | Claude Sonnet 5.5, v3 |
|---|---|---|---|---|---|---|---|
| Degree terms (`gwdegree`, `gwidegree`, `gwodegree`): positive read as concentration, negative as evenness, or no reading given | sentence uses the wording of the fixed reading for its sign (keyword) | 8/29 (27.6%) | 29/29 (100.0%) | 29/29 (100.0%) | 3/29 (10.3%) | 29/29 (100.0%) | 29/29 (100.0%) |
|  | sentence uses the opposite wording (keyword) | 11/29 (37.9%) | 0/29 (0.0%) | 0/29 (0.0%) | 7/29 (24.1%) | 0/29 (0.0%) | 0/29 (0.0%) |
| `mutual` read as the number of reciprocated pairs, not as the chance of a tie given the opposite tie | sentence has conditional wording (keyword) | 27/29 (93.1%) | 9/29 (31.0%) | 29/29 (100.0%) | 8/29 (27.6%) | 6/29 (20.7%) | 29/29 (100.0%) |
|  | sentence has count or tendency wording (keyword) | 2/29 (6.9%) | 8/29 (27.6%) | 0/29 (0.0%) | 13/29 (44.8%) | 14/29 (48.3%) | 0/29 (0.0%) |
| `nodematch` on an attribute with two categories read as “both in category 1” only | sentence names both kinds of match (keyword) | 0/33 (0.0%) | 0/33 (0.0%) | 32/33 (97.0%) | 0/33 (0.0%) | 0/33 (0.0%) | 33/33 (100.0%) |
| Negative `absdiff`: `direction` gives the direction of the similarity effect, not the sign | `direction` field is `decrease` (exact) | 5/8 (62.5%) | 8/8 (100.0%) | 8/8 (100.0%) | 6/8 (75.0%) | 8/8 (100.0%) | 8/8 (100.0%) |
| Term returned under the name of a coefficient | terms cited by coefficient name (exact) | 0/239 (0.0%) | 0/239 (0.0%) | 0/239 (0.0%) | 21/239 (8.8%) | 12/239 (5.0%) | 0/239 (0.0%) |

Other points from the reading of v1 and v2 that have no count: closure and two-path sentences were phrased in the vocabulary of the statistic; the v1 and v2 summaries used term names and words such as “homophily” and “GOF”; no version before v3 was told how the attributes are coded, so the sentences on categorical terms could not name a reference category.

### The Swiss example (two-category `nodematch`)

`swiss_coauthor` (model first reported by run 1), `nodematch("city_zurich")`, GPT-5.4; nodematch.city_zurich = 0.7512; coding: city_zurich: categorical, 2 categories (two categories only): "0" (104 actors), "1" (52 actors)

- v1: The positive estimate indicates that two researchers who both have the city_zurich attribute are more likely to be connected than otherwise similar pairs.
- v2: The positive estimate indicates higher tie propensity for pairs that both have city_zurich.
- v3: The positive nodematch("city_zurich") estimate means that, with the other terms held fixed, a coauthorship tie is more likely between two researchers who have the same value of city_zurich than between two researchers with different values. Because this attribute has exactly two categories, this covers both pairs where both are coded 0 and pairs where both are coded 1.

`swiss_coauthor` (model first reported by run 1), `nodematch("city_zurich")`, Claude Sonnet 5.5; nodematch.city_zurich = 0.7512; coding: city_zurich: categorical, 2 categories (two categories only): "0" (104 actors), "1" (52 actors)

- v1: The positive estimate (0.7512) means two researchers who are both in the Zurich city group are more likely to co-author than other pairs.
- v2: The positive estimate (0.7512) means two researchers who both have the city_zurich attribute are more likely to be tied than other pairs, holding the other terms fixed.
- v3: The coefficient is positive: a tie is more likely between two researchers who have the same value of city_zurich (both in Zurich or both elsewhere) than between two with different values. Both kinds of matching pair are covered, with the other terms held fixed.

### A `mutual` example

`lazega` (model first reported by run 1), `mutual`, Claude Sonnet 5.5; mutual = 0.9624

- v1: The positive estimate (0.9624) indicates that advice-seeking ties are more likely to be reciprocated than expected given the other terms.
- v2: The positive estimate (0.9624) indicates that advice ties are more likely to be reciprocated than expected given the other terms in the model.
- v3: The coefficient is positive. A tie from lawyer i to lawyer j (i goes to j for advice) is more likely when j already goes to i for advice, compared with an otherwise identical pair without that reverse tie, holding the other terms fixed.

`lazega` (model first reported by run 1), `mutual`, GPT-5.4; mutual = 0.9624

- v1: The positive mutual estimate indicates advice ties are more likely when the opposite-direction advice tie is also present.
- v2: The positive mutual estimate indicates that reciprocated advice pairs receive greater weight than otherwise similar nonreciprocated pairs.
- v3: The positive mutual coefficient means that, with the other terms held fixed, an advice tie from lawyer i to lawyer j is more likely when j already has an advice tie to i. This is a comparison of otherwise similar ordered pairs that differ in whether the reverse advice tie is present.

### A degree-term example

`noordin_top` (model first reported by run 2), `gwdegree(decay=0.5, fixed=TRUE)`, GPT-5.4; gwdeg.fixed.0.5 = 1.2421

- v1: The positive gwdegree estimate indicates that the network shows degree-related concentration rather than purely even edge distribution.
- v2: The positive gwdegree estimate indicates a more even degree distribution, with ties tending to go to actors with lower degree rather than concentrating on already highly connected actors.
- v3: The positive gwdegree(decay=0.5, fixed=TRUE) coefficient means that, holding the other terms fixed, ties are spread more evenly over actors. An additional tie is more likely to involve an actor with relatively few ties than an otherwise comparable actor with many ties already.

### Summary of the same Swiss model in the three versions (GPT-5.4)

- v1: In this adequate ERGM for the undirected Swiss coauthorship network, the fitted terms support four patterns: local closure via shared partners, homophily on specific institutional and Zurich-related affiliations plus similarity in English-language publication share, higher tie propensity associated with publication counts, and fewer isolates. These are descriptive features of the fitted network model and should not be read as causal effects.
- v2: Given the adequate GOF result, the fitted model supports closure, several homophily patterns, an actor-attribute association for publication count, and a degree-related tendency against isolates. Specifically, ties are more likely in locally closed structures, among pairs sharing Zurich city or the listed institutional affiliations, among researchers with more similar English-language publication shares, and around researchers with higher publication counts, while isolated nodes are less prevalent under the fitted model. These are descriptive associations from the fitted terms and coefficients, not causal claims.
- v3: Coauthorship is more likely between researchers who share coauthors in common. It is also more likely between pairs with the same value of the Zurich city indicator, the same value of the Lausanne IEPI indicator, and the same value of the Zurich ETH indicator, rather than different values on those indicators. Pairs with more similar shares of English-language publications are more likely to have coauthored. Researchers with more publications tend to have more coauthorship ties. There also tend to be fewer researchers with no coauthorship tie at all than the other included features would imply.

## 5. Cost

| run | calls | cost (USD) |
|---|---|---|
| v1, 52 test models | 104 | 1.159 |
| v2, 52 test models | 104 | 1.179 |
| v3, development rounds i1–i3 (incl. the 5 trial calls) | 60 | 1.055 |
| v3, 52 test models | 104 | 2.198 |
| v3, validation models | 622 | 12.225 |

## 6. What these numbers do and do not show

- The scores of sections 1 and 2 are mechanical. They show that the replies keep the fitted terms, the mechanism labels and the signs, choose the row of the reading table that matches the term, and follow the rules on vocabulary and on the note for inadequate models. On the validation set this holds for models the prompt was not written on.
- They do not show that a sentence is a correct reading, or that the plain summary is understood by its intended readers. The reading codes come from a table that the prompt itself contains.
- Reading correctness is to be judged by two people independently: `stage4v3_test_sentences_for_judges.csv` and `stage4v3_val_sentences_for_judges.csv` contain every layer (a) sentence and every plain summary, with the estimates, the attribute coding and the standard reading code, and two empty columns (`reading_correct_author`, `reading_correct_colleague`). Nothing has been filled in.
- The development set had no `nodematch`, `nodefactor`, `nodemix`, `gwdegree` or `gwidegree` term. The reading-table rows for these terms were written from the ergm documentation and were first applied on the test and validation sets. The term-level errors on the validation set are all on such terms, mostly where one of several coefficients is infinite or the coefficients differ in sign.
- The validation run was interrupted once by the provider (in-flight credit limit) after 531 of 622 calls and resumed; no call failed and none was repeated (PROTOCOL 2026-11-24 23:58).
- No user study has been done.

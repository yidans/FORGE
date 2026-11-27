# Stage IV: a reading of the errors and of the sentences (2026-11-24)

**This note is about prompt version v1.** It led to version v2 (PROTOCOL change log 2026-11-24 20:00); the v2 sentences on the degree terms are in `stage4v2_gwdegree_sentences.csv` and are judged by the author, not here.

This note goes with `report_stage4.md` (v1 rows; the v1-only report is `report_stage4_v1.md`). Nothing here is part of the scoring fixed before the calls (PROTOCOL change log
2026-11-24 19:45, point 4). The counts in sections 1 and 2 come from the stored replies; section 3 is one person's reading
of the sentences (the assistant's, not a rater study) and should be checked before it is used in the paper.

## 1. Where the scored errors come from

- **Mechanism labels**: no error for either language model (52 of 52 models, 239 of 239 terms where the term was returned).
- **Terms cited by coefficient name (Claude Sonnet 5.5 only)**: 21 of 239 terms were returned under the name of the coefficient
  (for example `gwesp.OTP.fixed.0.5`, `nodematch.grade`, `odegree0`) instead of the supplied term string
  (`gwesp(decay=0.5, fixed=TRUE)`, `nodematch("grade")`, `odegree(0)`), in 9 of 52 models. The scoring counts these as not
  covered, so they also lower Sonnet's per-term direction and label figures. The earlier version of this evaluation found the
  same behaviour. GPT-5.4 cited every term exactly.
- **Direction, term returned exactly**: 5 errors (GPT-5.4 3, Sonnet 2), all on `absdiff` terms with a negative coefficient.
  In all five the sentence states the negative sign correctly and reads it as more ties between similar actors; the
  `direction` field says `increase`, that is, the direction of the homophily effect and not of the coefficient. The prompt
  asked for "the coefficient direction" without defining it for this case. By the fixed rule these are errors; they are
  not misreadings of the estimate. The per-mechanism direction errors (GPT-5.4 7, Sonnet 6 of 184) have two
  sources: 8 are on `homophily` where an `absdiff` term is involved (the same issue), and 5 are on `degree` in models with
  both `gwodegree` and `odegree(0)`, where both coefficients are positive and the answer says `mixed`.

## 2. Form of the sentences

- Every returned term has one sentence. Median length 21 words (GPT-5.4) and 23 words (Sonnet 5.5); the summaries have
  a median of about 60 words.
- GPT-5.4 names the ERGM term in the sentence for part of the terms (`nodematch` in 23 % of sentences, `gwesp` in 18 %);
  Sonnet 5.5 rarely does (1 %) and quotes the estimate instead.
- Every summary of a model that is not adequate mentions the poor goodness of fit (as the prompt requires).

## 3. Reading of the sentences by kind of term (not scored)

- **Reciprocity, homophily (`nodematch`, `absdiff`), actor attributes, dyadic covariates, `odegree(0)`, `isolates`**: the
  sentences say in the language of the network what the estimate means ("advice ties are more likely between lawyers in
  the same office"). These read well and I found no wrong statement in the sample I read.
- **Closure and two-path terms (`gwesp`, `gwdsp`, `twopath`)**: correct in direction, but often phrased in the vocabulary of
  the statistic ("edgewise shared-partner closure configurations"), which an applied reader has to translate.
- **Geometrically weighted degree terms (`gwdegree`, `gwidegree`, `gwodegree`; 29 terms, 20 positive and 9 negative)**:
  this is where the sentences fail. All 58 sentences are in `stage4_gwdegree_sentences.csv`.
  - GPT-5.4: 22 of 29 sentences read a positive estimate as more concentration of ties on some actors, or a negative
    estimate as less concentration. With the decay fixed, the usual reading is the opposite: a positive coefficient
    makes a tie on a low-degree actor more likely than on a high-degree actor (a more even degree distribution), a
    negative one indicates centralisation (Hunter 2007; Levy 2016, "gwdegree: improving interpretation of
    geometrically-weighted degree estimates"). The other 7 sentences say only that there is "a degree-related tendency".
  - Sonnet 5.5: most sentences decline to give a reading ("hard to interpret on its own"); one gives the usual reading
    (`swiss_coauthor`, rep3), and a few go the same way as GPT-5.4.
  - The sign of the coefficient is reported correctly in all of them, so the scores do not show this.

## What follows for the paper

The automatic scores support one statement: given the terms and estimates of a fitted model, both language models keep
the terms, the mechanism labels and the coefficient signs (GPT-5.4 almost without exception; Sonnet 5.5 sometimes cites a
coefficient name in place of the term). They do not support a statement that the interpretations are reliable as
plain-language readings: for the degree terms they are not. An evaluation of usefulness by people who use ERGMs has not
been done.

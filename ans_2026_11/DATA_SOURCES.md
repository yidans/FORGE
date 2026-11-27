# Network sources and preprocessing

These descriptions follow Section S3.2 of the current Supplementary Material. Full bibliographic entries are in `ans_paper_2026_11/references.bib`. This package retains the exact processed analysis inputs, rather than substituting later downloads or alternative versions.

| Study networks | Source | Analysis relation or preprocessing |
|---|---|---|
| Kapferer tailor shop; Florentine families | `ergm` package | Work interaction; marriage ties. Florentine business ties are retained as a dyadic covariate. |
| Krackhardt managers | `concorR` | Advice network; friendship and formal reporting relations are dyadic covariates. |
| Glasgow s50 | `RSiena` | First friendship measurement. |
| Faux Mesa, Desert, Dixon and Magnolia High | `ergm` | Distributed model-based friendship networks. Dixon retains its original directed form. |
| Lazega advice | `ergm.multi` | Advice among 71 lawyers; co-work and friendship are dyadic covariates. |
| Lazega partners | `Bergm`; Lazega law-firm data | Collaboration among the 36 partners, with 115 undirected ties. |
| Manufacturing e-mail; Enron e-mail | `networkDynamicData` | Binary static e-mail relations used in the recorded analysis. |
| Noordin Top | Roberts and Everton data | Recorded communication network; preprocessing is retained in the analysis inputs. |
| Zachary karate club; UK faculty | `igraphdata` | Karate interaction and eventual faction; binarized UK faculty friendship. |
| van de Bunt students | `networkDynamicData` | Last measurement; ratings of friend or best friend form a tie. |
| Chemicals policy; Swiss political scientists | `btergm` | Information exchange with three dyadic covariates; co-authorship with a tie for any joint publication. |
| Add Health community 3 | `amen` | A tie for any friendship nomination. |
| French political blogs | `sand` | Distributed political-blog network. |
| McFarland classroom 508 | `NetData` | First-semester friendship nominations in classroom 508. |
| Caltech36 | Facebook100 data | Processed Caltech friendship network. |
| Email-Eu-core | Stanford Large Network Dataset Collection | Binary e-mail relation. |
| CollegeMsg | Stanford Large Network Dataset Collection | Messages aggregated over time into a static sender-to-recipient relation. |
| Bitcoin Alpha | Stanford Large Network Dataset Collection | Rating relation, without rating value, sign or timestamp. |
| Twitch RU | Stanford Large Network Dataset Collection | Mutual friendships. |

In the seven second-batch networks, missing categorical values form a separate category; numeric attributes with missing values are omitted. Other preprocessing details, reference models and attribute definitions are recorded in the Supplementary Material, JSON contexts and preparation scripts.

## Generated data

Synthetic-network truth files are in `experiments/ans_2026_11/data/`. `code/gen_synthetic.R` and `code/gen_synthetic3.R` contain the generators. The stored contexts distinguish neutral, consistent and misleading descriptions. The graphs were generated before this package was assembled; none was simulated again for the export.

## Attribution and original terms

Third-party networks are attributed to their original authors and distributors. Source-package inputs and accompanying documentation are retained under `experiments/ans_2026_11/data/external/` where available. The FORGE software license does not replace the terms of those third-party materials.

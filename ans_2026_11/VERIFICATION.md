# Verification performed while preparing this artifact

- All 565 exported node and edge CSV pairs match the actor and tie counts in the independently recorded JSON contexts.
- Node identifiers and edge endpoints are in range, no loop or duplicate edge was found, and all nine dyadic-covariate layers were retained.
- Recomputed main results contain 1,020 run/budget rows; all required final evaluations are available.
- At 12 fits the adequate-run counts are 39, 13, 10, 21, 24 and 25, for Forge, forward selection, hill climbing, random local search, random sampling and TPE respectively (85 runs per method).
- Neutral-description exact recovery is 47 for Forge, 33 for forward selection, 31 for hill climbing, 18 for TPE, 16 for LLM proposals with random revisions, and 9 for random local search and random sampling (60 networks per method).
- All 9,183 reported-call files referenced by the existing manifest are present. The separate superseded-call archive contains 2,980 records.
- A credential-pattern scan of the source code and textual data and results found no matching API tokens. Credentials, scheduler logs and error.txt files were not copied into the artifact.
- The graph export and summary reproduction used saved data only. No networks were regenerated, no new model fit was performed and no external LLM call was made.

The existing manifest and original result identifiers are retained. No additional content hashes, release contracts or baseline files were introduced.

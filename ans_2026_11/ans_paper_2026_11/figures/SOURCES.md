# Sources of the data figures

Paths are relative to `experiments/ans_2026_11/` unless they start with `figures/`. Drawn by `scripts/make_figures.py`.

| figure | source file | part | content |
|---|---|---|---|
| `fig_efficiency` | `analysis/figures/anytime_curves.json` | keys `synthetic`, `real` | (a) exact recovery by number of fits, 60 simulated networks; (b) adequate reported models by number of fits, ten test networks |
| `fig_networks` | `analysis/report_batch2.md` | 532-572 | 17 test networks, 12 fits: adequate runs and mean ranks (the cells of Table tab_real) |
| `fig_roles` | `analysis/recovery_syntest_budget.md`; `analysis/recovery_syntest.md`; `analysis/stage3_acceptance.md`; `analysis/figures/anytime_curves.json` | section 3 (from line 93); first code block; rows for the 120-actor networks under the neutral description (second table from line 19); key `synthetic` | (a) exact recovery after 7 and 12 fits for three variants, with Wilson 95% intervals at 12 fits; (b) accepted and fitted revisions by type, guided and random; (c) networks whose model contains an unrelated attribute at the first proposal, after 7 and after 12 fits, by description and with random revisions; (d) exact recovery by description at the first proposal, after 7 and after 12 fits, with the best method without a language model |
| `fig_case` | `carc_results/main/lazega_partners/forge3/rep1/trajectory.jsonl`; `figures/data/lazega_partners_network.json`, `lazega_partners_layout.json`, `lazega_run1_gof_sim.json` (written by `scripts/lazega_gof_sim.R`), `lazega_run1_final_eval.json` (rows of `analysis/reeval_long_s1/s2.jsonl` and `reeval_long_refs_s1/s2.jsonl`) | 12 lines; whole files | (a) observed network; (b) BIC of each fitted model, first Forge run; (c) observed and simulated distributions (500 networks from the reported model); (d) estimates of the published specification and of the reported model, final evaluation, seed set 1 |

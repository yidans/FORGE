# Sources of the generated tables

Paths are relative to `experiments/ans_2026_11/`. Line numbers refer to the files as they were when `scripts/make_tables.py` last ran.

| table | source file | lines | part |
|---|---|---|---|
| `tab_networks` | `data/contexts/<network>.json` | fields basic, admissible_terms | one file per network |
| `tab_synthetic` | `analysis/recovery_syntest_budget.md` | 7-30 | section 1 |
| `tab_descriptions` | `analysis/recovery_syntest.md` | 6-13 | first code block |
| `tab_real` | `analysis/report_batch2.md` | 538-572; 553-559; 575-586 | 17 networks, 12 fits: cells; mean ranks (scored networks); mean ranks (all 17) |
| `tab_real` | `analysis/test17_summary.md` | 60 | check of the totals |
| `tab_budget` | `analysis/budget_evidence.md` | 25; 155-161 | total row; fits needed (test networks) |
| `tab_ablation` | `analysis/recovery_syntest_budget.md` | 93-105 | section 3 |
| `tab_ablation` | `analysis/ablation_llm_rand_real.md` | 23; 41 | rows 'all', test networks, 7 and 12 fits |
| `tab_overlap` | `analysis/rq4_mechanisms.md` | 134-137 | summary, level 1 |
| `tab_overlap` | `analysis/rq5_anonymized.md` | 152-156; rows 'all five' | summary level 1; adequate at 12 fits |
| `tab_overlap` | `analysis/rq5_anonymized_origseeds.md` | 154-158; rows 'all five' | summary level 1; adequate at 12 fits |
| `tab_cost` | `analysis/test17_summary.md` | 201-207 | section 6 |
| `tab_cost` | `analysis/budget_evidence.md` | 291 | simulated networks |
| `tab_large` | `analysis/report_main.md` | 127-133 | large networks, 7 fits |
| `tab_sensitivity` | `analysis/test17_summary.md` | 100-125; 175 | section 3a, rows with b = 12; section 4, 12 fits, 15% |
| `tab_sensitivity` | `analysis/pbic_summary.md` | 64-89 | section 2, rows with 12 fits and PBIC, scored networks |
| `tab_llm` | `analysis/development/model_selection_2026-11-12.txt` | 2-5 | one row per model |
| `tab_case` | `analysis/coefficients_final_models.csv` | network lazega_partners, fits 12, spec 393e1e933ea4e05f (Forge), 8abf6fabc9ba0edb (stepwise) | estimate_s1, se_s1, bic |
| `tab_case` | `analysis/reeval_long_refs_s1.jsonl, _s2.jsonl` | network lazega_partners | published specification |
| `tab_sonnet` | `analysis/report_sonnet55.md` | 9-13; 15-22; 199; 187; 59-65; 125-131 | synthetic recovery; adequate runs; mean ranks at 12 fits |

`tab_terms` (hand-written, 2026-11-26): term families and mechanism labels from `experiments/ans_2026_11/code/run_stage4.py` (LABELS); statistics and readings condensed from READING_TABLE in `code/run_stage4_v3.py`; library contents from `code/build_library.R` and `data/contexts/*.json`.

# FORGE: data, code and recorded experiments

Companion materials for **Forge: Exploring network formation with large language models and exponential random graph models (ERGMs)**, by Yidan Sun and Mayank Kejriwal, University of Southern California.

This local package was assembled from the November 2026 `ans-p5` study and the current manuscript. It contains the exact processed networks, search trajectories, independent evaluation records, prompts and logged language-model replies. The Zenodo DOI has not yet been assigned.

## Start here

- `data_exports/networks/<network_id>/`: readable node and edge CSV files, attribute descriptions, domain descriptions, term libraries and dyadic-covariate layers.
- `derived/network_catalog.csv`: all 565 network/context files, their sizes, study groups, truth tables and original RDS paths.
- `derived/main_test_runs.csv`: 1,020 rows, covering the 17 test networks, six methods, five repetitions and both budgets (7 and 12 fits). The same run contributes a row at each budget.
- `derived/main_test_totals.csv`: adequate and usable run counts by method and budget.
- `derived/synthetic_test_runs.csv`: recorded recovery outcomes for the main 120-actor simulated-network comparison, by description, method and fitting budget.
- `derived/main_comparison_recomputed.md`: the main comparison recalculated from the stored trajectories and final evaluations.
- `DATA_SOURCES.md`: network sources and preprocessing.
- `DATA_DICTIONARY.md`: field meanings and graph reconstruction conventions.

The 565 files comprise 26 named study networks (4 development, 17 test and 5 large), 5 anonymized versions and 534 synthetic files. Description variants can share the same underlying simulated network; **565 is not the number of independent networks in the paper**. The main simulation comparison uses 60 underlying 120-actor networks under three descriptions. The available truth tables also retain the additional simulated networks and the 500-actor set.

## Reproduce the recorded summaries

Use Python 3.10 or newer. The original cluster jobs used Python 3.11.9. Install the packages in `requirements.txt` as needed, then run from this directory:

```bash
python reproduce.py --output reproduced
```

This reads saved records and writes CSV summaries. It does not call an external API, run MCMC, change the experiment settings or modify the original data. Recalculation in this package gives the following adequate-run totals at 12 fits, out of 85 runs per method:

| Method | Adequate runs |
|---|---:|
| Forge | 39 |
| Forward selection | 13 |
| Hill climbing | 10 |
| Random local search | 21 |
| Random sampling | 24 |
| TPE | 25 |

Under neutral descriptions, exact recovery is 47/60 for Forge, 33/60 for forward selection and 16/60 for language-model proposals followed by random revisions. Every main-comparison reported model that requires a final evaluation has both seed blocks available.

## Re-export the networks

The original processed graphs are `network` objects in `experiments/ans_2026_11/data/networks/*.rds`. Their matching JSON contexts are in `data/contexts/`. To recreate the readable exports:

```bash
Rscript export_networks.R
```

This needs R with `network` and `jsonlite`. Local export verification used R 4.3.1, network 1.19.0 and jsonlite 1.8.7. The original CARC fitting jobs used R 4.4.3; the recorded protocol and result files document the experimental settings and ERGM versions. The fitting implementation uses `ergm`; 4.9.0 is the version documented for this study.

Node order, actor attributes, binary ties and dyadic covariates are preserved. CSV node IDs are 1-based and refer to the same vertex order as the RDS object. Each undirected edge is listed once. A missing entry in a sparse covariate-layer CSV means zero; an explicitly empty value means NA. The exported metadata records each layer's dimension.

## Experiment records and prompts

`experiments/ans_2026_11/` retains the original directory layout used by the code:

- `config.json`, `PROTOCOL.md`: settings and the dated history of the experimental design.
- `code/`: fitting, search, all comparison methods, simulation generators, interpretation prompts and analysis scripts.
- `data/`: processed RDS graphs, JSON contexts, generating models and coefficients, reference models, anonymization mapping and source-package inputs.
- `runs/ans-p5/`: laptop experiments and post-fit interpretation calls.
- `carc_results/`: cluster search trajectories and summaries, including additional budgets and language-model comparisons.
- `analysis/`: final evaluation records, numerical reports, model coefficients and Stage IV scoring outputs.
- `zenodo/`: the pre-existing complete LLM-call archives, their manifest and field documentation.

All **9,183 reported-run LLM calls** are present in their original run paths as well as the existing reported-call archive. **2,980 superseded calls** are kept separately in `zenodo/forge_llm_calls_superseded.tar.gz`; these are not used as the current paper's results. The existing manifest and its identifiers are retained. Prompt wording and replies were not regenerated. Scheduler logs, `error.txt` files, API credential files, Python bytecode and the working evaluation cache are omitted.

The main comparison uses the existing adequacy-then-BIC ranking rule and `S_eval-L` results. The earlier evaluation, sensitivity analyses and development results remain separately labeled in the recorded reports. Full new fitting or live LLM runs are optional and computationally expensive; the supplied `code/run_search.py --help` describes the existing interface. A live LLM run requires the user's own `OPENROUTER_API_KEY`. No paid calls were made to assemble this package.

## Manuscript and figures

`ans_paper_2026_11/` contains the current LaTeX sources, references, tables, figures, rendering scripts, and compiled reading PDFs. `tables/SOURCES.md`, `figures/SOURCES.md` and the two `NUMBERS_*.md` files map paper outputs to recorded data. From the artifact root:

```bash
python ans_paper_2026_11/scripts/make_figures.py
python ans_paper_2026_11/scripts/make_fig_overview.py
```

The architecture figure retains its original vector artwork; its patch script and input PDF are included in the paper directory. The manuscript template files are included for compilation with pdfLaTeX/BibTeX.

## GitHub publication

This artifact is published in [yidans/FORGE](https://github.com/yidans/FORGE/tree/main/ans_2026_11). The complete downloadable ZIP is attached to the [November 2026 data-and-code release](https://github.com/yidans/FORGE/releases/tag/ans-2026-11-27). The historical root-level implementation and its [original README](https://github.com/yidans/FORGE/blob/main/docs/README_legacy.md) are retained. The separate [forge-demo](https://github.com/yidans/forge-demo) repository contains the interactive demonstration and its earlier evaluation. Use this November `ans-p5` directory for the current study.

## Attribution

The included MIT `LICENSE` applies to FORGE software and associated documentation. Third-party networks and source-package files retain their original terms and attributions; see `DATA_SOURCES.md` and the included source-package documentation. A `CITATION.cff` is supplied for the companion artifact. Add the assigned Zenodo DOI to the manuscript and citation metadata once the record is created.

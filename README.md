# Forge

**Forge: Exploring network formation with large language models and exponential random graph models (ERGMs)**  
Yidan Sun and Mayank Kejriwal, University of Southern California.

The current November 2026 study, its data and its reproducibility materials are in **[ans_2026_11/](ans_2026_11/)**.

- **[Download the complete data-and-code package](https://github.com/yidans/FORGE/releases/download/ans-2026-11-27/Forge_ANS_data_and_code_2026-11-26.zip)**
- [Artifact README and reproduction instructions](ans_2026_11/README.md)
- [Data sources and preprocessing](ans_2026_11/DATA_SOURCES.md)
- [Data dictionary](ans_2026_11/DATA_DICTIONARY.md)
- [Dataset catalog](ans_2026_11/derived/network_catalog.csv)
- [Readable node, edge and dyadic-covariate CSVs](ans_2026_11/data_exports/networks/)
- [Run-level main results](ans_2026_11/derived/main_test_runs.csv)
- [Experimental code](ans_2026_11/experiments/ans_2026_11/code/)
- [Recorded prompts and LLM logs](ans_2026_11/experiments/ans_2026_11/zenodo/LLM_LOGS_README.md)

## Reproduce the recorded results

```bash
git clone https://github.com/yidans/FORGE.git
cd FORGE/ans_2026_11
python -m pip install -r requirements.txt
python reproduce.py --output reproduced
```

This reads recorded search trajectories and independent evaluations without calling an LLM or fitting new models. At 12 fits, adequate-run totals are **39, 13, 10, 21, 24 and 25** for Forge, forward selection, hill climbing, random local search, random sampling and TPE, respectively (85 runs per method). With neutral descriptions, Forge exactly recovers the generating effects in **47 of 60** simulated networks.

The artifact contains 26 named study networks (4 development, 17 test and 5 large), anonymized variants and the simulated data. Its 565 network/context files include description variants of the same graphs and are not 565 independent networks. There are 9,183 logged calls from reported runs, with 2,980 superseded calls archived separately.

For RDS files, readable graph exports, figures, provenance and optional full reruns, see the [artifact instructions](ans_2026_11/README.md). The software license and third-party dataset attributions are documented there.

## Earlier implementation and demo

The earlier root-level benchmark implementation remains available; its [original README](docs/README_legacy.md) records that development stage. The interactive demonstration is maintained separately in [yidans/forge-demo](https://github.com/yidans/forge-demo).

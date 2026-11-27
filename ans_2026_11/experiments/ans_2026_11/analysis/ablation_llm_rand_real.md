# Forge against LLM start + random edits on the real networks (S_eval-L)

Post hoc (rules written before the run: `analysis/paper_summaries_spec_2026-11-17.md`, section A). Existing records only. `llm_rand` uses the same Stage I prompt as Forge and replaces Stage III by uniformly random single edits under the same acceptance rule. Five repetitions per method and network. Development networks are shown apart; `llm_rand` was not run on florentine and kapferer. Median BIC is over the adequate reported models that have a BIC; "–" with a non-zero adequate count means an adequate model without a BIC (a coefficient fixed at minus infinity, see posthoc_checks.md section 2).

Wilcoxon p-values: exact null distribution without a tie correction, which reproduces the values in `report_main.md`, `posthoc_checks.md` and `sensitivity.md`; the default of SciPy 1.15 handles tied differences differently and gives, for example, 0.051 instead of 0.064 for TPE at 12 fits on ten networks.

## Test networks (10)

### 7 fits

| network | Forge: usable | adequate | median BIC | LLM start + random edits: usable | adequate | median BIC | mean rank Forge | mean rank LLM start + random edits | pairs with both adequate | BIC difference, median (Forge − other) | Forge lower / equal / higher | same first Stage I candidate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lazega_partners | 5/5 | 5/5 | 502.0 | 5/5 | 5/5 | 515.4 | 3.2 | 8.4 | 5 | -13.4 | 5 / 0 / 0 | 5/5 |
| lazega | 5/5 | 0/5 | – | 5/5 | 0/5 | – | 8.6 | 12.4 | 0 | – | 0 / 0 / 0 | 4/5 |
| noordin_top | 5/5 | 5/5 | 1153.4 | 5/5 | 5/5 | 1169.1 | 5.1 | 6.9 | 5 | -2.4 | 3 / 1 / 1 | 4/5 |
| manufacturing_emails | 5/5 | 0/5 | – | 5/5 | 0/5 | – | 13.7 | 11.2 | 0 | – | 0 / 0 / 0 | 5/5 |
| enron_emails | 5/5 | 0/5 | – | 5/5 | 0/5 | – | 16.6 | 22.1 | 0 | – | 0 / 0 / 0 | 3/5 |
| faux_mesa | 5/5 | 5/5 | 1764.7 | 5/5 | 5/5 | 1769.5 | 3.0 | 8.4 | 5 | -4.8 | 5 / 0 / 0 | 2/5 |
| faux_dixon | 5/5 | 0/5 | – | 3/5 | 0/5 | – | 9.4 | 16.4 | 0 | – | 0 / 0 / 0 | 1/5 |
| faux_magnolia | 3/5 | 0/5 | – | 4/5 | 1/5 | 12312.0 | 19.4 | 9.7 | 0 | – | 0 / 0 / 0 | 1/5 |
| faux_desert | 4/5 | 4/5 | 2635.4 | 5/5 | 5/5 | 2681.0 | 9.3 | 6.2 | 4 | -32.2 | 3 / 0 / 1 | 0/5 |
| uk_faculty | 5/5 | 0/5 | – | 4/5 | 0/5 | – | 8.3 | 11.5 | 0 | – | 0 / 0 / 0 | 4/5 |
| **all** | **47/50** | **19/50** | | **46/50** | **21/50** | | **9.7** | **11.3** | **19** | **-8.3** | **16 / 1 / 2** | **29/50** |

Mean rank: the 35 runs of seven methods (Forge, LLM start + random edits, five baselines) ranked together per network under the 6c order (1 = best). Forge has the better / equal / worse mean rank than LLM start + random edits on 7 / 0 / 3 of 10 networks (two-sided Wilcoxon p = 0.232); on the 5 networks where one of the seven methods reaches an adequate model: 3 / 0 / 2 (p = 1.000).

### 12 fits

| network | Forge: usable | adequate | median BIC | LLM start + random edits: usable | adequate | median BIC | mean rank Forge | mean rank LLM start + random edits | pairs with both adequate | BIC difference, median (Forge − other) | Forge lower / equal / higher | same first Stage I candidate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| lazega_partners | 5/5 | 5/5 | 502.0 | 5/5 | 5/5 | 513.3 | 3.1 | 8.1 | 5 | -11.3 | 5 / 0 / 0 | 5/5 |
| lazega | 5/5 | 0/5 | – | 5/5 | 0/5 | – | 13.8 | 7.8 | 0 | – | 0 / 0 / 0 | 4/5 |
| noordin_top | 5/5 | 5/5 | 1153.4 | 5/5 | 5/5 | 1154.0 | 6.0 | 5.8 | 5 | 0.0 | 2 / 1 / 2 | 4/5 |
| manufacturing_emails | 5/5 | 0/5 | – | 4/5 | 0/5 | – | 15.5 | 12.4 | 0 | – | 0 / 0 / 0 | 5/5 |
| enron_emails | 5/5 | 0/5 | – | 5/5 | 0/5 | – | 8.9 | 24.3 | 0 | – | 0 / 0 / 0 | 3/5 |
| faux_mesa | 5/5 | 5/5 | 1764.7 | 5/5 | 5/5 | 1769.5 | 3.0 | 8.0 | 5 | -4.8 | 5 / 0 / 0 | 2/5 |
| faux_dixon | 5/5 | 1/5 | 8463.4 | 3/5 | 0/5 | – | 8.4 | 17.6 | 0 | – | 0 / 0 / 0 | 1/5 |
| faux_magnolia | 0/5 | 0/5 | – | 3/5 | 1/5 | 12312.0 | 28.5 | 13.2 | 0 | – | 0 / 0 / 0 | 1/5 |
| faux_desert | 5/5 | 5/5 | 2634.0 | 5/5 | 5/5 | 2681.0 | 3.8 | 7.2 | 5 | -44.9 | 4 / 0 / 1 | 0/5 |
| uk_faculty | 5/5 | 0/5 | – | 3/5 | 0/5 | – | 8.6 | 15.2 | 0 | – | 0 / 0 / 0 | 4/5 |
| **all** | **45/50** | **21/50** | | **43/50** | **21/50** | | **10.0** | **12.0** | **20** | **-9.8** | **16 / 1 / 3** | **29/50** |

Mean rank: the 35 runs of seven methods (Forge, LLM start + random edits, five baselines) ranked together per network under the 6c order (1 = best). Forge has the better / equal / worse mean rank than LLM start + random edits on 6 / 0 / 4 of 10 networks (two-sided Wilcoxon p = 0.375); on the 7 networks where one of the seven methods reaches an adequate model: 4 / 0 / 3 (p = 0.938).

## Development networks with llm_rand runs

### 7 fits

| network | Forge: usable | adequate | median BIC | LLM start + random edits: usable | adequate | median BIC | mean rank Forge | mean rank LLM start + random edits | pairs with both adequate | BIC difference, median (Forge − other) | Forge lower / equal / higher | same first Stage I candidate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| glasgow_s50 | 3/5 | 3/5 | 654.8 | 1/5 | 1/5 | 666.3 | 13.4 | 25.2 | 1 | -11.6 | 1 / 0 / 0 | 2/5 |
| krackhardt | 5/5 | 2/5 | 536.2 | 5/5 | 1/5 | – | 16.8 | 22.2 | 0 | – | 0 / 0 / 0 | 2/5 |
| **all** | **8/10** | **5/10** | | **6/10** | **2/10** | | **15.1** | **23.7** | **1** | **-11.6** | **1 / 0 / 0** | **4/10** |

Mean rank: the 35 runs of seven methods (Forge, LLM start + random edits, five baselines) ranked together per network under the 6c order (1 = best). Forge has the better / equal / worse mean rank than LLM start + random edits on 2 / 0 / 0 of 2 networks.

### 12 fits

| network | Forge: usable | adequate | median BIC | LLM start + random edits: usable | adequate | median BIC | mean rank Forge | mean rank LLM start + random edits | pairs with both adequate | BIC difference, median (Forge − other) | Forge lower / equal / higher | same first Stage I candidate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| glasgow_s50 | 2/5 | 2/5 | 653.6 | 3/5 | 3/5 | 652.2 | 20.8 | 14.6 | 1 | 1.7 | 0 / 0 / 1 | 2/5 |
| krackhardt | 5/5 | 2/5 | 534.3 | 5/5 | 2/5 | 522.7 | 18.4 | 18.0 | 0 | – | 0 / 0 / 0 | 2/5 |
| **all** | **7/10** | **4/10** | | **8/10** | **5/10** | | **19.6** | **16.3** | **1** | **1.7** | **0 / 0 / 1** | **4/10** |

Mean rank: the 35 runs of seven methods (Forge, LLM start + random edits, five baselines) ranked together per network under the 6c order (1 = best). Forge has the better / equal / worse mean rank than LLM start + random edits on 0 / 0 / 2 of 2 networks.


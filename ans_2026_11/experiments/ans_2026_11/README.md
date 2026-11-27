# Forge — ANS 重投实验（protocol `ans-p5`）

这个文件夹是 2026-11 为 *Applied Network Science* 重投重做的全部实验。整理于 2026-11-12；整理时只移动了文件，没有删除任何结果。

## 先看哪几个文件

| 想知道什么 | 看这里 |
| --- | --- |
| 实验是怎么设计的，每次改动的原因 | [PROTOCOL.md](PROTOCOL.md)（设计的唯一依据；末尾是带日期的变更记录） |
| 正式结果：主表（S_eval-L 下按"先合格再比 BIC"的平均名次）和附录（原 S_eval 下的同一张表、事先固定的 best-q 分析） | [analysis/report_main.md](analysis/report_main.md) |
| 各方法离参照模型和穷举最优解有多远 | [analysis/report_references.md](analysis/report_references.md) |
| 所有运行的完成情况和搜索种子下的数值 | [analysis/results_snapshot.md](analysis/results_snapshot.md)（不是正式结果，只用来查进度） |
| 稠密网络上 Stage I 失效的诊断 | [analysis/dense_diagnosis/dense_diagnosis_2026-11-12.md](analysis/dense_diagnosis/dense_diagnosis_2026-11-12.md) |
| 报告模型的项数与是否可用 | [analysis/term_count_vs_usability.md](analysis/term_count_vs_usability.md) |
| 第二轮（改进版）打算改什么 | [V2_PRESPECIFIED_CHANGES.md](V2_PRESPECIFIED_CHANGES.md)（草稿，未实施） |

## 目录

| 目录 | 内容 |
| --- | --- |
| `config.json` | `ans-p5` 的全部数值设置（种子、SA、GOF、阈值、网络列表、开发/测试划分） |
| `code/` | 全部代码，见下 |
| `carc/` | CARC 上的环境脚本和 Slurm 作业文件 |
| `data/` | 网络（`networks/`）、给 LLM 的描述和统计（`contexts/`）、合成集的真值表；`*_p2/` 是扩充 term library 之前的原始版本，`build_library.R` 从它们重建 |
| `runs/ans-p5/` | **在笔记本上跑的运行**：`main`（四个开发网络的 baseline）、`dev`（开发网络和合成开发集上的 LLM 方法）、`dev3c`（三种描述条件的合成开发集） |
| `carc_results/` | **从 CARC 拷回来的运行**：`main`（10 个测试网络 + 5 个大网络）、`syntest`（合成测试集）、`bakeoff`（选 LLM 的对比，四个候选各 36 次） |
| `cache/ans-p5/` | 笔记本上的评估缓存（只含开发网络和合成开发集；测试网络的缓存在 CARC 的 `/scratch1/yidans/forge_ans/cache`） |
| `analysis/` | 分析输出，见下 |
| `logs/` | `ans-p5` 下笔记本上的运行日志和启动脚本 |
| `archive/` | 已作废、仅留档的东西，见 [archive/README.md](archive/README.md)。**不要用里面的任何数字** |

一个网络只在一个环境里评估：开发网络在笔记本，测试网络、大网络、合成测试集、模型对比在 CARC。

## analysis/

| 文件 | 由谁生成 | 说明 |
| --- | --- | --- |
| `report_main.md` | `code/report.py` | 主表：S_eval-L 下的 6c 平均名次（PROTOCOL 8a）；附录 1：同一张表在原 S_eval 下；附录 2：第 8 节原文的 best-q 分析（两种评估版本各一份）；大网络单列 |
| `reeval_long_s1.jsonl`、`reeval_long_s2.jsonl` | `code/reeval_long.py`（在 CARC 上跑） | **S_eval-L**（PROTOCOL 2b）两组种子的原始结果，每个模型一行；主表读它们 |
| `reeval_long_refs_s*.jsonl`、`exhaustive_long_*.jsonl`、`report_references.md` | `code/reeval_long.py`、`code/report_refs.py` | 参照模型和 Florentine / Kapferer 穷举在 S_eval-L 下的结果，以及各方法与它们的差距 |
| `reeval_ans-p5_carc.jsonl`、`reeval_ans-p5_laptop.jsonl` | `code/reeval.py` | 原 S_eval 重评的原始结果（每个模型一行）；附录读它们 |
| `recovery_syntest.md` | `code/recovery.py`、`code/recovery_paired.py` | 合成测试集（120 节点，01–06 号）上的机制恢复：各方法和 Forge 三种描述条件、Stage I 与最终模型、与 baseline 的配对比较、按生成模型分解 |
| `posthoc_checks.md` | `code/posthoc_checks.py` | 事后的描述性核对（2026-11-13）：S_eval 与 S_eval-L 之间状态的变化、没有 BIC 的模型对各方法的影响、主表对这一处理的敏感性、同一排序在全部 10 个测试网络上计分 |
| `results_snapshot.md` | `code/snapshot.py` | 各网络各方法的完成情况，搜索种子下的数值 |
| `term_count_vs_usability.md` | `code/term_count_report.py` | 项数分布与 S_eval 下是否可用（事后的描述统计） |
| `diag_long_s1.jsonl`、`diag_long_s2.jsonl`、`diag_long_report.md` | `code/diag_long.py`、`code/diag_long_report.py` | 2026-11-12 的第一次长 MCMC 重估（三个网络，当时没有密度失控规则和时限）；已被 S_eval-L 取代，只留作记录，`code/check_long_vs_diag.py` 用它核对新旧结果 |
| `dense_diagnosis/` | `code/diagnose_dense.R`、`code/diagnose_stage1.py` | Manufacturing / Enron 的诊断、Stage I 和 Stage III 日志摘录、候选的新稠密网络清单；`sims/` 是从 CARC 拷来的已有模拟 |
| `development/` | — | 开发阶段的产物：选 LLM 的明细、Kapferer 的穷举（oracle）、term library 扩充报告 |

## code/

**核心（所有方法共用）**

- `forge_eval.py` + `eval_spec.R`：一次评估（拟合 → 收敛 → 密度检查 → GOF → 合格判定），带缓存
- `space.py`：specification 空间、兼容性规则、修改操作
- `methods.py`：所有搜索方法（Forge、消融臂、baseline）
- `llm.py`：OpenRouter 客户端（完整日志、费用台账、硬上限）
- `run_search.py`：按（网络，方法，重复）运行，可续跑

**数据准备**：`build_library.R`（term library）、`add_networks_p5.R`（p5 新增网络）、`gen_synthetic.R`、`gen_synthetic3.R`（合成集）

**正式分析**：`reeval_long.py`（S_eval-L，主评估）和 `reeval.py`（原 S_eval）→ `report.py`（主报告）；`report_refs.py`（参照模型和 oracle）；`check_long_vs_diag.py`（新旧长 MCMC 结果核对）；`analyze.py`（公用函数）；`snapshot.py`（进度）；`recovery.py`（合成集的机制恢复）；`bakeoff_report.py`（选 LLM）

**诊断（事后的，不进主结果）**：`diagnose_stage1.py`、`diagnose_dense.R`、`term_count_report.py`、`diag_long.py`、`diag_long_report.py`

**一次性工具**：`run_batch.py`（穷举或随机批量评估）、`calib_large.py`（大网络 MCMC 校准）、`purge_contaminated.py`（清除余额耗尽时的无效运行）

## 重新生成主要输出

```bash
python3 code/report.py --out analysis/report_main.md
```

```bash
python3 code/report_refs.py
```

```bash
python3 code/snapshot.py
```

```bash
python3 code/term_count_report.py
```

## 当前状态（2026-11-14 凌晨）

- Forge 已冻结（PROTOCOL 第 7c 节）：Stage I v1、Stage III v3、`openai/gpt-5.4`。
- 评估版本：主评估改为 **S_eval-L**（PROTOCOL 第 2b 节，2026-11-13，事后改动）；原 S_eval 的结果保留在附录。
- 已完成：全部 baseline；测试网络上的 Forge 和"LLM Stage I + 随机修改"；原 S_eval 重评；S_eval-L 在测试网络和开发网络上的全部 696 个模型（主表在这两组网络上为终版）；合成测试集 120 节点和 500 节点上的 Forge；Kapferer 穷举；Caltech、Email-Eu-core、CollegeMsg 上的 Forge 及其 S_eval-L。
- 2026-11-14 上午补充完成：Florentine 穷举；Bitcoin、Twitch 上 Forge 的重跑；Bitcoin 上的 S_eval-L。
- 2026-11-14 中午：Twitch 上 Forge 报告模型（只含 `edges`）的 S_eval-L 结束，`report_main.md` 已重出。**实验部分全部完成，CARC 上没有在跑的作业。**
- 2026-11-15：敏感性分析（`analysis/sensitivity.md`，`code/sensitivity.py`）和 RQ4 机制比较（`analysis/rq4_mechanisms.md`，`code/rq4_overlap.py`）完成，都只用已有记录。未做：匿名化实验（RQ5）、El-Zaatari 臂、论文改写。
- 2026-11-15 下午：匿名化实验（RQ5）完成（`analysis/rq5_anonymized.md`，`code/rq5_anon.py`；输入由 `code/make_anon.py`、`code/make_anon.R` 生成，运行在 `carc_results/anon`，换回原名的版本在 `carc_results/anonback`，重估在 `analysis/reeval_long_s{1,2}_anon.jsonl`）。机制重合匿名化后下降但平均仍高于 baseline；Faux Dixon 的下降混有搜索种子的影响。CARC 上没有在跑的作业。未做：种子对照、El-Zaatari 臂、论文改写。
- 2026-11-16：作者要求的四项完成。(1) 匿名化重跑，搜索种子用原网络的（`code/run_search_seedalias.py`，运行在 `carc_results/anonseed`，换回原名的在 `carc_results/anonseedback`，重估在 `analysis/reeval_long_s{1,2}_anonseed.jsonl`，结果 `analysis/rq5_anonymized_origseeds.md`，由 `python3 code/rq5_anon.py --variant anonseed` 生成；第一套结果保留不变）。(2) 合成测试集上 baseline 50 次拟合（`carc_results/syntest50`）和 stepwise 不限预算（`carc_results/syntest_stepfull`）。(3) 合成测试集上 `llm_rand`（`carc_results/syntest/*/llm_rand`）。(2)(3) 的结果在 `analysis/recovery_syntest_budget.md`（`code/recovery_budget.py`）。(4) 主效应诊断 `analysis/nodefactor_diagnosis.md`（`code/nodefactor_report.py`）。CARC 登录脚本 `carc/login.sh`。未做：El-Zaatari 臂、论文改写。
- 2026-11-16（晚）：预算对比的证据（作者要求的三项，只用 CPU）。`code/budget_evidence.py` → `analysis/budget_evidence.md`（1. 真实网络上 Forge 12 次 vs baseline 12/25/50 次的 S_eval-L 表；2. anytime 曲线，图在 `analysis/figures/anytime_{synthetic,real,real_dev}.{pdf,png}`；3. 每次拟合耗时和 Forge 的 LLM 费用）。S_eval-L 的新增评估在 `analysis/reeval_long_s{1,2}_ball.jsonl`（每个 b 的报告模型）和 `_b2550.jsonl`，由 `carc/reeval_long_budget.sbatch` 调 `code/reeval_long.py --budgets … --kinds 6c --methods …` 生成。事前说明和结果见 PROTOCOL 变更记录 2026-11-16 18:25、18:55、21:30。
- 暂不跑（作者 2026-11-13 决定）：测试网络上的另外两个消融臂、合成测试集上的消融臂（其中合成测试集 neu 上的 `llm_rand` 已按作者 2026-11-16 的要求跑完，其余仍不跑）。
- 2026-11-17：**第二批测试网络（7 个）已构建并提交到 CARC，尚无结果。** 作者要求再加一批真实测试网络；入选规则、作者看过清单后的修改、核对结果、构建约定、费用和时间估计都在 PROTOCOL 变更记录 2026-11-17 的 11:05–11:24 各条。名单在 `data/batch2_networks.json`（`karate`、`vdbunt_students`、`chemnet`、`swiss_coauthor`、`addhealth_c3`、`french_blogs`、`mcfarland_c508`），判定表在 `analysis/batch2_candidates_2026-11-17.md`，构建脚本 `code/add_networks_batch2.R`（源码包在 `data/external/batch2_src/`），作业 `carc/batch2_*.sbatch`。protocol id 不变，`config.json` 没有改。CARC 作业：baseline 14316678、Forge 14317207（12:00 以 10 美元上限重新提交，原 14316679 已取消）、S_eval-L 14316680、原 S_eval 14316684。结果回来后运行 `python3 code/report_batch2.py --out analysis/report_batch2.md`，得到第一批、第二批单独、两批合并三份表；第一批已有的 `report_main.md` 不动。
- 2026-11-17：**报告模型的系数和标准误表**（R1 第 3 点）：`python3 code/coef_table.py` → `analysis/coefficients_final_models.md`（Forge）和 `.csv`（全部方法）。只读已有的 S_eval-L 记录；第二批结果回来后重跑一次即可带上。说明见 PROTOCOL 变更记录 2026-11-17 11:38。
- 2026-11-17：**LLM 部分最后两项实验（作者决定；规定见 PROTOCOL 变更记录 2026-11-17 11:44）。** A. 换模型：Claude Sonnet 5.5，提示词和流程不变，合成测试集 `neu` 60 个网络 + 10 个测试网络各 3 次，运行标签 `sonnet55`，作业 `carc/sonnet55.sbatch`，硬上限 25 美元。B. 改提示词验证：只改两处（Stage I 加各取值的平均度数，Stage III 换一句话），5 个大网络各 3 次，运行标签 `promptfix`，`code/run_search_pf.py`（内存里替换，冻结文件不动）、`code/pf_degree_by_level.R`、`carc/promptfix.sbatch`，硬上限 5 美元，只跑一次。两项都先试跑 5 次，**作者确认费用后才跑其余**。不做：开源模型、合成集副作用检查、新的 Facebook100 学校。
- 2026-11-17：**LLM 调用日志的打包**（投稿时与代码一起存 Zenodo）：`python3 code/pack_llm_logs.py --check` 清点并扫描（密钥、用户名、本机路径）；去掉 `--check` 写出 `zenodo/` 下的清单和两个压缩包。**要等最后一批结果从 CARC 拷回之后再正式打包。**
- 2026-11-17 13:16：实验 A（Sonnet 5.5）其余 85 次经作者确认后提交，作业 14318727（上限 25 美元，超过 22.5 美元自动停）。实验 B 的其余 10 次未提交，等试跑费用报给作者并确认。
- 2026-11-17 15:54：实验 A（Sonnet 5.5）跑完，90 次运行、15.21 美元，已拷回 `carc_results/sonnet55/`；测试网络部分的 S_eval-L 评估作业 14321716 在排队。实验 B 试跑 5 次跑完（0.784 美元，`carc_results/promptfix/`），其余 10 次等作者确认。第二批：Forge 35 次跑完（4.77 美元，已拷回 `carc_results/main/`）；基线作业 14316678 因作业环境问题启动即失败、没有产生运行，已重新提交为 14321701，评估作业改为 14321702（S_eval-L）和 14321703（原 S_eval）。详见 PROTOCOL 变更记录 15:53、15:54 两条。
- 2026-11-17 22:23：实验 B 其余 10 次经作者确认后提交，作业 14330098（上限 5 美元，超过 4.5 美元自动停）。
- 2026-11-17 22:26：实验 A 的报告 `analysis/report_sonnet55.md`（脚本 `code/report_sonnet.py`）：按事先规定的两个条件都满足，结论是"主要结论不依赖于选中了 GPT-5.4"；3 次重复、5 个计分网络，描述性对照。
- 2026-11-18 01:16：第二批测试网络全部跑完并评估完；三份报告在 `analysis/report_batch2.md`（第一批原样、第二批单独、两批合并）；系数表已重跑并包含第二批。
- 2026-11-18 02:50：**大网络诊断（事后，只用 CPU，不调用 LLM；规则和解读事先写在 PROTOCOL 变更记录 2026-11-17 10:57）。** 把 Forge 在 5 个大网络和 Manufacturing、Enron 上提出过的全部模型去掉依赖项后按 S_eval-L 评估：`python3 code/large_reduction.py build`（生成 `data/large_reduction_models.json`、`data/large_stage1_models.json`）→ `carc/large_reduction.sbatch`（`reeval_long.py --refs … --suffix largered / largestage1`）→ `python3 code/large_reduction.py report` → `analysis/large_reduction.md`。结果：4 个可检验的大网络里 2 个支持，按事先的规则"机制对、只是可估计性不足"**不成立**；27 个 Stage I 候选原样再估，没有一个在两组种子下都可用。另：`analysis/nodefactor_diagnosis.md` 在 2026-11-17 加了一节（Stage III 的拟合按当时是否已有合格模型分开数主效应项：114/364 对 0/332）。
- 2026-11-18 11:48：实验 B 其余 10 次（作业 14330098）结束：8 次完成，`college_msg` 的第 2、3 次因 `/scratch1` 文件系统出错中断（与提示词和结果无关）；按原设置续跑这 2 次，作业 14347079。账本累计 2.010 美元、60 次调用。分析脚本 `code/report_promptfix.py` 已写好，等 3 次齐了运行一次（细节见 PROTOCOL 变更记录 11:45、11:48 两条）。
- 2026-11-18 16:40：实验 B（改提示词验证）完成：15 次运行齐全，共 2.118 美元。报告 `analysis/report_promptfix.md`（脚本 `code/report_promptfix.py`，只运行一次）：行为"部分支持"（分类属性主效应 Caltech 1/3、Twitch 2/3 的运行试过），结果"没有改善"（5 个网络里平均名次好于冻结版的 2 个，没有任何合格模型）。
- 2026-11-24：**Stage IV（拟合后解读）评估，事后追加**（PROTOCOL 变更记录 2026-11-24 三条）。17 个测试网络上 Forge 在 12 次拟合后报告的 52 个可用模型，GPT-5.4 和 Sonnet 5.5 各解读一遍，104 次调用、1.159 美元。脚本 `code/run_stage4.py`、`code/report_stage4.py`；调用和每个模型的参照答案在 `runs/ans-p5/stage4/`；评分 `analysis/report_stage4.md`、`analysis/stage4_scores.csv`；错误来历和文字可读性的说明 `analysis/report_stage4_reading.md`（度数项的句子见 `analysis/stage4_gwdegree_sentences.csv`）。只检查解读是否忠实于拟合模型，不检查是否有用。
- 2026-11-24 晚：**Stage IV v2**（PROTOCOL 变更记录 2026-11-24 20:00 及其后一条）：作者看过 v1 后在提示词里加了两条固定规定（direction = 系数符号；gwdegree 类项正系数 = 度数分布更均匀），同样 52 个模型、两个语言模型重跑，104 次调用、1.179 美元，调用在 `runs/ans-p5/stage4v2/`（`run_stage4.py --version v2`）。`analysis/report_stage4.md` 现在是 v1、v2 并列（只有 v1 的原报告存为 `analysis/report_stage4_v1.md`）；`analysis/stage4_scores.csv` 含两版。v2 全部度数项句子在 `analysis/stage4v2_gwdegree_sentences.csv`，**等作者逐句判读法对错**；`analysis/report_stage4_reading.md` 和 `analysis/stage4_gwdegree_sentences.csv` 说的是 v1。
- 2026-11-24 夜至 25 日凌晨：**Stage IV v3（最终版，已跑完）**（PROTOCOL 变更记录 2026-11-24 21:55 至 2026-11-25 00:07 各条）：两层输出（逐项技术解读 + 白话总结）、属性编码输入、按项类型的标准读法表。提示词只在开发网络的 10 个 Forge 模型上调了三轮（`runs/ans-p5/stage4v3dev_i1|i2|i3/`），冻结后重评 52 个测试模型（`runs/ans-p5/stage4v3/`，迭代后的评价）并在五个对比方法报告的 311 个模型上做独立验证（`runs/ans-p5/stage4v3val/`）。共 786 次调用、15.48 美元。脚本 `code/run_stage4_v3.py`、`code/report_stage4_v3.py`、`code/report_stage4_final.py`。**报告：`analysis/report_stage4_final.md`（v1、v2、v3 并列）**；评分 `analysis/stage4v3_<dev_i*|test|val>_scores.csv`，关键词命中 `..._flagged.csv`；**人工判读用表 `analysis/stage4v3_test_sentences_for_judges.csv`、`analysis/stage4v3_val_sentences_for_judges.csv`（作者、同事两列待填）**；三版句子并排 `analysis/stage4_sentences_v1_v2_v3.csv`。论文正文未改。
- 2026-11-26：**PBIC 补算**（PROTOCOL 变更记录 2026-11-26 两条）：第 8 节要求报告的 PBIC 在运行时没有算，事后对 17 个测试网络上 588 个报告模型在本机补算（`code/pbic_reported.R`、`code/pbic_report.py`；`analysis/pbic_reported.jsonl`、`analysis/pbic_summary.md`）。无语言模型调用，无 MCMC 重拟合；把主表排序里的 BIC 换成 PBIC 后结论不变。
- 2026-11-18 16:40：LLM 调用记录已打包到 `zenodo/`（报告用 8,189 次调用 99.43 美元；被取代的 2,980 次 29.20 美元；扫描无密钥、用户名或路径）。

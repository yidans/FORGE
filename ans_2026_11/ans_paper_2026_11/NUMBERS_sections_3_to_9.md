# 数字核对：第 3–9 节正文（2026-11-17；2026-11-18 改为 17 个测试网络）

表格里的数字由 `scripts/make_tables.py` 从来源文件生成，来源和行号见 `tables/SOURCES.md`。下面是正文句子里的数字。来源都在 `experiments/ans_2026_11/` 下；这一版给到文件和所在的节或表，行号在全文定稿后的总核对里补（Abstract 和 Introduction 已到行，见 `NUMBERS_intro_abstract.md`）。

| 节 | 数字 | 来源 |
| --- | --- | --- |
| 3.1–3.2 | 至多 8 项；decay 0.25、0.5、1；类别不超过 8 个；library 13–111 项 | `PROTOCOL.md` 第 4、4a 节；`data/contexts/*.json`（表 tab_networks）|
| 3.3 | \|t\| ≤ 0.3，重启至多 5 次；30 次模拟、25%；100 次模拟；1.97 → 2.55 | `PROTOCOL.md` 第 2 节；变更记录 p1→p2 |
| 3.4 | ε = 0.5；p ≥ 0.05 | `PROTOCOL.md` 第 2 节 6、6a；`config.json` |
| 3.5 | 3/12 → 0/12；q 1.56 / BIC 2491 对 q 1.49 / BIC 2507 | `PROTOCOL.md` 变更记录 p3→p4 |
| 4.3、7 | 74% 对 49%；63% 对 49% | `carc_results/main/lazega_partners/forge3/rep1/llm_calls/001_stage1.json`（hypotheses）|
| 5.5 | 16384、262144、4000、20000、200 万、5 × 100；896/918 | `PROTOCOL.md` 第 2b 节；`analysis/report_batch2.md` 第 571 行 |
| 5.6 | 17 个测试网络：30–1461 个行动者、15–111 项；16 个来自 R 包（Noordin Top 除外，`PROTOCOL.md` 变更记录 11-17 11:05 第 1 点）；769–4385；10 种生成模型、120 和 500 个行动者、12–13 项、60 和 50 个网络 | `data/contexts/*.json`；`PROTOCOL.md` 第 7、7a 节 |
| 6.1 | 40、47；9–33；15/1、17/1、p ≤ 0.0005；0.98、0.93、4；24–38 | `analysis/recovery_syntest.md` 第一张表和配对表 |
| 6.1 | 11、30、40、46、47（3、5、7、10、12 次拟合）| `analysis/budget_evidence.md` 第 2 节合成集表 |
| 6.1 | 20、31；22、42；12–51（中位数 23）；49；1 对 3、p = 0.63；22、37、37 | `analysis/recovery_syntest_budget.md` 第 1、2 节 |
| 6.1 | 5/6、至多 1；6 项有向模型至多 1/6；500 个行动者：35、43、21、29、20、27、至多 10 | `analysis/recovery_syntest.md` 按生成模型的表和 500 节点部分 |
| 6.1 | 7、18、21；0、4、3；48、47、38；至多 33 | `analysis/recovery_syntest.md` 第一张表 |
| 6.2 | 39/85、10–25；7 次拟合 33、8–22；Forge 全部合格的 7 个网络；只有 Forge 合格的 2 个网络 | `analysis/test17_summary.md` 第 60、30、63、64 行 |
| 6.2 | 10 个网络：21/50、3–15；首次拟合后 19 | `analysis/budget_evidence.md` 第 1、2 节（第 25、205 行）|
| 6.2 | 12 个网络：5.53、14.57–22.70；12/11/12/11/12；Wilcoxon ≤ 0.001、Holm 0.002。7 次拟合 8 个网络：5.78、14.55–21.96、Holm 0.039 | `analysis/report_batch2.md` 第 555–559、512–516 行 |
| 6.2 | 全部 17 个网络：7.95、15.16–20.72、Holm 0.001–0.005；7 次拟合 8.69、15.26–19.06、Holm ≤ 0.011 | `analysis/report_batch2.md` 第 575–586 行 |
| 6.2 | Forge 全部合格的 7 个网络里 6 个 BIC 中位数最低；karate 361.2–361.9 | `analysis/test17_summary.md` 第 82–92 行 |
| 6.2 | 29、50；10、17、18；9.4 对 14.0–21.5；11.5 对 13.8–19.8 | `analysis/budget_evidence.md` 第 1、2 节 |
| 6.2 | 事先固定的分析，17 个网络：S_eval-L 下 9–10 胜、2–4 负、Holm 0.288–0.519；S_eval 下 Holm 0.253–1.000 | `analysis/report_batch2.md` 第 760–764、790–794 行；第 696–700、726–730 行 |
| 6.2 | karate：hill-climb 9.1 对 Forge 11.8；Add Health：Forge 0/5、random 和 TPE 各 1/5、7.2 对 11.0；French blogs：三个方法名次更好 | `analysis/report_batch2.md` 第 538–572 行（17 个网络 12 次拟合表）|
| 6.2 | 开发网络 14/20、10–17 | `analysis/budget_evidence.md` 第 1 节 |
| 6.3 | 6、16；5、9；33 对 2；4/60、0.86、0.61 | `analysis/recovery_syntest_budget.md` 第 3 节 |
| 6.3 | 65/69、21/355；−7.7、−2.2 | `analysis/stage3_acceptance.md` |
| 6.3 | 19/21；18 次、−17.6；17 次 | `analysis/budget_evidence.md` 第 2 节末 |
| 6.3 | 21/50；16/20、−9.8 | `analysis/ablation_llm_rand_real.md` |
| 6.4 | 0.45、0.46；0.13–0.24、0.15–0.27 | `analysis/rq4_mechanisms.md` 汇总 |
| 6.4 | 502.0 对 513.6；Faux 生成模型的状态 | `analysis/report_references.md` 第 1 节 |
| 6.5 | 15/25、16/25、3–12；0.40、0.35；0.53 → 0.44（0.43）；0.01、0.06；523 条回答（256 + 267）| `analysis/rq5_anonymized.md`、`rq5_anonymized_origseeds.md`；`PROTOCOL.md` 变更记录 11-15、11-16 |
| 6.5 | 41/60 | `analysis/recovery_syntest_budget.md` 第 3 节末 |
| 6.6 | 10.3 次调用、0.130 美元、120 次运行 15.86 美元（`analysis/test17_summary.md` 第 203、209 行）；20–100 分钟；1%、32%；265 秒、112 秒、31 次 | `analysis/budget_evidence.md` 第 3 节 |
| 6.7 | 15 个候选、5–6 项 | `PROTOCOL.md` 变更记录 11-12 21:54；`ans_resubmission_2026_11/loss_diagnosis_2026-11-13.md` |
| 6.7 | 0/332、114/364（19 个网络：开发 4、测试 10、大网络 5）| `analysis/nodefactor_diagnosis.md` |
| 6.7 | 12 次拟合后没有任何方法合格的 5 个测试网络；其中 3 个到 50 次也没有 | `analysis/test17_summary.md` 第 62 行；`analysis/budget_evidence.md` 第 18、19、24 行 |
| 6.7 | 1010、21354 | `analysis/report_main.md` 大网络表 |
| 6.8 | 12 种组合 Forge 平均名次都最好（两种计分范围）；至少 11/12、12/14、8/9 | `analysis/test17_summary.md` 第 3a、3b 节（第 100–154 行）|
| 6.8 | 15%：33、39，Holm 0.002；单组模拟 40–45，其他方法 8–30 | `analysis/test17_summary.md` 第 171、175 行；第 186–197 行 |
| 6.8 | 35675、2；139、1；36248；3/5、其他方法至多 1 | `analysis/local_optimum_oracle.md` |
| 7 | 520.1 → 513.3 → 502.6（搜索时）；502.0–503.1；513.6；533.9；30 个添加；502.0、509.9；1.17（0.34）、1.34、0.86 | `carc_results/main/lazega_partners/forge3/rep1/trajectory.jsonl`；`analysis/coefficients_final_models.csv`；`report_references.md`；`rq5_anonymized*.md`；表 tab_case |
| 8、9 | 均为前文数字的重述 | 同上 |

## 2026-11-18 晚新增的正文数字

| 节 | 数字 | 来源 |
| --- | --- | --- |
| 5.6 | 17 个测试网络：30–1461 个行动者、56–5783 条边、15–111 项 | `data/contexts/*.json`（表 tab_networks）|
| 6.7 | 简化模型 15 次运行里 14 次可用；Email-Eu-core 4.5 对 4.8、5.7；CollegeMsg 2.0 对 5.5、7.5；Caltech36 4.0（7.7、3.3）；Twitch RU 5.0（5.0、5.0）；10700 对 21354；27 个 Stage I 候选无一可用；判定规则 4 个里要 3 个 | `analysis/large_reduction.md` 第 5–17 行（判定表和规则）、第 21–70 行（各网络）、第 263–275 行 |
| 6.8 | Sonnet 5.5：47、49 对 40、47；precision 0.98；无关属性 3 对 4；12/30 对 12/30；2.20 对 12.80–20.06（5/5 个网络）；GPT-5.4 3.53 对 12.56–20.06（至少 4/5）；901 条回答里 2 条无法解析（604 + 297）| `analysis/report_sonnet55.md` 第 9–22、39、59–65、125–131、175、187 行 |
| 7（图 5）| 12 次拟合的 BIC：520.1、526.4、524.7、513.3、502.6、…；12 个模型都合格 | `carc_results/main/lazega_partners/forge3/rep1/trajectory.jsonl` |
| 5.2（Robustness，2026-11-26 补）| PBIC：12 次拟合、α = 0.05，Forge 6.42 对 14.68–21.87，Holm p 0.0024–0.0039（写作 p ≤ 0.004）；BIC 与 PBIC 的 Spearman 0.77–1.00、中位数 0.92；表 tab_sensitivity 的三行 PBIC | `analysis/pbic_summary.md` 第 2、3 节（`code/pbic_report.py`，PROTOCOL 2026-11-26）|

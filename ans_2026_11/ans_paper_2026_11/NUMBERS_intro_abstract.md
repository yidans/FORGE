# 数字核对：Abstract 和 Introduction（2026-11-17；2026-11-18 改为 17 个测试网络）

来源文件都在 `experiments/ans_2026_11/analysis/` 下（PROTOCOL 除外）。"行"是该文件当前的行号。位置：A = Abstract，I = Introduction。

| 论文里的数字 | 位置 | 来源文件 | 行 |
| --- | --- | --- | --- |
| 13 个候选项的网络（Kapferer） | I 第 3 段 | `../PROTOCOL.md` 第 4a 节 | 79 |
| 512 个 specification；139（27.1%）可用；102（19.9%）合格 | I 第 3 段 | `report_references.md` | 81、83 |
| 开发集上按拟合优度接受修改会选进无关属性 | I 第 5 段 | `../PROTOCOL.md` 变更记录 p3→p4 | 212 |
| 60 个合成网络；Forge 7 次拟合 40/60 | I RQ1 | `recovery_syntest.md` | 9 |
| Forge 12 次拟合 47/60 | A、I RQ1 | `recovery_syntest.md` | 10 |
| 其他方法 12 次拟合 9–33/60（random 9、random local search 9、TPE 18、hill-climb 31、stepwise 33） | A、I RQ1 | `recovery_syntest.md` | 19、17、23、15、21 |
| forward selection 31 次拟合达到 47/60 | A、I RQ1 | `recovery_syntest_budget.md` | 71 |
| forward selection 停下时 49/60 | I RQ1 | `recovery_syntest_budget.md` | 66 |
| random 22、random local search 37、TPE 37（50 次拟合），未达到 47 | I RQ1 | `recovery_syntest_budget.md` | 26、22、30 |
| 17 个测试网络；Forge 12 次拟合 39/85；其他方法 10–25/85（hill-climb 10、stepwise 13、random local search 21、random 24、TPE 25） | A、I RQ2 | `test17_summary.md`（与 `report_batch2.md` 第 538–572 行各格相加一致）| 60 |
| 12 个有方法合格的网络上，Forge 对每个方法在至少 11 个网络上平均名次更好（12/11/12/11/12）；Holm 校正后都是 0.002 | A、I RQ2 | `report_batch2.md` | 555–559 |
| 其中 10 个网络（有 1–50 次拟合评估的）上 Forge 12 次拟合 21/50 | I RQ2、RQ3 | `budget_evidence.md` | 25 |
| 这 10 个网络上最好的其他方法（TPE）29 次拟合达到 21/50 | I RQ2 | `budget_evidence.md` | 161 |
| 这 10 个网络上三种方法 50 次内达不到（stepwise 10、hill-climb 17、random 18） | I RQ2 | `budget_evidence.md` | 157、158、160 |
| 17 个网络里 5 个在 12 次拟合后没有任何方法合格（Manufacturing、Enron、Faux Magnolia、UK faculty、French blogs） | A、I RQ2 | `test17_summary.md` | 62 |
| 五个大网络上没有方法得到合格模型 | A、I RQ2 | `report_main.md` | 129–133 |
| 同一提示词起步 + 随机修改：12 次拟合 16/60 | I RQ3 | `recovery_syntest_budget.md` | 102 |
| 10 个网络上 21 次合格的运行里 19 次在第 1 次拟合后已合格 | A、I RQ3 | `budget_evidence.md` | 205 |
| 同样 10 个网络：随机修改的合格数 21/50；两边都合格的 20 对里 Forge 的 BIC 在 16 对更低 | A、I RQ3 | `ablation_llm_rand_real.md` | 41 |
| 机制重合 0.46 对 0.15–0.27（12 次拟合，5 个网络） | I RQ4 | `rq4_mechanisms.md` | 137 |
| 没有方法的报告模型与参照模型的机制完全一致 | I RQ4 | `rq4_mechanisms.md` | 各网络表的 exact 列全为 0/5 |
| 第一个提议的重合 0.53 → 0.44（原种子那一套） | A、I RQ5 | `rq5_anonymized_origseeds.md` | 156 |
| 12 次拟合后 0.40 对 0.46（原种子） | I RQ5 | `rq5_anonymized_origseeds.md` | 158 |
| 12 次拟合后 0.35（新种子） | I RQ5 | `rq5_anonymized.md` | 156 |
| 合格的报告模型 15/25 对 16/25（两套都是 15/25） | A、I RQ5 | `rq5_anonymized.md`、`rq5_anonymized_origseeds.md` | 200、202 |
| 小网络上 Forge 按墙钟时间不省 | A | `budget_evidence.md` | 287、289 起 |

说明：
- 摘要 347 词（按空格分词，公式算一个词），上限 350；投稿前按 ANS 的计数方式再核一次。
- 摘要里 RQ5 的 0.53 → 0.44 是"只差输入"的那一套；另一套是 0.43（`rq5_anonymized.md` 第 154 行）。引言里两套都给了。
- `ablation_llm_rand_real.md` 是 2026-11-17 新增的事后汇总。
- 2026-11-18：按作者决定，测试网络按 17 个一起报告。`test17_summary.md` 是当天在实验侧新增的汇总（`code/paper_summaries_test17.py`，只用已有记录）。第 1–50 次拟合的评估、随机修改变体、参照模型、匿名化只在其中 10 个网络（或其子集）上有，正文写作 "ten networks with extended evaluation"。

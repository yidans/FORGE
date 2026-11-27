# Forge → ANS：实验方案（protocol `ans-p5`）

固定于 2026-11-12，在看到任何对比结果之前写下。之后如需改动，必须换 protocol_id 并在本文件末尾的变更记录里写明原因；不允许看到结果后静默修改。

代码：`code/`；配置：`config.json`；评估缓存：`cache/<protocol_id>/`；搜索轨迹：`runs/<protocol_id>/`。

## 1. 研究问题

- RQ1 相同拟合次数下，Forge 与非 LLM 搜索的 GOF 谁好、谁更省拟合？
- RQ2 提升来自 Stage I 的初始候选，还是 Stage III 的修改？（2×2）
- RQ3 已知生成机制时能否恢复正确结构？干扰项误选率如何？
- RQ4 Forge 选出的机制，是否比搜索算法更接近**已发表模型或生成模型的机制**（机制层面的一致，不是逐项相同）？
- RQ5 匿名化后是否还有效？多次运行是否稳定？

## 2. 一次"评估"的定义（所有方法共用）

`evaluate(network, spec)` 是确定性函数，种子由 (network, spec) 派生，结果落盘缓存，所有方法共享。

1. **拟合**：dyad-independent 模型用 MPLE（此时即精确 MLE）；其余用 SA（`ergm` Stochastic-Approximation，控制参数同 WSDM 稿）。
2. **收敛**：SA 的 phase-3 t-ratio 最大绝对值 ≤ 0.3 视为收敛；不收敛则用上一次估计热启动重试、增益减半，最多重试 5 次。
3. **Density check**：30 次模拟，边数相对误差 ≤ 25%。
4. **GOF**：100 次模拟；统计量为 degree（有向网络为 in/out-degree）、edgewise shared partners、geodesic distance 的分布。
5. **Eligible** = 系数有限 ∧ 收敛 ∧ 模拟成功 ∧ density check 通过 ∧ GOF 可计算。
6. **q(M)** = max_k |z_k|，其中 z_k = (obs_k − mean_k) / sqrt(sd_k² + ε²)，ε = 0.5；所有 bin（含模拟方差为 0 的）都计入。原始模拟 bin 计数全部保存。
6a. **GOF 检验（合格门槛）**：对每个模拟网络，用其余模拟网络的均值和方差算它自己的 max|z|，得到 q 在模型下的参考分布；p = (1 + #{q_sim ≥ q_obs}) / (nsim + 1)。p ≥ 0.05 记为 **adequate**（模型能复现网络的度、共享伙伴和距离分布）。
6b. **BIC**：dyad-independent 模型用精确似然，其余用 bridge sampling 从拟合系数估计似然；BIC = −2·loglik + k·log(dyad 数)。
6b′. BIC 的惩罚项固定为 ergm 默认的 log(dyad 数)。log(节点数)、log(边数)、AIC 以及 GOF 门槛 α = 0.01 / 0.10 只作敏感性分析：每次评估都保存了 loglik、参数个数和 dyad 数，重排不需要重新拟合。
6c. **模型排序（所有方法共用，用于接受修改和报告模型）**：adequate 的模型优于不 adequate 的；两个 adequate 的模型比 BIC（低者优）；两个不 adequate 的模型比 q(M)（低者优）；不 eligible 的最差。
7. 墙钟上限：小网络 600 s，大网络 2400 s；超时算一次失败的拟合。

### 2a. 最终模型的收敛检查

搜索期间的收敛标准是 |t| ≤ 0.3。所有最终报告的模型在 S_eval 下重新拟合时，最多重试 8 次并以 |t| ≤ 0.1 为目标；eligible 仍按 0.3 判定，另外报告通过 0.1 的比例。

### 2b. 评估版本 S_eval-L（2026-11-13 新增，此后作为主评估；事后改动，见变更记录）

**改动原因。** S_eval 沿用搜索时的 MCMC 长度。在 UK faculty 和 Faux Dixon 上，S_eval 判为不可用的报告模型（多为 5 项以上）用加长的 MCMC 重估后在两组种子下全部可用（Forge 7 个、baseline 5 个），说明这两个网络上的失败是估计长度不够，不是模型本身的问题。这个结论在 Faux Magnolia 上不完全成立：那里有模型加长后仍然一组种子可用、另一组密度失控，2 项的 baseline 模型也有。因此 S_eval-L 同时加入"两组种子都可用"和"密度失控即判退化"两条规则。

**时点。** 这个评估版本是在看过全部 10 个测试网络的 S_eval 结果、以及 UK faculty、Faux Dixon、Faux Magnolia 三个测试网络的加长重估结果之后定的。论文中必须说明这一点，并在附录给出原 S_eval 下的全部结果。

**设置（对所有网络、所有方法相同）。**

1. MCMC 长度：SA interval 16384、burn-in 262144，phase 3 样本 4000；密度检查和 GOF 模拟 interval 20000、burn-in 2,000,000。即 config 里为"large"类已有的长度，加 4 倍的 phase 3 样本。这组数值在 2026-11-12 第一次加长重估提交前固定，此后未改。
2. 其余与 S_eval 相同：独立重新拟合；最多 8 次热启动，以 |t| ≤ 0.1 为目标，可用性仍按 |t| ≤ 0.3 判定；密度检查 30 次模拟、±25%；GOF 5 组 × 100 次模拟；合格门槛 p ≥ 0.05。
3. **两组种子**：s1 用 S_eval 的种子块，s2 用独立的种子块（seed_base + 10⁹）。**可用** = 两组都通过收敛和密度检查并得到 GOF；**合格** = 两组都合格。max|z| 和 BIC 取两组中较差（较大）的一个；系数报告 s1 的。
4. **密度失控即停（记为退化，不可用）**：阈值取 ergm 自己在 MCMLE 中默认使用的密度保护值，模拟网络的边数超过 max(10000, e³ × 观测边数)（e³ ≈ 20.1）即判失控。ergm 只在 MCMLE 中启用这个保护，SA 中没有，所以在评估程序里补上，检查两处：
   - 每次 SA 尝试开始前，从观测网络出发、在该次尝试的起始参数下，模拟 SA 第一阶段将要运行的那一段链（burn-in + phase1_n × interval 步，分 16 段），任一段结束时边数超过阈值、或 ergm 因超过阈值而中止，即判失控。第一次尝试就失控：记为 `DENSITY_RUNAWAY`，评估结束。热启动时失控：按"热启动失败"处理，保留此前最好的一次估计继续后面的检查（与原有规则一致）。
   - 密度检查和 GOF 的模拟带同一个阈值；密度检查的模拟因此中止的，记为 `DENSITY_RUNAWAY`。
   - 检查不改变随机数流：没有触发的评估，数值与不加这条规则时完全相同（已在本机验证）。
5. **时限兜底**：每个模型每组种子的墙钟时间上限 12 小时（单核），所有网络相同；到时限未结束记为不可用。依据：三个网络上已完成的 233 次加长评估中，218 次可用的全部在 0.86 小时内结束（中位数 0.10 小时），用时超过 1 小时的 3 次（3.7、3.9、9.5 小时）最后都是密度检查不过；大网络上可用模型在同样 MCMC 长度下的搜索评估不超过 0.27 小时，S_eval-L 的模拟量约为其 5 倍。12 小时是已观察到的可用模型最长用时的约 14 倍。定这个时限时已经知道 Faux Magnolia 有 10 个模型运行超过 13 小时未结束。
6. **范围**：10 个测试网络、4 个开发网络、5 个大网络上所有方法在报告预算（小网络 b = 7、12；大网络 b = 7）下的报告模型（按 6c 选出）和 best-q 模型；参照模型（`data/reference_models.json`）；Florentine 和 Kapferer 的全部 specification（oracle）。之后才运行的 LLM 各臂用同一套设置评估。
7. **环境**：S_eval-L 的全部评估都在 CARC 上做（ergm 4.12.0），包括开发网络，这样同一评估版本只有一个环境。搜索阶段的环境不变（开发网络在笔记本）。
8. 2026-11-12 已完成的三个网络的加长评估（当时没有第 4、5 条）在新规则下全部重跑，并与原结果逐一核对。

实现：`code/reeval_long.py`、`code/eval_spec.R`（`density_guard`，只在输入带该设置时启用；搜索和 S_eval 的行为不变）、`carc/reeval_long.sbatch`。缓存在独立的 protocol id `ans-p5-evalL-s1/s2` 下。

## 3. 种子

- **S_search**：搜索期间使用；每个网络一个固定的 GOF 种子，同一网络的所有候选共用。
- **S_eval**：只用于最终模型的重评；独立重新拟合 + 5 组互不相交的 100 次模拟。搜索过程从不读取 S_eval 的结果。

## 4. Specification 空间 Ω（所有方法共用）

- 必含 `edges`；至多 8 个 term；不含 `triangle`；每个 GW 家族至多一个 decay。
- 新增（对所有方法生效）：排除结构性共线组合——同一属性上 `nodemix` 与 `nodematch`/`nodefactor` 并存；`nodecov`+`nodeicov`+`nodeocov` 三者并存。
- 不满足 Ω 的提议不拟合、不计预算。

### 4a. Term library（p3，按规则生成，见 `code/build_library.R`）

在 WSDM 版 library 的基础上追加，规则对所有网络相同，新 term 必须能在该网络上编译：

- R1 结构项：每个已有的 GW 家族增加 decay = 1.0；`isolates`；无向加 `degree(1)`；有向加 `idegree(0)`、`odegree(0)`、`twopath` 和三种非传递型闭包 `dgwesp(type = ITP / OSP / ISP)`。
- R2 差异化同质性：已有 `nodematch(a)` 且不超过 8 个水平的类别属性，加 `nodematch(a, diff=TRUE)`。
- R3 有序属性的距离：对按 codebook 声明为有序的属性加 `absdiff(a)`（Faux 的 Grade、Glasgow 的 alcohol/drugs/smoking、Krackhardt 的 Level、Noordin 的 educ）。
- R4 二元协变量：同一批行动者上的其他关系作为 `edgecov`：Florentine 的 business；Krackhardt 的 friendship、reports_to、supervises；Lazega 的 coworker、friendship。
- 仍然排除：`triangle`、k-star、非固定 decay 的曲线项。
- 新增兼容规则：同一属性上至多一个 `nodematch` 变体。
- **Lazega 的分析关系改为 advice**（892 条有向边）。WSDM 版把 advice、co-work、friendship 三种关系并成一条边（1,574 条），这不是文献里任何一个被分析过的网络。
- 各网络 term 数：Kapferer 13、Florentine 20、Manufacturing 23、Bitcoin 23、Email-Eu 24、Faux Mesa/Magnolia 25、Twitch 25、Caltech 26、Enron 26、Faux Dixon 26、CollegeMsg 27、Krackhardt 39、Glasgow 43、Noordin 57、Lazega 61。
- 依据（事先记录）：Faux Mesa、Faux Magnolia 的公开生成模型用到 `nodematch(diff=TRUE)`、`absdiff("Grade")` 和 decay 1.0，旧 library 无法表达；旧 library 在无属性网络上只有 54–648 种组合。

## 5. 预算

- 单位：**尝试拟合一个本次运行中未评估过的 specification** 记 1 次；失败、不收敛、density 不过、超时都计入。
- 重复提议和不兼容提议不计预算；LLM 连续 3 次给出不可用提议则该次运行提前结束。
- 报告模型：前 b 次拟合中按第 2 节 6c 的排序最优者（并列取 term 少者）。所有方法用同一规则。
- 报告点：b = 7（3 个候选 + 4 轮修改，对应原 Forge）和 b = 12；另画 anytime 曲线。

## 6. 方法

| 名称 | Stage I（起点） | Stage III（修改） | 说明 |
| --- | --- | --- | --- |
| `forge3` | LLM 提 1–3 个候选（机制优先，WSDM 版 prompt） | LLM 看到合格状态、BIC、系数、分家族残差和全部已评估模型，每次给 3 个排序的单步修改，取第一个可用的 | **主结果，候选池不含任何 baseline** |
| `llm_rand` | LLM | 随机单步修改 | 2×2 |
| `rand_llm3` | 3 个随机 spec | LLM（同 `forge3`） | 2×2 |
| `rand_rand` | 3 个随机 spec | 随机单步修改 | 2×2；即 random local search |
| `hill_null` | edges-only | 随机单步修改 | 从空模型出发的首次改进爬山 |
| `stepwise` | edges-only | 每步评估全部单项添加、取最优 | 最速前向选择；预算内截断，另报不限预算所需拟合数 |
| `random` | — | — | 随机 spec（term 数均匀 1–7，再均匀取子集） |
| `tpe` | — | — | Optuna TPE，5 次随机启动；编码为"项数 k + k 个类别槽位"，保证每个采样都在 8 项上限内且兼容；目标值与第 2 节 6c 的排序单调一致 |
| `llm_bestof` | LLM 一次给出 12 个排序候选 | — | 只有 LLM 先验、没有统计反馈 |

- 所有局部搜索共用同一接受规则：候选模型按第 2 节 6c 的排序严格优于当前模型。
- TPE 的目标值与同一排序保持单调一致。
- 起点全部不 eligible 时回退到 edges-only（计 1 次拟合），对所有相关方法一致。
- LLM：`openai/gpt-5.4`（OpenRouter），temperature 0，top_p 1，max_tokens 4096，seed = 1000×rep + 调用序号；每次调用的 prompt、返回、token、费用、耗时全部落盘。

## 7. 数据集与规模

**开发网络**（只用于调 prompt、选 LLM；在主对比表里单列，不计入汇总统计，不用于 RQ4）：Kapferer、Florentine、Krackhardt、Glasgow，以及合成开发集 `syn_dev_*`。

**测试网络（主对比，10 个）**：Noordin Top、Faux Mesa、Faux Dixon（有向原版）、Faux Desert、Faux Magnolia、Lazega advice（71 人，co-work 和 friendship 作协变量）、Lazega partners（36 人）、Enron、Manufacturing、UK faculty。Faux Magnolia 虽有 1,461 个节点，但稀疏、可收敛，按小网络处理。
在 Forge 定稿（prompt 和 LLM 冻结）之前，不查看任何 LLM 方法在测试网络上的结果。

- 小网络：LLM 各臂预算 12、5 次重复（开发网络上已有的预算 15 的运行保留）；非 LLM 各臂预算 50、5 次重复；报告点 b = 7 和 12。anytime 曲线对 LLM 方法画到 12，对非 LLM 方法画到 50。
- 穷举 oracle：Kapferer（512 种）。

**RQ4 的网络**：Lazega partners（Bergm 包自带数据，36 个合伙人、115 条无向合作边，与文献中的版本边数一致），以及 Faux Mesa、Faux Magnolia、Faux Dixon、Faux Desert。全部是非开发网络。
- 参照模型：Lazega partners 用 `edges + nodematch("Office") + nodematch("Practice") + gwesp(0.5, fixed=TRUE)`；Faux 用 ergm 文档公开的生成模型的项（没有公开系数，只能做项层面的比较）。
- 比较在**机制层面**进行（term 家族 + 属性，不区分 decay 取值和 `diff` 变体）。不为了让某个参照模型可表达而向 library 加 term。
- 论文里给出"参照模型是否可表达"的表，并标出哪些是因为 p3 的 library 扩充才变得可表达的。必须披露：p3 扩充 library 的依据里提到了 Faux 的生成模型（`diff=TRUE`、`absdiff("Grade")`、decay 1.0）。
- 已知情况：Faux Magnolia 的 6 个项全部可表达；Faux Mesa 每个项都可表达但共 10 项，超过 8 项上限，只能按机制层面报告；Faux Dixon 需要 `idegree(0:1)`、`odegree(0:1)`、`gwesp(0.1)` 和 `bd(maxout=10)`，不可表达；Faux Desert 的生成模型在本机 ergm 4.9.0 文档中没有列出，使用前需按在线文档核实。

**大网络（规模化一节，5 个）**：Caltech36、Email-Eu-core、CollegeMsg、Bitcoin-Alpha、Twitch-RU。
- 主报告点 b = 7；方法为 Forge、random、TPE；3 次重复；在 CARC 上运行。
- MCMC 设置加长（SA 间隔 16,384，GOF 与 density 的间隔 20,000、burn-in 2,000,000），SA 最多重试 2 次，单次评估上限 3 小时。
- 与小网络一样要求收敛。不收敛的模型不参与 q 或 BIC 的比较；报告的是拟合成功且收敛的比例、得到 eligible 模型的比例和单次拟合耗时。大网络不计算 bridge-sampling BIC。
- Tapered ERGM、MPLE + 参数 bootstrap、局部依赖模型只在 Discussion 中作为可替换后端讨论，本文不实现。

**分块复现（运行前固定）**：Caltech36 的 house 和 Email-Eu-core 的 department。
- 只用不少于 40 人的块；在规模最大的块上运行 Forge 得到 specification，在其余块上固定该 specification 重新拟合。块之间的边被丢弃，论文中说明。
- 判断标准：同样的项能估计且收敛、符号一致；不比较系数大小（子网络上的参数不能直接外推）。
- 只有在跨块合并系数（meta-analysis）时才给 edges 加 −log n 的 offset。

**合成测试集**：见第 7a 节。

### 7a. 合成测试集：三种描述条件（`code/gen_synthetic3.R`，2026-11-12 生成，运行 LLM 方法前固定）

- 10 种生成模型：只有 edges、互惠、同质性、闭包、度异质性、数值相似性、同质性+闭包、互惠+同质性+闭包，以及两个多机制模型（无向 5 项、有向 6 项）。加入多机制模型是为了检验 BIC 的惩罚不只是在奖励小模型。
- 每种 10 个网络、120 个节点，共 100 个（种子与开发集不相交）；另有 500 节点的一组在 CARC 上运行。
- 每个行动者有 4 个属性：一个 4 水平类别属性和一个数值属性在部分生成模型中起作用，另一个 3 水平类别属性和另一个数值属性与连边完全无关。候选 term 12–13 个。
- **同一张网络写三遍，只改属性名和领域描述**：
  - `neu` 无信息：中性名字（group、team、x、score）和中性描述；
  - `con` 一致：真正起作用的属性用实质上说得通的名字（department、tenure），不起作用的属性用明确是任意分配的名字（badge_color、locker_zone、id_hash、ticket_number）；
  - `mis` 误导：把说得通的名字给不起作用的属性，把任意的名字给起作用的属性。
- 描述只说明节点、连边和属性是什么，不提生成模型。数据集名一律是不带含义的编号。
- 搜索类 baseline 不读描述，只在 `neu` 上运行一次；Forge 在三种条件下各运行一次（预算 12）。
- **LLM 方法只在每种生成模型的第 01–06 号网络上运行**（120 节点：60 个网络 × 3 种描述 = 180 次 Forge 运行；消融臂只跑 `neu`）。主表中 baseline 也只取这 60 个网络做配对比较；baseline 在全部 100 个网络上的结果放附录。500 节点一组 Forge 只跑 `neu`（50 个网络）。子集按编号取前 6 个，在任何 LLM 方法运行于测试集之前确定，与结果无关。
- 指标：机制层面的精确恢复、precision / recall、干扰项（与连边无关的属性）被选入的比例；分别在 Stage I 之后和最终模型上计算。
- 预期（事先写下）：Stage I 的 precision 应为 con > neu > mis；统计把关之后三者差距应缩小。若 mis 条件下最终模型仍大量选入"名字说得通但与连边无关"的属性，如实报告为 LLM 先验的风险。
- 开发集（`syn3_dev_*`，每种 2 个）可用于调 prompt；测试集（`syn3_test_*`）不可以。

### 7b. 选择 LLM 的规则（2026-11-12，在运行候选模型之前写下）

- 候选：`openai/gpt-5.4`（WSDM 版所用）、`openai/gpt-6.1-sol`、`anthropic/claude-sonnet-5.5`、`openai/gpt-6.1-terra`（低成本候选）。全部经 OpenRouter，同一套 prompt 和参数。
- 只用开发数据：三条件合成开发集每种生成模型取第 1 个网络（10 个网络 × 3 种描述 = 30 次运行，预算 12），加 Krackhardt 和 Glasgow 各 3 次重复（预算 12）。
- 按顺序比较，前一条分不出再看后一条：
  1. 合成开发集上 b = 7 时机制层面的精确恢复（三种条件合并）；
  2. 最终模型选入无关属性的运行数（越少越好）；
  3. 两个真实开发网络上 b = 7 时报告模型合格的运行数，再看 BIC 中位数；
  4. 不可用回复的比例（无法解析或三次连续无可用修改）；
  5. 费用。
- 精确恢复相差不超过 2 次运行（30 次中）视为分不出。
- 选定后模型与 prompt 一起冻结；其余候选的结果作为"换模型的稳健性"报告。

### 7c. 冻结的 Forge（2026-11-12）

- **Stage I**：WSDM 版的机制优先 prompt（`llm_candidates`，1–3 个排序候选）。当天试过的两种改法（v2 的"复杂度分级"、v4/v4b 的"随机图参照值"）在开发网络上都没有胜过它，未采用。
- **Stage III**：v3（`stage3_prompt_v3`）：看到合格状态、BIC、系数、分家族残差和全部已评估模型；每次给 3 个排序的单步修改，取第一个可用的。
- **LLM**：`openai/gpt-5.4`，temperature 0，top_p 1，max_tokens 8192，每次调用固定 seed。
- **选择依据**（按第 7b 节的规则，四个候选各 36 次开发运行，明细见 `analysis/development/model_selection_2026-11-12.txt`）：

| 候选 | ① 合成开发集 b=7 精确恢复（/30） | ② 选入无关属性 | ③ 真实开发网络 b=7 合格（/6） | ④ 不可用回复 | ⑤ 费用 |
| --- | --- | --- | --- | --- | --- |
| GPT-5.4 | 22 | 0 | 5 | 0/398 | $4.13 |
| Claude Sonnet 5.5 | 21 | 0 | 4 | 6/373 | $6.01 |
| GPT-6.1 Sol | 23 | 0 | 2 | 1/399 | $4.66 |
| GPT-6.1 Terra | 23 | 0 | 1 | 0/371 | $2.45 |

  ① 四者相差不超过 2 次，分不出；② 全为 0；③ GPT-5.4 最多，据此选定。GPT-5.4 与 Sonnet 5.5 在 ③ 上只差 1 次且 BIC 接近，但 ④ 和 ⑤ 同样指向 GPT-5.4。
- 冻结后不再修改 prompt、模型或流程。其余三个候选的结果作为"换模型的稳健性"报告。
- 代码中的方法名：`forge3`（主结果）、`llm_rand`（LLM 起点 + 随机修改）、`rand_llm3`（随机起点 + LLM 修改）、`rand_rand`（随机起点 + 随机修改）、`llm_bestof`（只有 LLM 先验）。

## 8. 分析（事先固定）

- 每个网络、每个方法：b = 7、12 时 5 次重复的 best-q 中位数；与穷举最优的 regret 和百分位（有 oracle 的网络）。
- 网络间配对比较只在测试网络上做：Wilcoxon 符号秩检验，Holm 校正；S_eval 置信区间重叠记为平局。开发网络的结果单列。
- 敏感性：BIC 惩罚项（log 节点数、log 边数、AIC）和 GOF 门槛 α（0.01、0.10）；有余力时对最终模型做留出预测检查。
- `stepwise` 在文中称为"最速前向选择"，不等同于 El-Zaatari 等的随机逐步方法；该方法若能在半天内按原文实现则另加一臂，否则在文中说明区别。
- 匿名化实验按数据集知名度分层报告。
- 所有最终模型用 S_eval 重评后再报告；同时报 RMS、Q95、PBIC、term 数。
- 不利结果如实报告。

### 8a. 主表（2026-11-13 改定；事后改动，上面第 8 节的原文保留不动）

- **主表**：S_eval-L 下，按第 2 节 6c 的排序（先合格，再比 BIC；不合格的比 max|z|；不可用的最差），在每个网络内对所有方法的所有重复排名，取各方法的平均名次；测试网络间 Wilcoxon 符号秩检验，Holm 校正。网络仍分为"至少一个方法得到合格模型"和"没有方法得到合格模型"两组，后者只描述、不计胜负。
- **附录**：(i) 同一张表在原 S_eval 下的结果；(ii) 第 8 节原文规定的 best-q 中位数分析，在 S_eval 和 S_eval-L 下各一份。
- 第 8 节原文的分析（best-q 中位数，S_eval）是唯一在看到测试结果之前固定的分析。主表的排序口径（2026-11-12 补充）和评估版本（2026-11-13 改定）都是事后定的，论文中必须写明，两种设置下的结果都要报告。
- 参照：主表旁给出参照模型（已发表模型、生成模型）和 oracle（Florentine、Kapferer 穷举中按 6c 最优的模型）在 S_eval-L 下的结果，用来说明各方法离它们有多远。Florentine、Kapferer 是开发网络，这部分只作描述。

## 9. 优先级

1. 小网络主对比（baseline 已在跑）和 Forge 定稿。
2. 合成测试集的"一致 / 无信息 / 误导"三种描述条件。
3. 大网络 b = 7（CARC 后台）。
4. El-Zaatari 一臂、留出预测检查。

## 变更记录

- 2026-11-12 `ans-p1` → `ans-p2`：SA 最大重试 2 → 5；收敛纳入 eligible。依据：Kapferer 穷举校准（p1 下 q 最低的两个模型都未收敛，收敛后 q 从 1.97 变为 2.55）。p1 缓存已删除，未用于任何对比。
- 2026-11-12 `ans-p2` → `ans-p3`：term library 按第 4a 节规则扩充；Lazega 改为 advice 关系；TPE 把互斥变体编码为一个类别变量。评估定义未变，旧 library 内的缓存拟合沿用（Lazega 除外）。p2 下已完成的运行（`runs/ans-p2/`）只作开发诊断，不进入论文。
- 2026-11-12 `ans-p3` → `ans-p4`：模型排序由“q 最低”改为“先 adequate，再比 BIC”（第 2 节 6a–6c），对所有方法生效；Stage III prompt 相应改写（v3）。依据是开发集上的两个观察，均在 p3 下、只用开发网络得到：(1) 24 个合成开发网络的子集上，按 q 严格下降接受修改会把无关属性选进来，Stage III 后精确恢复从 3/12 降到 0/12；例如 homophily 网络上“真模型 + 两个干扰项”的 q（1.49）低于真模型（1.56），而 BIC 正确地偏向真模型（2491 对 2507）。(2) q 只由度、共享伙伴、距离分布构成，对属性和二元协变量机制是否被纳入不敏感。p3 及更早的运行只作开发诊断，不进入论文。
- 2026-11-12 `ans-p4` → `ans-p5`。逐条改动与原因：
  1. **BIC 惩罚项不变**（log dyad 数，ergm 默认）；其他惩罚项和 α 作敏感性。原因：惩罚项取值在文献中有争议（Hunter 等 2008；HOPE），用软件默认值最不任意，同时必须报告结论对它是否敏感。
  2. **term 上限保持 8**。原因：提高上限要重跑全部搜索；Faux Mesa 的 10 项生成模型改为按机制层面报告。
  3. **Faux Dixon 换成 ergm 的有向原版**（248 节点、1,197 条有向边）。原因：此前转成了无向图，与其公开的生成模型不对应。无向版的缓存和运行作废。
  4. **新增网络**：Faux Desert、UK faculty、Lazega partners。原因：增加带节点属性、外生与内生机制都可提出的可拟合网络；Lazega partners 是文献中实际被分析的版本。Lazega advice 保留在主对比中。
  5. **RQ4 改名并限定网络**（机制层面一致；Lazega partners + 4 个 Faux，全部非开发网络）。原因：Florentine 和 Glasgow 是开发网络，在其上调过 prompt 后不能再用来和已发表模型比较；Faux 只公开了项。
  6. **开发网络在主对比中单列**，汇总统计只算测试网络。原因同上。
  7. **最终模型在 S_eval 下按 |t| ≤ 0.1 检查并报告通过率**。原因：0.3 比文献常用的 0.1 宽（Lubbers & Snijders 2007）。
  8. **大网络要求收敛，不收敛的模型不比 q 或 BIC**，b = 7 为主报告点，MCMC 设置加长。原因：校准显示原设置下模拟未充分混合，GOF 虚好；不收敛的估计不能作为比较依据。这取代了当天早些时候"大网络不要求收敛"的口头决定。
  9. **分块复现规则**写入第 7 节。原因：必须在运行前固定块的选取和判断标准。
  10. 评估定义、小网络的搜索规则和 library 均未改变，p4 下未受影响网络的缓存与运行原样沿用（目录改名为 `ans-p5`）。Faux Magnolia 改按小网络的 MCMC 设置运行（它稀疏、可收敛），p4 下没有它的运行。
- 2026-11-12 p5 内的修正（只影响 `tpe`）：原先"每个 term 一个 0/1 变量"的编码在 library 超过约 20 个 term 时几乎只产生超过 8 项上限的模型，TPE 在 Glasgow 等网络上一次拟合都没做就结束。改为"项数 k + k 个类别槽位"的编码。这是 baseline 的缺陷，修正方向对 baseline 有利。所有 TPE 运行（开发网络、测试网络、合成集、大网络）删除后重跑；评估定义和其他方法不变，缓存的拟合沿用。发现于核对开发网络表格时，此时尚未在任何测试数据上运行 LLM 方法。
- 2026-11-12 p5 内的缩减（出于费用，在任何 LLM 方法运行于测试数据之前决定）：(1) 合成测试集上 LLM 方法只跑每种生成模型的前 6 个网络；(2) 测试网络上 LLM 各臂的预算由 25 降为 12，报告点本来就是 7 和 12；(3) 选模型的候选由 5 个改为 4 个：去掉 Gemini 4 Carbon 和 DeepSeek v4.1 Flash，加入低成本的 GPT-6.1 Terra。去掉的两个模型在第一次对比中因账户余额耗尽，分别只有 12 次和 0 次有效运行，没有据此得出任何结论。已有的有效运行（GPT-5.4 30 次、Sonnet 5.5 30 次、GPT-6.1 Sol 21 次）保留，只补缺失的部分。
- 2026-11-12 模型选定并冻结 Forge（第 7c 节）。第一次模型对比因 OpenRouter 账户余额耗尽作废，受影响的 87 次运行删除后重跑；LLM 客户端改为余额不足或无返回时中止运行，并增加按批次的硬性费用上限。冻结时尚未在任何测试数据上运行 LLM 方法。
- 2026-11-12 19:34 PST **在看到测试网络结果之后补充的分析，第 8 节原文未改。** 背景：p4 把模型排序改为"先合格再比 BIC"（第 2 节 6c），第 5 节规定报告模型按 6c 选出，但第 8 节的主分析仍写着"best-q 中位数 + Wilcoxon"，两处没有同步。这一不一致是在 Forge 已经跑完 10 个测试网络、并且已经看过按 6c 排序的初步对照之后才被指出的。处理方式：
  1. **(A) 严格按第 8 节原文做**：每个网络、每个方法在 b = 7、12 时 5 次重复的 best-q 中位数（best-q 解释为前 b 次拟合中 eligible 模型的最低 max|z|，取该模型的 S_eval 值）；测试网络间 Wilcoxon 符号秩检验，Holm 校正；S_eval 区间重叠记为平局。这是事先固定的分析。
  2. **(B) 补充**：按 6c 排序的平均名次（每个网络内把所有方法的所有重复按 6c 排名，取各方法的平均名次；测试网络间 Wilcoxon，Holm 校正）。理由是第 5 节已规定报告模型按 6c 选出。**(B) 是事后补充，论文中必须标明为 post hoc。** 两种结论都报告，不以其中一种取代另一种。
  3. 主表把"至少有一个方法得到合格模型"的网络和"所有方法都没有合格模型"的网络分开；后者只作描述，不计胜负。分组本身也是看到结果后定的。
  4. 2026-11-12 当天向作者汇报过的"7 胜 2 负 / 6 胜 3 负"来自一种既非 (A) 也非 (B) 的临时比较（各方法取居中的报告模型按 6c 比较，用的是搜索种子），不进入论文。其中 Faux Dixon 当时 Forge 只完成 4/5 次，不应计为胜。
  5. "Forge 在有节点属性的网络上赢、在没有属性的网络上输"之类的解释没有事先写成假设，只能作为探索性分析；反例已知（UK faculty 有属性而 Forge 未胜出；Enron 有 role 属性）。
  6. 费用上限只用于防止意外超支，不得用来截断任何一臂；接近上限时提高上限（测试网络批次由 $17 提高到 $24）。
  7. 顺序：一批运行结束后先做 S_eval 重评，再更新任何表格。
  实现：`code/reeval.py`（同时重评 6c 报告模型和 best-q 模型）、`code/report.py`（两种分析和分组）、`code/diagnose_stage1.py`（只诊断，不改动 Forge）。
- 2026-11-12 21:54 PST **记录：开发集的局限（事后发现，未改动冻结的 Forge、未改动任何评估设置）。** Forge 的 Stage I 在 Manufacturing 和 Enron 上 15 个候选全部不可用（Manufacturing：密度检查拒绝 12、不收敛 3；Enron：密度检查拒绝 13、不收敛 2），5 次运行全部退回 edges-only。这个失效在开发阶段观察不到，原因是开发集的构成：
  1. 开发集里有密度高的网络（Krackhardt 0.45，21 节点；Kapferer 0.21，39 节点），但没有"既稠密又大"的网络。每条边的平均共享伙伴数，开发集最高是 Krackhardt 的 5.2；Enron 是 8.1，Lazega advice 11.5，Manufacturing 30.2。开发集里也没有"稠密核心加一批度数接近 0 的节点"的结构（Manufacturing 有 27 个入度为 0、13 个出度为 0 的节点）。
  2. 开发网络上 Stage I 没有整体失效：Glasgow 15/15 可用，Krackhardt 12/15 可用（3 个被密度检查拒绝，当时没有追查）；冻结的 Forge 尚未在 Florentine、Kapferer 上运行。
  3. 因此冻结的 prompt 和模型选择没有在这类网络上受过检验；Manufacturing 和 Enron 的结果按原样报告，不据此修改 Forge。
  4. 诊断（只用已有日志和已有模拟，无新拟合、无 LLM 调用）见 `analysis/dense_diagnosis/dense_diagnosis_2026-11-12.md`，脚本 `code/diagnose_dense.R`。要点：gwesp 在这两个网络上与边数几乎共线（模拟间相关系数中位数 Manufacturing 0.998、Enron 0.973），但 Krackhardt、Lazega advice、UK faculty 也是 0.97–0.99，所以共线本身不足以解释失效；度数类 GW 项不与边数共线，而是在模拟间几乎为常数，且观测值远离模型能产生的范围。跨网络的这些比较是事后的、探索性的。
  5. 如果之后做"考虑可估计性的 Stage I"第二轮，它是新的方法版本：需要新的 protocol id、新的开发/测试划分（在此前未用过的稠密有向网络上，一半开发、一半测试），并在论文中与本轮冻结版本的结果并列报告。Manufacturing 和 Enron 已被看过，不能再充当第二轮的测试网络。
- 2026-11-12 22:04 PST **诊断性补充（在看到测试网络的 S_eval 结果之后做的；不改变主结果，不调用 LLM，Forge 未改动）。** 背景：S_eval 下 Forge 在 UK faculty、Faux Dixon、Faux Magnolia 上的多数报告模型被判不可用（不收敛或密度检查不过），而它们在搜索种子下的 max|z| 低于 baseline。
  1. **长 MCMC 重估**（`code/diag_long.py`，`carc/diag_long.sbatch`）：这三个网络上所有方法（Forge、LLM Stage I + 随机修改、五个 baseline）在 b = 7、12 时的全部报告模型（123 个不同模型），不论 S_eval 下是否可用，都用同一组加长设置重估。设置在提交前固定，取 config 里已为"large"类定义的 MCMC 长度：SA interval 16384、burn-in 262144（均为原来的 16 倍），phase 3 样本 4000（原 1000）；密度检查和 GOF 模拟 interval 20000、burn-in 2,000,000（原来的 20 倍）；单次评估时限放宽。收敛循环（最多 8 次热启动）、收敛阈值（0.3，另记 0.1）、密度容许范围、GOF 和合格判定都与 S_eval 相同。每个模型估两遍：s1 用 S_eval 的种子，s2 用独立的种子块。结果放在单独的 protocol id（`ans-p5-diaglong-s1/s2`）下，主缓存和主表不受影响。
  2. **项数统计**（`code/term_count_report.py` → `analysis/term_count_vs_usability.md`）：各方法报告模型的项数分布，以及项数与 S_eval 下是否可用的关系。纯描述，无新拟合。
  3. 这两项在论文中只能作为诊断性补充，标明 post hoc。主对比仍然是第 8 节的 (A) 和事后补充的 (B)，判定规则不变：S_eval 下不可用的模型仍按不可用计。
- 2026-11-13 14:12 PST **新增评估版本 S_eval-L 并改为主评估；主表改为 6c 平均名次（均为事后改动）。** 作者决定。此时已看过：全部 10 个测试网络的 S_eval 结果和两套分析（A、B）；UK faculty、Faux Dixon（全部完成）和 Faux Magnolia（123 个模型中 10 个未结束）的加长重估结果。
  1. 规则见第 2b 节和第 8a 节，在提交其余网络的重估之前写下。第 8 节原文未改。
  2. 我在作者给定的规则之外自行定下、请作者确认的数值：密度失控阈值（ergm 的 MCMLE 默认值 max(10000, e³ × 观测边数)）；时限 12 小时；两组种子的合并方式（合格须两组都合格，max|z| 和 BIC 取较差者）；S_eval-L 全部在 CARC 上评估；三个已完成的网络在新规则下重跑。
  3. 对"跑不完的模型都是密度失控"的核对：2026-11-12 的加长重估中，Faux Magnolia 上未结束的 10 个模型（13 个进程，均已运行 13.8 小时以上，全部停在 SA 第一阶段）里，6 个在 S_eval 下是密度检查不过或超时，另外 4 个在 S_eval 下可用、在另一组种子的加长重估下也可用（其中包括 Forge 唯一合格的那个报告模型）。也就是说，卡住的不全是"模型退化"，也有"同一个模型在某一组种子下的某次热启动走进了失控区域"的情况。新规则对这两种情况的处理不同：前者第一次尝试即判退化；后者保留此前的估计继续检查。
  4. SA 的起始参数由 ergm 在调用内部产生（对二元组做随机抽样后的 MPLE，随种子变化）：Faux Magnolia 上 `edges + gwesp(1)` 的全样本 MPLE 是 (−7.38, 1.94)，链稳定在约 850 条边；抽样 MPLE 为 (−7.43, 2.22) 时链在 44 万步内超过 19,564 条边。失控与否对起始值很敏感，这是该模型在这个网络上接近退化边界的表现。
  5. 2026-11-12 的加长重估作业（`ans-p5-diaglong-s1/s2`）在提交新作业前取消；其结果文件 `analysis/diag_long_s{1,2}.jsonl` 和 `analysis/diag_long_report.md` 保留作为记录，不再更新。
- 2026-11-13 16:40 PST **事后的描述性核对（`code/posthoc_checks.py` → `analysis/posthoc_checks.md`），不改任何规则。** 此时已看过 S_eval-L 下的主表初版（696 个模型中 8 个未结束：Enron、Faux Magnolia、Twitch RU）。
  1. S_eval 与 S_eval-L 之间报告模型状态的变化，按方法列出。
  2. 发现并记录一处实现与第 2 节文字不一致的地方：`nodematch(diff=TRUE)`、`nodemix`、`isolates`、`idegree(0)` 等项在观测计数为 0 时，ergm 给出负无穷的系数（存为约 −4.5×10¹⁵）。程序的 `coef_ok` 把它当作有限，所以这类模型可以是"可用"甚至"合格"；其中一部分算不出对数似然，没有 BIC，在 6c 排序里按 max|z| 排在所有有 BIC 的合格模型之后。从搜索阶段起所有方法、两个评估版本都是这样处理的，**现在不改**。大网络上的模型没有无穷系数也没有 BIC，这是第 7 节规定的（大网络不计算 bridge-sampling BIC），不是故障（当天稍后核对后补记）。
  3. 受影响的报告模型全部来自 baseline（测试网络上 b = 7 时 3 个、b = 12 时 6 个"合格但无 BIC"的重复；Forge 为 0）。三种处理（现行；无 BIC 记为不可用；合格但无 BIC 的排在最前）下，主表的方向和 p 值相同。
  4. 第 8a 节的主表只在"至少一种方法达到合格"的网络上计分（b = 7 时 4 个，b = 12 时 6 个）。4 个网络时双侧 Wilcoxon 的最小可能 p 值是 0.125，6 个网络时是 0.031（对五个 baseline 做 Holm 校正后 0.156），即这个检验即使 Forge 在每个网络上都更好也达不到 0.05。作为补充，另算了同一排序在全部 10 个测试网络上计分的结果。这是看过主表之后加的，论文里只能作为标明事后的补充，不能替换主表。
  5. `code/report_refs.py` 里"合格"的计数改为与主表一致（原来只数有 BIC 的合格模型）。
- 2026-11-13 23:18 PST **合成测试集上 Forge 的结果（120 节点，180 次运行全部完成）和两处分析脚本的补充。** 不改任何规则。
  1. `code/recovery.py` 增加 `--root`（读 `carc_results/`）、`--max-replicate`（第 7a 节规定的 01–06 号）和"Stage I"一行（第一个 LLM 候选模型，不论是否可用）；指标的定义不变。
  2. 新增 `code/recovery_paired.py` → `analysis/recovery_syntest.md`：同一批 60 个网络上 Forge 与各 baseline 精确恢复的配对比较（精确 McNemar 检验）和按生成模型的分解。**这个检验没有事先规定**，是看过恢复率之后加的，论文里须标明。
  3. 500 节点合成集上的 Forge（第 7a 节，`neu`，50 次）在余额核对后提交（余额 11.80 美元；按 120 节点每次最多 0.143 美元估计，最多约 7.2 美元，加上大网络 Forge 剩余不到 1 美元）。
  4. 作者当晚决定暂不跑其余消融臂（测试网络上的 `rand_llm3`、`llm_bestof`，合成测试集上的 `llm_rand`、`rand_llm3`）。
  5. 观察到密度失控规则在小网络上不会触发：阈值下限是 10,000 条边，Kapferer（39 个节点，最多 741 条边）这样的网络永远到不了。Kapferer 穷举在第一组种子下有 1 个 specification 运行超过 8 小时仍未结束，由 12 小时时限兜底。规则不改。
- 2026-11-14 03:38 PST **S_eval-L 在 10 个测试网络和 4 个开发网络上全部结束；因计算环境故障重跑的几处；500 节点合成集上 Forge 的结果。** 不改任何规则。
  1. S_eval-L 主作业两组种子各 696 个模型全部有记录。Faux Magnolia 上最后 4 个模型到 12 小时时限，记为 TIMEOUT（不可用）。主表（`analysis/report_main.md`）在测试网络和开发网络上为终版。
  2. **因内存不足被杀掉的评估，换更大内存重跑**（Slurm 把进程强制结束，`returncode` 为 -9，记录成 CRASH；这不是模型本身的结果）。全部运行轨迹和 S_eval-L 记录里的 CRASH 逐一核对过，只有下面几处：
     - S_eval-L：Bitcoin 上两个 baseline 的报告模型各在一组种子下被杀（`edges + gwidegree(0.5)` 在 s1，`edges + gwodegree(0.25)` 在 s2），另一组种子下都可用。按"两组都可用才算可用"它们被记成不可用，对 baseline 不利，所以重估。`code/reeval_long.py` 增加 `--redo-status`，新结果写入 `reeval_long_s{1,2}_bitcoin_redo.jsonl` 并取代原来的 CRASH 行，原行保留。
     - 搜索阶段：Bitcoin 上 Forge 第 1、2 次运行的第一个候选模型被杀（Forge 的大网络作业 3 个并行进程共 48 GB，baseline 的是 60 GB，是我设置不一致）。这两次运行重跑：Stage I 的 LLM 提案按原记录重放（prompt 相同则不再调用），之后的步骤重新进行。第 3 次运行没有受影响，保留。
  3. **因 /scratch1 文件系统故障失败的运行，重跑**：Twitch 上 Forge 的 3 次运行在 2026-11-13 18:37–23:41 之间全部报错（`Input/output error`、`Cannot send after transport endpoint shutdown`），没有一次写出结果。两个被故障打断的评估（一个候选模型、一个只含 `edges` 的模型）移出缓存后重跑，Stage I 提案同样重放。到 3 小时时限的评估是正常的超时，保留不动。Twitch 上 TPE 有一个 CRASH 是 2026-11-12 R 自身异常退出，不属于这两类，保留。
  4. 被替换的缓存记录移到 CARC 的 `/scratch1/yidans/forge_ans/cache_quarantine_2026-11-14/`，第一次尝试的运行目录保存在 CARC 的 `~/forge_ans/superseded_2026-11-14/first_attempt/` 和本地 `archive/superseded_2026-11-14_first_attempt/`。重跑的内存为 150 GB，其余设置、种子都不变。重跑前账户余额 6.23 美元，这 5 次运行预计不到 0.5 美元。
  5. 小网络（测试、开发、合成）的搜索轨迹里没有 CRASH，不受这两类故障影响。
  6. 500 节点合成集上 Forge 的 50 次运行全部完成（5.57 美元）。`code/recovery_paired.py` 增加 `--truth`、`--max-replicate` 两个参数以便用于 500 节点集，120 节点集的输出不变。结果追加在 `analysis/recovery_syntest.md`。
  7. 新旧长 MCMC 结果的一致性（`code/check_long_vs_diag.py`）：233 个可比的模型里 229 个完全相同，4 个不同，都是两边均不可用（DENSITY_REJECT 变为 DENSITY_RUNAWAY 3 个、变为 SIM_FAIL 1 个）。
- 2026-11-14 09:22 PST **重跑的结果；Florentine 穷举结束。** 不改任何规则。
  1. Bitcoin 上两个 baseline 模型在更大内存下重估，两组种子下都可用（max|z| 约 3,330–3,380），不再记为不可用；random 在 Bitcoin 上由"没有可用模型"变为 max|z| 3,370.8。
  2. Bitcoin 上 Forge 第 1、2 次运行重跑完成：原先被杀掉的第一个候选模型这次跑完，结果是不收敛；两次运行最后报告的仍是只含 `edges` 的模型。Twitch 上 Forge 的 3 次运行重跑完成，报告的也都是只含 `edges` 的模型。5 次重跑共花 0.21 美元。Twitch 上这个模型的 S_eval-L 已提交（`reeval_long_s{1,2}_largeforge_twitch.jsonl`）。
  3. Florentine 穷举 36,248 个 specification 在两组种子下全部评估完；Kapferer 512 个全部评估完（其中 1 个在第一组种子下到 12 小时时限）。结果在 `analysis/report_references.md`。
- 2026-11-14 12:32 PST **Twitch 上 Forge 报告模型的 S_eval-L 结束；实验部分全部完成。** 不改任何规则。
  1. Twitch 上 Forge 3 次运行报告的同一个模型（只含 `edges`）在两组种子下都可用，max|z| 为 28,362.0 和 28,251.8（取较差的 28,362.0）。作业正常结束，没有内存不足或文件系统报错。
  2. `analysis/report_main.md` 重出，不再有"未完成"的提示。大网络上没有任何方法得到合格模型；Twitch 上 Forge 的 max|z|（28,362）比 random（21,679）和 TPE（23,834）都差。
- 2026-11-15 11:53 PST **敏感性分析（第 2 节 6b′、第 8 节事先规定）和 RQ4 的机制比较（第 7 节）。** 都只用已有记录，不重新拟合，不改任何规则。
  1. `code/sensitivity.py` → `analysis/sensitivity.md`：BIC 惩罚项（log dyad 数、log 节点数、log 边数、AIC）× GOF 门槛 α（0.05、0.01、0.10）共 12 种组合下，对 S_eval-L 的同一批报告模型重新排序。每次评估的准则值按 BIC + k·(新惩罚 − log dyad 数) 计算，k 取 ergm 自己计入的参数个数（由 BIC 和 loglik 反推，不含固定为负无穷的系数）；主设定下与主表逐网络完全一致（脚本里有断言）。**局限**：搜索过程中接受修改、选报告模型用的是 α = 0.05 和 log dyad 数，这里只改最终评分，各次运行报告的模型不变。α = 0.01 在 100 次模拟下接近分辨率下限（最小可能的 p 是 1/101）。
  2. `code/rq4_overlap.py` → `analysis/rq4_mechanisms.md`：5 个 RQ4 网络上，各方法报告模型的机制与已发表模型或生成模型的比较。第 7 节规定了网络、参照模型和比较层面（term 家族 + 属性），**没有规定指标**；指标（precision、recall、精确一致，沿用合成集的定义；Jaccard 作单一汇总）是今天定的，定的时候已经看过主表。有向网络上需要的两处对应也是今天、在跑这个分析之前定的：`nodeifactor`/`nodeofactor` 算作 `nodefactor`（有向网络的 library 里没有 `nodefactor`），`dgwesp` 算作 `gwesp`。另加一个更粗的分组（同质性、活跃度、互惠、闭包、度、two-path）作补充，不在 protocol 里。
  3. Faux Dixon 和 Faux Desert 的生成模型按本机 ergm 4.9.0 的帮助页核对（`faux.dixon.high`、`faux.desert.high`，两者公式相同），第 7 节"Faux Desert 使用前需核实"一条至此完成。这两个模型在 library 里不可表达，只做机制层面的比较，不做评估。
  4. 5 个网络时双侧 Wilcoxon 的最小可能 p 值是 0.0625，RQ4 只作描述，不做检验。
- 2026-11-15 12:00 PST **匿名化实验（RQ5）：运行前的规定。** 作者当天决定跑。Forge 不改（prompt、模型、流程同第 7c 节），只改给它看的输入。以下各点在提交任何运行之前写定。
  1. **范围**：5 个 RQ4 网络（Lazega partners、Faux Mesa、Faux Magnolia、Faux Dixon、Faux Desert）；只跑 Forge（`forge3`），每个网络 5 次重复，预算 12，报告点 b = 7、12。baseline 不看名称和描述，不需要重跑。
  2. **匿名化规则**（`code/make_anon.py`、`code/make_anon.R`；对应关系存 `data/anon_map.json`，不给 LLM）：数据集名改为 `network_<5 位数>`；描述改为合成集 `neu` 条件的中性句式（去掉 "synthetic" 一词）；属性名改为 `attr1`、`attr2`…（原顺序）；分类属性的取值按原标签排序后改为 1、2、…；数值属性（Lazega partners 的 Age、Years）标准化；删去 `field_audit` 字段。
  3. **不匿名的部分**：节点数、边数、全部结构统计量、各取值的人数和混合统计量、term library 及其顺序。这些是 Forge 依据的证据，无法隐藏；一个记住了"205 个节点、203 条边"的模型仍可能认出数据。这是这个实验的局限，论文里须写明。
  4. **等价性**：匿名化网络与原网络是同一张图；`make_anon.R` 逐项核对了 library 里每个 term 的观测统计量与原网络相同（标准化属性上的 4 个 term 在还原标准化后相同），所以两边的模型空间相同。
  5. **评估**：搜索在匿名化网络上进行（搜索种子由网络名派生，与原网络不同；在 CARC 上跑，与原运行同一环境）。报告模型的 term 换回原属性名后，在**原网络**上按 S_eval-L 评估（与其他方法共用同一套种子和缓存），结果写入 `reeval_long_s{1,2}_anon.jsonl`。
  6. **事先定下的比较**（只作描述；5 个网络做不出小于 0.0625 的 p 值）：(a) 与参照模型的机制重合（指标和层面同 `rq4_overlap.py`，以第 1 层为主），匿名化 Forge 对比原 Forge 和五个 baseline，并报告 Stage I 第一个候选；(b) 合格的报告模型个数，以及把匿名化 Forge 与原有六种方法放在一起按 6c 排序的平均名次。
  7. **事先定下的解读**：如果匿名化后 Forge 的机制重合仍明显高于 baseline，说明 RQ4 的结果不能用"认出了数据集或属性名"来解释；如果降到 baseline 的水平，说明 RQ4 的重合依赖名称和描述，而这个实验分不清那是合理使用领域知识还是记住了答案。两种结果都如实报告。
  8. **费用**：提交前余额 106.02 美元；原 25 次运行实际花费 3.14 美元，预计 3–4 美元，上限设 10 美元（只作保险，不允许截断）。
  9. **今天发现、须在论文中披露的一点**：原运行的 prompt 里直接含有数据集名（`Dataset: faux_mesa` 等）；Faux Magnolia 的属性说明里还带有 `field_audit` 字段，写着来源 `ergm::faux.magnolia.high`。这是原始 context 文件的内容，原运行不改。
- 2026-11-15 13:05 PST **匿名化实验（RQ5）：分析脚本在运行前写定，并加一项补充检查。** 这时还没有提交任何匿名化运行（CARC 登录未完成）。
  1. `code/rq5_anon.py`（输出 `analysis/rq5_anonymized.md`）按上一条第 6 点的两项比较写成。写完后只用**原 Forge 运行的拷贝**充当匿名化运行做了一次代码测试（拷贝放在临时目录，已删除，没有写进 `analysis/`）；测试里两列数字相同，符合预期。
  2. **补充检查 (c)，今天在两项比较定下之后、任何匿名化运行之前加入**：统计 LLM 在匿名化网络上的回答里出现的词，分两组——能说明认出了数据集的词（faux、lazega、add health、magnolia、mesa、dixon、desert、statnet 等），和只能说明猜了场景的词（school、student、friend、grade、race、sex、law、firm 等）。词表写在脚本里。这是补充，不属于事先定下的比较；下结论前要读回答原文。
  3. 登录用的脚本 `carc/login.sh` 是今天新加的（只开 SSH 连接，过期后自动重新提示）。
- 2026-11-15 13:22 PST **匿名化实验（RQ5）：试跑通过，全部运行已提交。**
  1. 提交前重读余额：103.95 美元（上午读到 106.02；这之间本实验没有发起任何 LLM 调用，CARC 上也没有作业，差额 2.07 美元不是这个实验的花费，原因未查明）。
  2. 试跑（作业 14268416）：匿名化 Lazega partners 第 1 次重复，12 次拟合全部完成，10 次 LLM 调用，花费 0.114 美元，无 `error.txt`，无内存不足。这次运行就是正式实验的第 1 次重复，保留不重跑。
  3. 核对实际发出的 prompt：10 次调用里，数据集名、描述、属性名、取值都是匿名化后的。唯一命中词表的是 "partner"，出自 Forge 固定措辞里的 "shared-partner"（ERGM 术语）和 LLM 自己写的 "share partners"，不是数据集信息。返回的模型是 `openai/gpt-5.4`。
  4. CARC 上的 `methods.py`、`forge_eval.py`、`run_search.py`、`config.json` 与本地逐字节相同（md5 一致）。
  5. 全部运行（作业 14268566，其余 24 次）于 13:21 提交，费用上限 10 美元。
- 2026-11-15 13:48 PST **匿名化实验（RQ5）：25 次搜索全部完成；长 MCMC 重估已提交。**
  1. 作业 14268566：25 次运行都有 `summary.json`，无 `error.txt`，无内存不足（最大内存 6.7 GB）；LLM 花费合计 3.09 美元（上限 10 美元未触及）。Faux Desert 第 1 次重复只做了 10 次拟合（LLM 的修改提议重复或无效，原运行里也有这种情况），其余都是 12 次。运行拷回 `carc_results/anon`，换回原名的版本在 `carc_results/anonback`，账本在 `carc_results/anon/ledger_anon_forge_2026-11-15.txt`。
  2. 报告模型的 S_eval-L 重估于 13:45 提交（作业 14268758，两组种子），结果写入 `reeval_long_s{1,2}_anon.jsonl`。
  3. **解读时必须说明的一点（今天对照原运行时看到）**：搜索时的随机种子由网络名派生，匿名化网络的名字不同，所以搜索时的种子也和原运行不同。Faux Dixon 上，匿名化运行的第一个候选在 5 次里有 4 次是原 Forge 也提出过的同一个模型，但搜索时 5 次都没有收敛（原运行 5 次里 3 次可用）。因此 b = 7、12 的报告模型之差混有种子的影响，不全是匿名化的影响；只有"Stage I 第一个候选"的比较不受种子影响。这一点运行前的规定第 5 点写了种子不同，但没有预见到它对 Faux Dixon 的影响这么大。
- 2026-11-15 14:20 PST **匿名化实验（RQ5）：结果（`analysis/rq5_anonymized.md`，`code/rq5_anon.py`）。** 只作描述，5 个网络各 5 次重复。
  1. **重估**：作业 14268758 两组种子都正常结束，无内存不足；各 20 个新模型（其余报告模型与已有记录相同，直接沿用）。25 个报告模型在两组种子下都有记录，没有缺失。Faux Magnolia 有 1 个模型在第二组种子下被判密度失控、1 个密度不合格，按规则算不可用。
  2. **(a) 机制重合（第 1 层，5 个网络平均 Jaccard）**：Stage I 第一个候选，原 Forge 0.53，匿名化 0.43（5 个网络上匿名化全部更低）。b = 7：原 0.45，匿名化 0.35，baseline 0.13–0.24；匿名化 Forge 对每个 baseline 都是 4 个网络更高、1 个更低（对 stepwise、hill-climb、random local search、random 更低的是 Faux Dixon，对 TPE 更低的是 Faux Mesa）。b = 12：原 0.46，匿名化 0.35，baseline 0.15–0.27；对 stepwise 和 TPE 5 个网络都更高，对 hill-climb 4 个，对 random local search 和 random 各 3 个。分网络（b = 12，原 → 匿名化，括号内为最好的 baseline）：Lazega partners 0.61 → 0.53（0.43），Faux Mesa 0.33 → 0.33（0.38），Faux Magnolia 0.66 → 0.54（0.36），Faux Dixon 0.33 → 0.09（0.20），Faux Desert 0.36 → 0.28（0.23）。任何方法都没有与参照模型完全一致的报告模型。
  3. **(b) S_eval-L 下的报告模型**：合格个数 b = 7 匿名化 15/25、原 Forge 14/25、baseline 3–9/25；b = 12 匿名化 15/25、原 16/25、baseline 3–12/25。七种方法 35 次运行一起按 6c 排序的平均名次（5 个网络的平均）：b = 7 原 Forge 9.1、匿名化 12.3、baseline 19.8–22.4；b = 12 原 10.1、匿名化 12.5、baseline 18.9–22.4。分网络：Lazega partners 5/5 合格（BIC 中位数 509.9，原 502.0）；Faux Mesa 5/5（1764.7，与原相同）；Faux Desert 5/5（b = 12 BIC 2661.5，原 2634.0）；Faux Magnolia 0/5 合格，但 b = 12 有 3/5 可用（max|z| 7.3），原 Forge 是 0/5 可用；Faux Dixon 0/5 合格，max|z| 105，是七种方法里最差的（原 Forge 9.3）。
  4. **(c) 补充：LLM 回答里的词**：256 条回答里没有任何数据集名称（faux、lazega、add health、magnolia、mesa、dixon、desert、statnet），也没有 school、student、law、firm、grade、race、sex 等场景词。"friend" 出现在 2 条回答里（Faux Dixon 第 5 次重复），原文是 "friend-of-a-friend"，指三角闭合；"partner" 都是 "shared partner"。这些回答我读过原文。
  5. **(d) 事后加的核对（运行后才定，须如此标注）**：同一个模型在两套搜索种子下的结论。Faux Dixon 上有 22 个模型两边都拟合过，两边都可用的只有 2 个，只在原种子下可用 3 个，只在匿名化种子下可用 1 个，都不可用 16 个；匿名化运行的第一个候选在匿名化种子下 0/5 可用，而同样这些模型在原种子下 4/5 可用。Faux Desert 15 个里有 6 个结论不同，Faux Mesa 20 个里 4 个，Faux Magnolia 7 个里 1 个，Lazega partners 16 个全部一致。
  6. **按事先定下的解读（第 7 点）**：匿名化后机制重合平均仍高于各 baseline，所以 RQ4 的结果不能只用"认出了数据集或属性名"来解释；但重合确实下降了（第一个候选 0.53 → 0.43，不受种子影响），说明名称和描述贡献了一部分，这部分分不清是合理使用领域知识还是记忆。**不能写成"匿名化不影响结果"。** Faux Dixon 上匿名化 Forge 的重合（b = 7 为 0.04，b = 12 为 0.09）低于多数 baseline，拟合是七种方法里最差的，按 (d) 这主要来自搜索种子不同而不是匿名化本身，但本实验没有把两者分开。
  7. **费用**：本实验 LLM 花费 3.09 美元（256 次调用；抽查 8 次，记录的费用与 OpenRouter 实际扣费一致）。这把 key 今天的用量正好是 3.09 美元。账户余额 14:16 读到 97.68 美元，比上午少 8.34 美元，其中 5.25 美元不是这把 key 花的（账户下的其他用途）。另外这把 key 自身设有 100 美元的上限，已用 32.51，剩 67.49——以后估算能不能跑完一个批次时，应以这个数和账户余额中较小的为准。
- 2026-11-16 00:01 PST **作者 11 月 15 日晚的四项安排：运行前的规定。** 作者对 RQ5 的结论口径：优势主要不依赖名称，但名称和描述有一部分贡献。以下各点在提交任何运行之前写定；Forge（prompt、模型、流程）不改。
  1. **匿名化重跑，搜索种子用原网络的（RQ5 第二套，两套都保留）。** 输入与第一套完全相同（`data/contexts/anon_*.json`、`data/networks/anon_*.rds`，不重新生成）。种子：`code/run_search_seedalias.py` 调用 `run_search.py`，只在内存里替换两处由网络名派生种子的函数（`forge_eval.seeds`、`run_search.job_seed`），让匿名化网络上的每个模型拿到"原网络 + 同一模型写成原属性名"的种子；`forge_eval.py`、`methods.py`、`run_search.py`、`space.py` 文件本身不改。用单独的缓存（`cache_anonseed`），不复用第一套的结果。运行标记 `anonseed`，换回原名后是 `anonseedback/<网络>/forge3_anonseed`，重估写入 `reeval_long_s{1,2}_anonseed.jsonl`。5 个网络 × 5 次，预算 12，报告 b = 7、12。
     - **运行前的核对（本地，无 LLM）**：同一模型在匿名化网络（原种子）和原网络上各拟合一次。Faux Mesa、Faux Dixon、Faux Desert 上的测试模型，状态、max|z|、BIC、GOF p、收敛指标逐位相同。Lazega partners 上含数值属性项（Age、Years 标准化过）的测试模型，种子相同但数值不逐位相同（max|z| 1.898 对 1.948，BIC 516.18 对 515.88）：标准化改变了估计的数值路径。所以"只差输入"在四个 Faux 网络上严格成立，在 Lazega partners 上对含数值属性项的模型只是近似成立。
     - **比较**：与第一套相同的 (a)(b)(c)(d)；(d) 在这一套里是对种子别名的检验（四个 Faux 网络上，两边都拟合过的模型结论应全部一致）。解读：这一套与原 Forge 之差只来自输入（LLM 的提议不同，以及 LLM 自身的不确定性——同一 prompt 两次调用的回答不保证相同）。第一套与这一套之差来自种子和 LLM 的不确定性。
     - 费用：预计约 3 美元（第一套 3.09），上限 10 美元。
  2. **合成测试集上 baseline 跑到 50 次拟合（只用 CPU）。** 五个 baseline（random、TPE、random local search、hill-climb from null、stepwise），预算 50，网络是 Forge 跑过的 60 个（120 节点、01–06 号、`neu`），运行标记 `syntest50`；运行种子和评估种子与 12 次拟合的运行相同，所以前 12 次拟合是同一批。报告 b = 7、12、25、50 的恢复率（指标同 `recovery.py`：完全恢复、precision、recall），并与 Forge 在 b = 7、12 的结果配对比较。Forge 不加跑。
  3. **stepwise 不限预算（第 5 节方法表里原已写明"另报不限预算所需拟合数"）。** 预算设 1000（合成集的 term 库只有 12–13 项，每步最多 12 次拟合，最多 7 步，所以 1000 不会起作用），按它自己的规则停止，运行标记 `syntest_stepfull`。报告：停止时用了多少次拟合；恢复率随拟合次数的曲线；完全恢复数首次达到 Forge 在 b = 7（40/60）和 b = 12（47/60）的水平各需要多少次拟合，达不到就报告它停止时的水平。
  4. **合成测试集上的 `llm_rand`（LLM 起步 + 随机修改；120 节点，`neu`，60 次）。** 这是 11 月 13 日暂缓的消融臂之一，作者现在决定跑；`rand_llm3` 仍不跑。Stage I 与 `forge3` 是同一个 prompt。比较：`llm_rand`、`forge3`、Forge 的 Stage I 第一个候选、`rand_rand` 在 b = 7、12 的恢复率，配对比较 `forge3` 对 `llm_rand`（Stage III 的贡献）和 `llm_rand` 对 `rand_rand`（Stage I 的贡献）。
     - **费用估计（作者要求先估）**：每次运行只有 1 次 LLM 调用。合成 `neu` 网络上 Forge 的 Stage I 调用实际平均 0.0225 美元、最高 0.0288 美元（60 次合计 1.35 美元）；真实网络上 `llm_rand` 每次平均 0.028 美元。估计 60 次合计约 1.4–1.8 美元，上限设 5 美元。
  5. **nodefactor 主效应的统计**（只用已有记录，写入 `analysis/nodefactor_diagnosis.md`）：合成集和真实网络上，Forge 提出（Stage I）、拟合过、最终报告 nodefactor / nodeifactor / nodeofactor / nodecov 的次数，与参照模型或生成模型里有没有这些项对照，并与 baseline 对比。
  6. **余额**：23:59 读到账户余额 91.94 美元（这把 key 自 14:16 以来没有新用量，账户下其他用途又用了约 5.7 美元）；这把 key 的上限还剩 67.49 美元。两项 LLM 运行合计预计约 5 美元，远低于两者。
- 2026-11-16 00:20 PST **nodefactor 主效应的统计（事后，只用已有记录）：`analysis/nodefactor_diagnosis.md`，`code/nodefactor_report.py`。** 另：`code/recovery_budget.py`（合成集按拟合次数的恢复率、stepwise 不限预算、`llm_rand`）在运行前写好，只用已有 12 次拟合运行的拷贝做过代码测试（临时目录，已删除，没有写结果文件）。
  1. 真实网络（term 库里有主效应项的 15 个网络，Forge 69 次运行）：Stage I 第一个候选含主效应的 6/69（只在 CollegeMsg 和 Twitch），三个候选里任一含主效应的 14/69，运行中至少拟合过一次的 31/69；Forge 的全部拟合里含主效应的占 17%（136/804），baseline 是 39%（1446/3726）；最终报告含主效应的 Forge 11/69，baseline 128/318，"LLM 起步 + 随机修改" 12/55。
  2. 参照模型含 nodefactor 的三个网络（Faux Mesa、Faux Dixon、Faux Desert）：Forge 15 次运行的报告模型里一次都没有主效应；Stage I 从不提出；Faux Dixon 上整个运行里一次都没拟合过。baseline 分别有 9/25、7/25、11/25 次报告了主效应。
  3. 合成测试集：生成模型里没有任何主效应，库里只有两个 `nodecov` 项，所以合成集检验不了 Forge 能否恢复主效应，报告出来的主效应都是误报。Forge 的 Stage I 0/180 提出；Stage III 在 56–58/60 次运行里试过；最终报告 b = 12 为 con 0/60、neu 0/60、mis 1/60。baseline（neu，b = 12）：stepwise 0/60，hill-climb 4/60，TPE 12/60，random local search 18/60，random 21/60。
  4. **可能的原因（读输入得出，不是检验）**：给 Stage I 的属性证据只有各取值的节点数和同质性统计量（组内边占比、随机期望、两者之比），数值属性只有均值等摘要；没有任何统计量说明某个取值的节点边多还是边少。同质性有统计量指向它，主效应没有。Forge 已冻结，这一点记为局限，不改。
- 2026-11-16 10:49 PST **三项运行已提交（按 00:01 的规定，设置没有变）。** CARC 的连接过夜断开，10:48 重新登录。提交前核对：CARC 上 `methods.py`、`forge_eval.py`、`run_search.py`、`space.py`、`config.json` 的 md5 与本地一致；账户余额 91.64 美元，这把 key 的上限还剩 67.49 美元（key 自 11-15 14:16 以来没有新用量）。作业：14294910 匿名化重跑（原网络种子，上限 10 美元），14294911 合成集 baseline 50 次拟合 + stepwise 不限预算（只用 CPU），14294912 `llm_rand`（上限 5 美元）。
  - `code/rq5_anon.py` 在结果出来之前加了 `--variant anonseed`：第二套结果写到 `analysis/rq5_anonymized_origseeds.md`，(a)(b)(c) 的算法与第一套相同（与六个原方法一起排名），(d) 改为核对"同一模型、同一种子，两边结果是否相同"，新增 (e) 两套匿名化结果并排。不带参数运行时，第一套的输出文件与改动前逐字相同（已 diff）。新增部分只在第一套结果的拷贝上做过代码测试（临时目录，已删除）。
- 2026-11-16 17:50 PST **三项运行的结果（设置按 00:01 的规定，没有改动）。** 三个作业都正常结束，没有 OOM，没有 `error.txt`。LLM 花费：`llm_rand` 1.37 美元（估计 1.4–1.8），匿名化重跑 3.22 美元（估计约 3）；这把 key 的用量从 32.51 变为 37.10 美元，与记录的 4.59 美元一致，上限还剩 62.90 美元。账户余额 17:40 为 75.33 美元（自上午以来账户下其他用途约用了 11.7 美元，不是这把 key）。
  1. **`llm_rand`（作业 14294912，60 次运行，`analysis/recovery_syntest_budget.md` 第 3 节）。** 精确恢复：Forge 7 次拟合 40/60、12 次 47/60；`llm_rand` 6/60、16/60；`rand_rand` 5/60、9/60。Forge 对 `llm_rand`（12 次拟合，同一批网络）：只有 Forge 恢复 33，只有 `llm_rand` 恢复 2，McNemar p < 0.0001；`llm_rand` 对 `rand_rand`：12 对 5，p = 0.14。12 次拟合时含无关属性：Forge 4/60，`llm_rand` 23/60，`rand_rand` 38/60。Stage I 第一个候选：精确 4/60，精确率 0.61，召回率 0.86。结论：合成集上的提升主要来自 Stage III；Stage I 给出的起点召回率高但带多余的项，单独不足以恢复。这些配对检验不是预先规定的。
  2. **baseline 50 次拟合与 stepwise 不限预算（作业 14294911，360 次运行，同一文件第 1、2 节）。** 300 次运行的前 12 次拟合与原 12 次拟合运行的模型完全相同。精确恢复（7 / 12 / 25 / 50 次）：stepwise 26 / 33 / 40 / 49，hill-climb 23 / 31 / 40 / 48，random local search 5 / 9 / 20 / 37，TPE 9 / 18 / 26 / 37，random 8 / 9 / 11 / 22；Forge 40（7 次）、47（12 次），没有跑更多。stepwise 不限预算时 60 次运行都因没有任何添加能改进而停下，用 12–51 次拟合（中位数 23），停下时 49/60。stepwise 达到 Forge 7 次的 40/60 要 20 次拟合，达到 Forge 12 次的 47/60 要 31 次。**对 Forge 不利的部分照实记录：给够预算后 stepwise（49/60）和 hill-climb（48/60）与 Forge 12 次的 47/60 没有差别（对 stepwise：只有 Forge 1，只有 stepwise 3，p = 0.63）；Forge 的优势是用的拟合少（约 1/2.6），不是最终恢复率高。** 6 项的有向生成模型两者都是 0/6。配对检验不是预先规定的。
  3. **匿名化重跑，原网络种子（作业 14294910，25 次运行，267 次 LLM 调用；`analysis/rq5_anonymized_origseeds.md`；第一套 `analysis/rq5_anonymized.md` 不变）。** 267 次调用的完整记录（提示和回答）里没有原数据集名或场景词。种子核对（(d)）：四个 Faux 网络上两边都拟合过的 62 个模型结果逐位相同；Lazega partners 17 个里 14 个相同，3 个数值略有差别（q 最多差 0.076），判定相同。S_eval-L（作业 14295605）：两套匿名化结果在 7、12 次拟合时的报告模型都已在两个种子块下评估完；还剩 Faux Magnolia 上一个"搜索时 q 最小"的模型（不是报告模型，RQ5 的分析不用它）在第二个种子块下仍在运行（第一个种子块下已是 DENSITY_RUNAWAY），结束后补一行。
     - (a) 机制重合，level 1 平均 Jaccard（原始 Forge → 这一套；第一套）：第一个候选 0.53 → 0.44（0.43），五个网络都下降；7 次拟合 0.45 → 0.44（0.35）；12 次拟合 0.46 → 0.40（0.35），4 个网络下降、1 个相同。baseline 0.13–0.27；这一套在 7 次拟合时高于每个 baseline 的网络数是 4–5 个，12 次拟合时 4–5 个。Faux Dixon 12 次拟合：原始 0.33，第一套 0.09，这一套 0.31——第一套里 Dixon 的机制重合下降主要来自种子。
     - (b) S_eval-L 下充分的报告模型：7 次拟合 15/25（原始 14/25，baseline 3–9/25），12 次拟合 15/25（原始 16/25，baseline 3–12/25）；七个方法一起排名的平均名次：7 次 12.8（原始 9.1，baseline 19.8–22.0），12 次 10.1（原始 11.0，baseline 19.2–22.8）。Faux Dixon 仍是例外：这一套报告的模型机制上接近原始 Forge，但 5 个里有 4 个在 S_eval-L 的两个种子块之一下密度失控，只有 1 个可用（原始 5/5 可用、1/5 充分），名次在七个方法里最差。Faux Magnolia 12 次拟合 4/5 可用（原始 0/5），都不充分。
     - 解读（描述性，5 个网络）：只差输入时，匿名化使 Stage I 第一个候选的机制重合下降（两套一致，0.53 → 0.43/0.44），搜索后差距缩小（12 次拟合 0.46 → 0.40），拟合指标与原始 Forge 基本相同，都明显高于 baseline。原结论（优势主要不依赖名称，但名称和描述有一部分贡献）不变；Faux Dixon 上匿名化后报告模型更不稳定，这一点在两套里都出现，原因不同，样本只有 5 次运行，不能归因。
  4. `code/recovery_budget.py` 在结果出来后只改了显示：p < 0.0001 不再显示为 0.0000；召回率的比较句用三位小数（Forge 7 次的召回率 0.931 略高于 stepwise 停下时的 0.925，两位小数下看不出）；全部运行都按规则停下时不再输出"其余达到规模上限"。
- 2026-11-16 18:25 PST **运行前规定：预算对比的三项证据（作者要求；事后分析，只用 CPU，没有 LLM 调用）。**
  1. **S_eval-L 的补充评估。** 对象：14 个小型真实网络（4 个开发、10 个测试）上 Forge 和五个 baseline 的每次运行，在每个拟合次数 b 的报告模型（6c 顺序；Forge 取 b = 1–12，baseline 取 b = 1–50，运行在 b 之前已经停下的取停下时的模型）。评估设置、种子、缓存与其他 S_eval-L 行完全相同。已评估过的不重算；还需评估 971 个模型（其中 b = 25、50 的 308 个），两个种子块各一遍。作业分两个同时提交：`b2550`（先出 25、50 的表）和 `ball`（全部 b，用于曲线），重合的模型由缓存的锁保证只算一次。五个大型网络不在内：那里 baseline 只有 random 和 TPE、各 7 次拟合，没有更长的运行。
     - `code/reeval_long.py` 增加四个选项：`--budgets`、`--kinds`、`--methods`、`--dry-run`；不带这些选项时行为与之前相同（在 CARC 上用 `--dry-run` 核对：按原参数运行时 s1 待评估 0 个）。作业脚本 `carc/reeval_long_budget.sbatch`。
  2. **表（Forge 12 次 对 baseline 12 / 25 / 50 次）。** 测试网络 10 个为主，开发网络 4 个单列（开发网络参与过调试）。两个指标，与主报告相同：(i) S_eval-L 下充分的报告模型数；(ii) 6c 顺序下的平均名次，Forge 取 b = 12，五个 baseline 同取 b'，6 个方法的运行一起排名，再对网络取平均。另报告：每个 baseline 的充分模型数首次达到 Forge 12 次水平所需的拟合次数（达不到则写明）。只做描述，不做新的显著性检验。stepwise 等提前停下的运行，b' 大于其拟合次数时用停下时的模型。
  3. **anytime 曲线。** 合成测试集（120 节点，neu，60 个网络）：横轴拟合次数，纵轴精确恢复的网络数，Forge 画到 12，baseline 画到 50（`syntest50`）。真实网络：横轴拟合次数，纵轴 S_eval-L 下报告模型充分的运行占比，测试网络 10 个合并（每个方法 50 次运行），开发网络另画一幅；Forge 画到 12，baseline 画到 50。图中若画 Forge 12 次的水平参考线，标明是参考线不是数据。
  4. **运行时间和费用表。** 只用已有记录：各方法每次拟合的平均耗时（分网络，取搜索时每个模型的估计耗时，缓存命中的也按该模型原来的估计耗时计），Forge 每次运行的 LLM 调用次数、LLM 等待时间和费用；并给出每次运行的总耗时（拟合 + LLM 等待）。开发网络的搜索是在笔记本上跑的，测试和大型网络在 CARC 上，表中注明，两者的耗时不能直接比。
- 2026-11-16 18:55 PST **更正和中间结果（预算对比）。**
  1. **作业更正。** 18:35 提交的 `b2550` 作业（14307620）在 `--export` 里用了 `BUDGETS=25,50`，sbatch 会按逗号拆开，只会评估 b = 25；该作业还在排队、没有开始，已撤销。`carc/reeval_long_budget.sbatch` 改为用 `+` 代替逗号，重新提交为 14307626（`BUDGETS=25+50`）。`ball` 作业 14307621（`BUDGETS=1-50`）不受影响。没有任何评估因此算错或重算。
  2. **汇总脚本** `code/budget_evidence.py` → `analysis/budget_evidence.md` 和 `analysis/figures/anytime_{synthetic,real,real_dev}.{pdf,png}`。真实网络的表和曲线要等 S_eval-L 作业结束；在那之前文件里有"未评估"的警告，那两部分的数字不能用。
  3. **时间和费用（只用已有记录，已是最终数）。** Forge 在 85 次真实网络运行上的 LLM 费用共 11.10 美元，每次运行中位数 0.124、最大 0.201 美元，平均 9.9 次 LLM 调用。10 个测试网络上每次运行平均 132 秒等 LLM、528 秒拟合，LLM 占 20%；按网络从 4%（Faux Magnolia）到 57%（Lazega）；5 个大型网络上 LLM 占不到 1%。各方法每次拟合的耗时在同一网络上相近，Forge 偏低（random 和 TPE 更常提出估计慢的模型）。
  4. **对效率论点不利、需要照实写的一点：按墙上时间算，小网络上 Forge 并不省时间。** 合成测试集上 Forge 每次运行 265 秒，其中 205 秒（77%）在等 LLM；stepwise 用 31 次拟合达到 Forge 12 次的精确恢复数只需 112 秒（Forge 的 0.42 倍），hill-climb 42 次拟合 153 秒（0.57 倍）。14 个小型真实网络上，stepwise 跑 25 次拟合的时间中位数是 Forge 一次运行的 0.6 倍，50 次是 1.9 倍。所以"效率"应表述为拟合次数上的效率；它换算成时间上的节省只在单次拟合贵的网络上成立（大型网络上 LLM 等待不到 1%，一次拟合 20–100 分钟）。
  5. 合成集曲线（搜索时的报告模型，已是最终数）：达到 Forge 7 次 / 12 次的精确恢复数，stepwise 要 20 / 31 次拟合，hill-climb 要 22 / 42 次；random local search、random、TPE 在 50 次内达不到。
- 2026-11-16 21:30 PST **预算对比：真实网络的中间结果（事后分析；还差 4 个 baseline 模型）。**
  1. **评估进度。** `ball` 作业（14307621）每个种子块 971 个模型里已完成 968 / 967 个，`b2550` 作业（14307626）20:55 / 21:10 开始、在算同样的模型。还没评估完的 4 个报告模型都是 baseline 在 b = 50 附近的：Manufacturing 的 TPE、Faux Magnolia 的 TPE、Faux Dixon 的 random、UK faculty 的 random 各 1 个（曲线上共 54 个"运行 × b"格）。`analysis/budget_evidence.md` 里它们按"不合格"计并带警告；下面的数字在这 4 个模型上可能各多 1。Forge 的数字和 b ≤ 25 的数字已是最终数。
  2. **10 个测试网络，报告模型在 S_eval-L 下合格的运行数（每方法 50 次运行）。** Forge 12 次拟合 21/50。baseline 12 次：stepwise 8、hill-climb 3、random local search 13、random 11、TPE 15；25 次：10、12、15、16、17；50 次：10、17、21、18、21。即 50 次拟合时 random local search 和 TPE 追平 Forge 12 次，其余仍低。baseline 达到 Forge 12 次的合格数所需的拟合次数：TPE 29 次（2.4 倍），random local search 50 次（4.2 倍），stepwise、hill-climb、random 在 50 次内达不到。
  3. **6c 平均名次（Forge 12 次和五个 baseline 的 b' 次一起排，10 个网络的平均）。** b' = 12：Forge 8.2，baseline 14.9–19.2；b' = 25：Forge 9.4，baseline 14.0–21.5；b' = 50：Forge 11.5，baseline 13.7–19.7。Forge 名次更好的网络数，对各 baseline：b' = 12 时 8–9 个，b' = 25 时 8 个，b' = 50 时 6–8 个。
  4. **不利的部分，照实记录。** (a) 4 个开发网络上 Forge 没有优势：Forge 12 次 14/20，baseline 12 次 10–17，50 次 14–20；b' = 50 时 Forge 的平均名次 20.2，五个 baseline 11.9–18.4。(b) 测试网络里 Faux Magnolia 上 Forge 名次靠后（21.5–24.5，共 30 个），Lazega 和 UK faculty 上 baseline 到 50 次后超过 Forge（Forge 名次 22.4 和 19.0）。(c) Manufacturing、Enron、UK faculty 上所有方法在任何预算下都没有合格模型，Lazega 和 Magnolia 上最多 1/5。
  5. **看过曲线后加的一项（不在 18:25 的事前说明里）：Forge 第 2–12 次拟合带来了什么**（`budget_evidence.md` 第 2 节末）。测试网络 50 次运行里，第 1 次拟合（Stage I 第一个候选）后就合格的有 19 次，12 次后 21 次：只有 2 次是后来才变合格的，没有由合格变不合格的。后面的拟合的作用是：(i) 第 1 次拟合没有可用模型的 17 次运行，12 次后有了可用但不合格的模型；(ii) 两头都合格且模型换了的 18 次运行，搜索时的 BIC 全部下降，中位数 −17.6。开发网络：10 → 14，BIC 下降的 10/10，中位数 −10.8。也就是说在真实网络上，"是否合格"主要由 Stage I 的第一个候选决定，Stage III 主要是在合格的模型里降 BIC；这与合成集上"精确恢复主要来自 Stage III"并不矛盾（两处量的东西不同），但写论文时两句话要分开说。
- 2026-11-17 08:45 PST **预算对比：终稿确认。** 两个 S_eval-L 作业都正常结束（14307621：3 小时 33 分 / 13 小时 32 分；14307626：1 小时 28 分 / 11 小时 24 分；无超时、无内存不足，日志无报错），`analysis/reeval_long_s{1,2}_ball.jsonl` 各 971 行，全部报告模型都已评估，`analysis/budget_evidence.md` 重新生成后不再有"未评估"的警告。21:30 那条里差的 4 个模型都不合格，所以合格数一个都没变（测试网络 50 次拟合：stepwise 10、hill-climb 17、random local search 21、random 18、TPE 21；Forge 12 次 21）。变的只有名次和一个可用数：b' = 50 时 baseline 的平均名次范围由 13.7–19.7 改为 13.8–19.8（Forge 仍是 11.5，胜 / 平 / 负的网络数不变），random 在 50 次时可用的运行数由 40/50 改为 41/50。21:30 那条的其余数字和结论不变。
- 2026-11-17 09:15 PST **事后诊断补充：Forge 为什么不试属性主效应（只读已有记录和提示词，没有新的运行）。** `code/nodefactor_report.py` 加了一张表（`analysis/nodefactor_diagnosis.md`）：Forge 在 19 个真实网络上的 Stage III 拟合，按"提出修改时该次运行是否已有合格模型"分开，含主效应的拟合数是 114/364（已有合格模型）对 0/332（还没有）。原因在提示词的两处（Forge 已冻结，不改，记为局限）：(1) Stage I 给每个属性的证据只有同质性统计（同组边的占比、与随机期望的比值、assortativity），没有"某个取值的节点边多还是少"的统计，而规则要求每个机制引用观察到的证据，所以分类属性的主效应几乎从不被提出；提出过的主效应几乎都是数值属性的 `nodecov`（Florentine 的 wealth、College 的 days_active、Twitch 的 views / days），是从描述推出来的。(2) Stage III 在当前模型不合格时要求针对残差最大的统计量族加结构项，并写明"attribute and covariate terms rarely repair a structural misfit on their own"；只有模型合格后才让它考虑属性机制。GOF 的统计量又只有度、共享伙伴、测地距离。Caltech 三次运行里 LLM 的诊断原样复述了这句话（"Structural terms, not attributes alone, are needed first"）。而在 Caltech 上，TPE 的 `nodefactor("year")` 把 q 从只含 edges 的 21,354 降到约 1,000，说明这句话在大网络上并不成立。
- 2026-11-17 10:57 PST **事后诊断（跑之前写的规则和解读）：大网络上 Forge 的失败是机制选错，还是模型估不出来？** 作者要求；只用 CPU，不调用 LLM，Forge 不改，评估设置不改。脚本 `code/large_reduction.py`，作业 `carc/large_reduction.sbatch`，结果写到 `analysis/reeval_long_refs_s{1,2}_largered.jsonl`、`…_largestage1.jsonl` 和 `analysis/large_reduction.md`。`code/reeval_long.py` 只加了一处：`--refs` 的输出文件名可以带 `--suffix`（不带时与原来完全相同，已用 dry run 核对原有三种调用都是 0 个待评估模型）。
  1. **网络。** 5 个大型网络（Caltech、Email-Eu、College、Bitcoin、Twitch），加上 Manufacturing 和 Enron。
  2. **"Forge 提出过的全部模型"。** 每次 Forge 运行取三类，拟合过与否都算：(a) Stage I 回答里的每个模型（按流程使用的 rank 顺序取前 3 个，包括流程因含库外项而丢弃的）；(b) 运行轨迹里的每个模型（Stage I 候选、只含 edges 的回退、拟合过的 Stage III 修改）；(c) 每次 Stage III 回答里的每条修改，作用在该次调用所显示的当前模型上。共 711 条提议（大网络每个 57–72 条，Manufacturing 195，Enron 198）。
  3. **简化规则（按项的族删除，不管该项在不在库里）。** **R1（主）**：只保留 `edges` 和属性、协变量项（nodematch、nodefactor、nodeifactor、nodeofactor、nodemix、nodecov、nodeicov、nodeocov、absdiff），即二元独立模型；删掉 gwesp、gwdsp、dgwesp、gwdegree、gwidegree、gwodegree、twopath、ttriple、ctriple、mutual、isolates、degree、idegree、odegree。**R2（次）**：只删几何加权项和路径、三元组项（gwesp、gwdsp、dgwesp、gwdegree、gwidegree、gwodegree、twopath、ttriple、ctriple），保留 `mutual` 和单个度数计数（isolates、degree(k)、idegree(k)、odegree(k)）。加 R2 的原因在跑之前就知道：Bitcoin 和 Manufacturing 的项库里没有任何属性项，Email-Eu 只有一个（`nodematch("department")`），R1 在这些网络上几乎只剩 edges。简化后去重：共 45 个模型（Caltech 5、Email-Eu 7、College 10、Bitcoin 2、Twitch 8、Manufacturing 5、Enron 8），其中只含 edges 的 7 个和另外几个已有 S_eval-L 记录，直接沿用缓存。
  4. **评估。** S_eval-L，两组种子，设置、种子、缓存与其他 S_eval-L 记录完全相同；两组种子下都可用才算可用。
  5. **主要比较（R1）。** 每个网络上，把每次 Forge 运行的**第一个 Stage I 模型的简化版**（Forge 排在第一位的提议；不按评估结果挑选）和 random、TPE 在 b = 7 的报告模型（各 3 个）放在一起，按 6c 顺序排名，另列只含 edges 的模型。Manufacturing 和 Enron 上比较对象是五个 baseline 和 Forge 自己在 b = 12 的报告模型（各 5 个）。报告：可用数、合格数、max|z|、各组平均名次。**跑之前已经知道**：第一个模型的 R1 简化版在 Bitcoin、Manufacturing、Enron 上就是只含 edges 的模型（Forge 的第一个提议里没有属性项），这三个网络在 R1 下**无法检验**，只看 R2；R1 下可检验的是 Caltech、Email-Eu、College、Twitch 四个。
  6. **每个网络的判定（事先定好）。** "支持"：简化版在多数运行里可用，且平均名次好于 random 和 TPE 两者。"不支持"：多数运行里不可用，或平均名次比两者都差。其余记"不明确"。总的解读：四个可检验的大网络里至少三个"支持"，才说"Forge 在大网络上失败主要是可估计性问题，而不是机制选错"得到支持；否则这个诊断不成立，照实报告。R2 的同一比较、全部简化模型的逐个结果、每个网络上最好的简化模型（这是按评估结果事后挑的，单独标注）作为补充，不参与判定。
  7. **事先写明的限制。** (i) 即使"支持"，也只是在都不合格的模型之间比 max|z|，不能说 Forge 找到了合格模型，也不能把简化模型当作 Forge 的结果报告（它不是任何一次运行的产物）。(ii) random 和 TPE 的报告模型是用 7 次拟合选出来的，简化版没有用任何拟合来选，这一点对简化版不利。(iii) 原模型（未简化）搜索时没收敛，它们的 q 是在没收敛的估计下算的，不作为结果。
  8. **可选项：Stage I 候选原样再估一次。** 5 个大网络上 Forge 实际拟合过的 Stage I 候选共 27 个不同模型（搜索时 0 个可用：未收敛、超时或密度不合格），原样按 S_eval-L 评估。这里不另设新的 MCMC 长度：大型网络搜索时的链长本来就和 S_eval-L 相同，S_eval-L 比搜索多的是重启次数（8 次对 2 次）、phase 3 样本数（4000 对 1000）和时限（每个模型 12 小时对 3 小时）。所以这一项回答的是"多给重启和时间能不能收敛"，不是"更长的链能不能收敛"；后者需要一套新的评估设置，这次不做。解读：多数候选变为可用，说明失败有一部分来自搜索时的重启次数和时限；多数仍不可用，说明这些模型在这个估计器下给更多重启和时间也估不出来。
  9. **顺带核对的一处事实。** Forge 并非从未提过 `odegree(0)`：Email-Eu 的一次 Stage III 回答里提过"edges + odegree(0)"但没轮到拟合，College 上提过并拟合过一次。"它从来没试过 odegree(0)"应改为"在 Email-Eu 上没有拟合过"。
- 2026-11-17 11:02 PST **大网络诊断：已提交。** 作业 14316263（两组种子各一个任务，40 核、180 GB、40 小时上限），10:58 提交，上一条（10:57）写在提交之前。提交前核对：冻结文件（`methods.py`、`forge_eval.py`、`run_search.py`、`space.py`、`config.json`）本地与 CARC 的 md5 一致；CARC 上 dry run 的待评估数为 45（简化模型）和 27（Stage I 候选）。汇总脚本 `python3 code/large_reduction.py report` 在结果出来之前写好，判定规则写在脚本里，与 10:57 那条一致。
- 2026-11-17 11:05 PST **第二批测试网络：入选规则（写在检索之前；规则是提议，待作者确认；此时没有检索、没有下载、没有运行任何东西）。** 作者要求：再加一批真实测试网络（6–8 个左右）以增加真实网络部分的统计力度；先定规则再找网络，符合条件的全部纳入，不挑。
  0. **必须披露的两点。** (i) 加网络这个决定是在看到第一批 10 个测试网络的结果之后做的，属于事后决定；论文里第一批的结果原样保留，第二批单独报告，再报告两批合并的结果。(ii) 写这条规则时，我凭记忆知道下面这些包里一部分数据集的名字和大致规模（Zachary 空手道俱乐部、Sampson 修道院、Coleman 高中、Drabek 的 EMON、`amen` 里的 Add Health 社区和 van de Bunt 的大学新生、`btergm` 里的 chemnet 和瑞士政治学合作网络），没有打开过其中任何数据，也不知道任何方法在它们上面的表现。Forge 已冻结（7c），没有在这些网络上运行过，所以入选不可能依据 Forge 的结果。
  1. **来源（封闭清单，此后不增减）。** "公开、常用"按"作为示例数据随 R 的网络分析包发布"来操作：任何人装包即可得到，版本固定。包分四组：(A) 第一批和开发网络已经用作来源的包：`ergm`、`ergm.multi`、`networkDynamicData`、`igraphdata`、`Bergm`、`RSiena`、`concorR`；(B) statnet 系列其余的包：`network`、`sna`、`ergm.count`、`ergm.ego`、`ergm.rank`、`tergm`、`latentnet`；(C) CRAN 上实现 ERGM 或同类单网络统计模型的其他包：`btergm`、`xergm.common`、`hergm`、`mlergm`、`lolog`、`amen`、`ergmito`、`GERGM`；(D) 网络分析教材和课程的数据包：`sand`、`NetData`。用 CRAN 当前版本；已从 CRAN 归档的包用最后一个归档版本。选这个来源的原因：第一批 10 个网络里有 9 个来自这类包（Noordin Top 除外），第二批与第一批同一类来源，合并才说得通。
  2. **逐个判定。** 对清单中每个包的每个数据对象，按下面 C1–C6 的顺序判定，记下第一条不满足的条件；判定表整张保存（包括被排除的），不只保存入选的。
     - **C1 对象。** 节点是真实的个人或由人组成的组织（家族、公司、机构），边是在他们之间观察到的一种正向社会关系或通讯（友谊、建议、合作、通信、接触等）。排除：模型模拟出来的网络、虚构人物、动物、国家之间的关系、二部（人–事件）网络、自我中心网络样本、生物或技术网络、只有负向关系或只有排序数据的网络。排除国家是一个判断：第一批和开发网络里没有国家间网络。
     - **C2 规模。** 发布对象的节点数（含孤立点）满足 30 ≤ n ≤ 2,000。
     - **C3 属性。** 至少有一个随数据一起发布的节点属性，按现有 `classify_attribute` 判为分类属性、至少 2 个水平，并通过现有的 `guardrail_ok_for_categorical`（即在现有 library 规则下能生成至少一个属性项）。不从外部来源另行匹配属性。
     - **C4 没用过。** 没有在本项目任何阶段出现过。已用过的：Kapferer、Florentine、Krackhardt、Glasgow s50、Lazega（advice、partners，以及作协变量的 co-work、friendship）、Noordin Top、Manufacturing、Enron、四个 Faux、UK faculty、Caltech36、Email-Eu-core、CollegeMsg、Bitcoin-Alpha、Twitch-RU、Wiki-Vote、SocioPatterns 医院接触网络。同一批行动者上的其他关系、其他时点、其他包里的同一数据也算用过。另外排除 `analysis/dense_diagnosis/candidate_dense_networks_2026-11-12.md` 里为第二轮（V2）保留的候选（Cross–Parker、Freeman EIES、金属贸易、西班牙中学），原因：它们在冻结版上跑过之后就不能再充当 V2 的新数据。
     - **C5 一项原始研究只取一个网络。** 多个群体（班级、社区、学校）：取节点数在 C2 范围内最大的那个。多个时点：取第一个时点（与 Glasgow 相同）。多种关系：取包文档里第一个列出的正向关系作为被分析的关系，同一批行动者上其余的二值关系按 4a 的 R4 作 `edgecov`。同一数据出现在多个包里：只算一次，取上面清单中靠前的包里的版本。
     - **C6 可以按固定规则变成一个二值网络。** 有向的保持有向；加权的以权重 > 0 为边（与 UK faculty 相同）；带时间戳的把整个观察期内出现过的边合并（与 Enron、Manufacturing 相同）；删自环。分类属性的缺失值记为单独一个水平 `Missing`（与 Enron 相同）。按这些规则得不到一个二值网络的排除。
  3. **不作为条件的东西。** 密度、互惠、聚类、是否容易收敛、文献里有没有现成的 ERGM，都不作为入选或排除的条件。入选之后即使所有方法都估不出来，也照实报告。
  4. **数量。** 全部通过 C1–C6 的全部纳入，不设上限和下限。数量落在 6–8 之外也不为了凑数改规则；如果作者看过清单后决定改来源或条件，另写一条变更记录，并写明是在看到数量和清单之后改的。
  5. **给作者看清单之前不做的事。** 不下载数据；本机没装的包只读其文档；不构建网络对象，不生成 library，不运行任何方法。所以清单里来自文档的数字（节点数、属性）在构建时要对着数据再核对一次，核对后不满足 C2 或 C3 的按规则剔除并记录。
  6. **运行前还要由作者定的（这一条里不定）。** protocol id 是否改；第二批的描述文本（按 `add_networks_p5.R` 的写法，只写节点、边、属性的含义，运行前写好）；有序属性的声明（4a 的 R3）；第二批单独的检验和两批合并的检验各用什么统计量。冻结的 Forge、评估设置（S_eval-L 为主）、预算和 baseline 都与第一批相同，不改。
- 2026-11-17 11:10 PST **第二批测试网络：按 11:05 的规则检索的结果（清单待作者看；仍然没有下载数据、没有构建网络、没有运行任何东西）。** 整张判定表在 `analysis/batch2_candidates_2026-11-17.md`。本机已装的包直接读了对象的节点数和属性；没装的包只读了文档；`hergm`、`GERGM`、`NetData` 已从 CRAN 归档，读的是最后一个版本的文档。
  1. **确定通过 C1–C6 的 5 个**：Zachary 空手道俱乐部（`igraphdata::karate`，34）、van de Bunt 大学新生（`networkDynamicData::vanDeBunt_students`，32）、德国有毒化学品政策网络 chemnet（`btergm`，30 个组织）、瑞士政治学合作网络（`btergm::ch_coaut`，156）、Add Health 社区 9（`amen::addhealthc9`，文档没写节点数）。
  2. **文档里没有节点数、要打开数据才能判定的 2 项**：`mlergm::classes`（9 个波兰小学班级，按 C5 取范围内最大的一个班）、`NetData` 里的 McFarland 课堂。各最多再加 1 个。
  3. **边界情况 1 个**：`sand::fblog`（192 个法国政治博客）。节点是博客不是人或组织，按 C1 的字面我判为排除，留给作者定。
  4. **规则本身的两处缺口（检索时发现，尚未修改规则）**：C6 没有覆盖分级编码的关系（van de Bunt 的 1–5 级里含"中性"和"关系不好"，"权重 > 0"会把它们算成边）；C5 的"取第一个时点"在 van de Bunt 上取到的是新生互不认识的基线。两处都没有按任何一种做法数过边。作者定了之后另写一条。
  5. 数量是 5–7 个（算上法国博客 6–8 个），没有为了凑数改规则。
- 2026-11-17 11:14 PST **第二批测试网络：作者看过清单后的决定和规则修改（写在任何数据下载、任何网络构建、任何运行之前；作者此时看到的只有 11:10 那条的清单，没有任何方法在这些网络上的结果）。** 下面每一处修改都是在看到候选清单和数量之后做的，按 11:05 那条第 4 点的要求写明。
  1. **分级编码的关系（补 C6）。** 关系的编码表里含中性或负向级别的，只把明确写为"朋友"及以上的级别算作边。van de Bunt：1（最好的朋友）和 2（朋友）为边，3（友好）、4（中性）、5（关系不好）和缺失不算。只有正向强度、没有中性或负向级别的（合著篇数、提名强度、共同场合数），仍按"权重 > 0 为边"。
  2. **多个时点（改 C5）。** 取最后一个时点，对第二批里所有多时点数据一律适用。原因：van de Bunt 的包文档写明第一次测量时新生互不认识。第一批的 Glasgow 取的是第一个时点，已经跑完，不改。
  3. **C1 改写。** 节点是真实的个人、由人组成的组织，或由真实个人或组织运营的博客、账号或页面；边是他们之间观察到的一种正向关系：友谊、建议、合作、通信、接触，以及超链接、引用、关注。其余排除项不变（模拟、虚构、动物、国家之间、二部、自我中心样本、生物或技术网络、只有负向或只有排序数据）。作者的决定：法国政治博客通过改规则纳入，而不是作为例外；改完后把 24 个包按新的 C1 全部重新判定，之前因为"节点不是人或组织"被排除、现在合格的一并纳入。
  4. **C4 补充。** 与已用网络来自同一所学校、同一个群体或同一份数据的排除，即使发布形式不同（真实数据与据其模拟的数据算同一所学校）。Add Health 社区 9 的核对办法（核对之前写下）：把 `amen::addhealthc9` 与四个 Faux（Mesa、Dixon、Magnolia、Desert）逐个比较节点数和 sex、race、grade 各水平的人数。**判为同一所学校**：节点数相同，并且三个属性里至少两个的各水平人数完全相同（编码标签不同不算差别）。判为同一所学校就排除，否则保留。社区 9 被排除时，同一项研究的社区 3 按 C1–C6 照常判定（先同样与四个 Faux 比较）。
  5. **`mlergm::classes` 和 McFarland 课堂。** 打开数据核对人数，按 C2、C3、C5 判定。为此要下载这几个包的源码包（`amen`、`mlergm`、`NetData`、`btergm`、`sand`），只读其中的数据文件。
  6. **protocol id 不改**，仍是 `ans-p5`，这些网络标为"第二批"。冻结的 Forge（7c）、评估设置、预算、baseline、种子规则都与第一批相同。
  7. **统计量与第一批完全相同**：8a 的主表（S_eval-L 下先合格再比 BIC 的平均名次；测试网络间 Wilcoxon 符号秩检验，Holm 校正；"至少一个方法得到合格模型"和"没有方法得到合格模型"分组），另加全部网络计分的补充分析（`posthoc_checks.md` 里的那一种），附录同第一批。**报告三份**：第一批原样（已有的表不重算、不改动）、第二批单独、两批合并。论文里写明第二批是看到第一批结果之后才决定加的。
  8. **清单一旦定下，纳入的网络跑完一律报告**，不论结果，不论是否有方法估得出来；运行后不再增删网络。
- 2026-11-17 11:17 PST **第二批测试网络：打开数据核对的结果，清单定下（7 个）；构建约定（写在构建任何网络对象、生成任何 library、运行任何方法之前）。** 源码包从 CRAN 下载到 `data/external/batch2_src/`（`amen` 1.4.5、`mlergm` 0.8.1、`btergm` 1.11.1、`sand` 2.0.0、归档的 `NetData` 0.3），只读了其中的数据文件。
  1. **Add Health 社区 9：排除（C4 补充）。** `addhealthc9` 有 254 个节点，Faux Dixon 有 248 个。去掉属性有缺失或年级为 6 的节点后剩 248 个，sex（124 / 124）、race（129 / 95 / 11 / 13）、grade（34 / 52 / 46 / 49 / 34 / 33）各水平的人数与 `faux.dixon.high` 完全相同，是同一所学校。**与 11:14 第 4 点的出入**：那里写的判定办法要求"节点数相同"，没有预料到 Faux 是去掉缺失属性的节点之后再模拟的；按字面 254 ≠ 248，不算一致。这里按规则本身（同一所学校就排除）判为排除，方向是少纳入一个网络，判定时没有任何方法在它上面的结果。
  2. **Add Health 社区 3：纳入。** 32 个节点，没有任何一个 Faux 是这个规模（去掉缺失后 29–30 个，也没有）。按 11:14 第 4 点，社区 9 排除后社区 3 照常判定，通过 C1–C6。
  3. **`mlergm::classes`：排除（C2）。** 9 个班各 18–26 人，班与班之间没有边，是 9 个群体；最大的 26 人。
  4. **McFarland 课堂：纳入 508 号课堂。** `NetData` 的 `m182`（16）、`S641`（22）、`ergm173`（22）、`mrqap173`（26）、`mrqap182`（15）都不到 30 人。`peerinfl` 有 36 个课堂，按各课堂的最后一个时点算（25 个有第二学期），人数最多的是 508 号（只有第一学期，30 人），其余都不到 30 人。关系是第一学期的朋友提名（每人最多 5 个）；属性是课堂问卷的回答（1–4 级评分和一个是 / 否题）。按现有 `classify_attribute`，不超过 8 个取值的整数编码算分类属性，所以 C3 通过；这与 Glasgow 的 alcohol、drugs、smoking 的处理相同。n 正好在下限上。
  5. **按改后的 C1 重新判定 24 个包**：之前因"节点不是人或组织"被排除的只有 `sand::fblog` 和 `sand::aidsblog`。`fblog` 通过全部条件，纳入；`aidsblog` 现在通过 C1，但没有节点属性，按 C3 排除。其余被 C1 排除的对象（模拟、虚构、动物、国家、二部、生物或技术网络）不受这次改写影响。
  6. **第二批定为 7 个**：`karate`（Zachary，34）、`vdbunt_students`（van de Bunt，32）、`chemnet`（30 个组织）、`swiss_coauthor`（156）、`addhealth_c3`（32）、`french_blogs`（192）、`mcfarland_c508`（30）。7 个里 5 个只有 30–34 个节点。
  7. **构建约定（对 7 个网络一律适用）。** (a) 节点属性：数据集里随网络发布的每个节点层面的变量都保留，只去掉标识、姓名、标签、网址、自由文本和全部缺失的变量；不构造新变量（不把哑变量合并成一个类别，不从二部矩阵导出共同成员关系）。(b) 分类属性的缺失值记为 `Missing` 一个水平（同 Enron）；数值属性只要有缺失就不用（现有的项在有缺失的数值属性上编译不了，本项目不做插补）。(c) 有序属性（4a 的 R3，加 `absdiff`）按 codebook 声明：van de Bunt 的 program（2、3、4 年制）、Add Health 的 grade、McFarland 的各个分级评分题、chemnet 的六个议题立场（−1 / 0 / 1）；加了 `Missing` 水平之后不再是数值的属性，`absdiff` 编译不了就不进 library，与第一批的编译检查相同。(d) 二元协变量（R4）只收同一批行动者上的其他二值关系：chemnet 的 `scito`、`scifrom`、`infrep`；连续的二元变量（瑞士合作网络的距离和两个相似度）不收。(e) 没有回答网络问卷的人，出边记为 0（不设缺失二元组）。(f) 基础 library 用 `stage1_candidate_library.R` 的同一个生成函数，再按 `build_library.R` 的 R1–R4 追加，新项必须能编译；脚本是 `code/add_networks_batch2.R`，只写这 7 个网络的文件，不重建、不改动已有网络的任何文件。(g) 描述文本按 `add_networks_p5.R` 的写法，只写节点、边、属性各是什么，在运行之前写进脚本。(h) `config.json` 是冻结文件，不改：不在其中的网络按现有代码取小网络的设置，种子块由网络名的 SHA-1 派生（与匿名化实验的网络相同）。第二批的名单另存在 `data/batch2_networks.json`。
  8. **第二批跑的方法**：Forge（`forge3`，预算 12）和主表里的五个 baseline（`random`、`tpe`、`rand_rand`、`hill_null`、`stepwise`，预算 50），各 5 次重复，再做 S_eval-L 两组种子的重估。消融臂（`llm_rand` 等）不在作者这次的要求里，不跑。
- 2026-11-17 11:22 PST **第二批测试网络：构建完成，费用和时间的估计（写在提交任何作业之前）。**
  1. **构建结果**（`code/add_networks_batch2.R`，明细在 `analysis/development/library_batch2_report.csv`）：`karate` 34 节点 / 78 边 / 17 项；`vdbunt_students` 32 / 56 有向边 / 39 项（与 `amen::dutchcollege` 最后一个时点的矩阵完全相同）；`chemnet` 30 / 342 / 61 项；`swiss_coauthor` 156 / 160 / 111 项（39 个孤立点）；`addhealth_c3` 32 / 127 / 32 项；`french_blogs` 192 / 1,431 / 15 项；`mcfarland_c508` 30 / 114 / 71 项。只新增了这 7 个网络的文件，已有网络的文件没有改动；冻结文件本机与 CARC 的 md5 一致；7 个网络的种子块互不相同，也不与已有网络相同。
  2. **按约定得到、需要在论文里说明的三处**：(i) `addhealth_c3` 的 grade 有 1 个缺失值，记为 `Missing` 后变成 7 个水平，过不了现有的每水平至少 5 人的门槛，`absdiff("grade")` 也编译不了，所以这个网络的 library 里没有任何 grade 项。(ii) `mcfarland_c508` 的 11 个评分题各有 2 个缺失值，`absdiff` 都编译不了，只有分类形式的项。(iii) `swiss_coauthor` 没用 phdyear、birthyear（数值，有缺失）和 chairtitle（自由文本）。这些对所有方法相同。
  3. **LLM 费用**：Forge 35 次运行（7 个网络 × 5 次重复，预算 12）。第一批每次运行平均 0.125 美元、最高 0.20 美元；这一批有三个网络的属性说明更长，估计合计 5–8 美元，硬上限设为 15 美元。提交前 OpenRouter 账户余额 75.33 美元，key 的剩余额度 62.90 美元。
  4. **计算量**：baseline 最多 8,750 次拟合（7 × 5 个方法 × 5 次 × 50），Forge 420 次；S_eval-L 最多 840 个模型 × 2 组种子（去重后会少）。全部在 CARC，只用 CPU。
  5. **时间**：搜索开始运行后约 1–3 小时；S_eval-L 约 3–12 小时（每个模型每组种子的时限 12 小时）；排队时间不可控（10:58 提交的大网络诊断作业此时仍在排队）。预计 11 月 18 日出结果。
  6. **作业**：`carc/batch2_baselines.sbatch`、`carc/batch2_forge.sbatch`（标签 `main`，与第一批相同）；S_eval-L 用已有的 `carc/reeval_long_add.sbatch`（`SUFFIX=batch2`），设为两个搜索作业都成功结束后自动开始。
- 2026-11-17 11:24 PST **第二批测试网络：已提交。** 11:22 那条写在提交之前。CARC 作业：baseline 14316678，Forge 14316679（`CAP_USD=15`），S_eval-L 14316680（两组种子各一个任务，40 核、120 GB，结果写到 `analysis/reeval_long_s{1,2}_batch2.jsonl`），原 S_eval 重评 14316684（附录用，`carc/batch2_reeval_seval.sbatch`，写到单独的 `analysis/reeval_ans-p5_carc_batch2.jsonl`，不往第一批的文件里追加）。后两个作业在两个搜索作业都成功结束后才开始。提交时四个作业都在排队。提交前核对：7 个网络的文件本机与 CARC 的 md5 一致，CARC 上能读入，种子与本机算出的相同。
  - **报告脚本在任何第二批结果出来之前写好**：`code/report_batch2.py`，输出第一批、第二批单独、两批合并三份，每份含 8a 的主表、全部网络计分的表和附录。它不重新定义任何统计量，只是把网络名单传给 `report.py` 的 `Report` 类，全部网络计分的表照搬 `posthoc_checks.py` 第 4 节。核对：只跑第一批时，它产生的 151 行表格与 `report_main.md`（140 行）和 `posthoc_checks.md`（11 行）里的对应行逐字相同。
  - **第二批结果回来后**重新运行 `python3 code/coef_table.py`，系数表会自动带上第二批（见 11:38 那条）。
  - **结果出来后要做的**：查 `sacct` 有没有 OUT_OF_MEMORY、运行目录里有没有 `error.txt`；把运行拷回 `carc_results/main/`，把重估文件拷回 `analysis/`；`python3 code/report_batch2.py --out analysis/report_batch2.md`。
- 2026-11-17 11:38 PST **报告模型的系数和标准误表（审稿人 R1 的第 3 点；只整理已有的 S_eval-L 记录，没有新的拟合，没有 LLM 调用）。** 脚本 `code/coef_table.py`，输出 `analysis/coefficients_final_models.md`（Forge 的报告模型：小网络 12 次拟合，大网络 7 次；每个网络里每个不同的模型列一次，注明是哪几次运行报告的）和 `analysis/coefficients_final_models.csv`（六个方法、每次运行、7 和 12 两个报告点，共 4,426 行）。
  1. **取哪个模型**：与主表相同，`analyze.reported`（第 2 节 6c 的顺序）。**取哪组估计**：S_eval-L 两组种子（s1、s2）的估计和标准误都列出；z = 估计 / 标准误，p 是双侧正态尾概率；"显著"一栏写的是 |z| > 1.96 在两组、一组还是都不成立。
  2. **只对 S_eval-L 下可用的模型给系数**（两组种子下都收敛并通过密度检查）。不可用的报告模型只列出模型和状态，不给估计；CSV 里保留已存的数值并标 `usable = 0`。
  3. **必须写进论文的限制**：这些是所选模型自身的 Wald 统计量，没有对"模型是在同一个网络上搜索出来的"做任何校正（post-selection inference），只描述拟合出的模型，不是验证性检验。表头和脚本说明里都写了这一点。
  4. **核对**：由 CSV 数出的测试网络 12 次拟合时合格的报告模型数是 Forge 21、stepwise 8、hill-climb 3、random local search 13、random 11、TPE 15，与 `budget_evidence.md` 的 12 次一栏相同；Faux Mesa 的 BIC（1764.7）与主表相同；没有缺 S_eval-L 记录的报告模型。
  5. **表里看得到的两件事**：(i) 可用模型里有 30 行系数没有标准误（Manufacturing 的 `idegree0` / `odegree0`、Noordin 的几个 `nodematch` 水平等），都是对应统计量在观测网络里取到边界、估计发散的项；其中属于 Forge 的只有一个，Email-Eu 第 3 次运行的 `edges + isolates`，`isolates` 的估计是 9.9 × 10²⁶。这个模型在 S_eval-L 下记为可用但不合格，表里照实列出。(ii) Faux Magnolia 上 Forge 的 5 个报告模型在 S_eval-L 下都不可用，所以没有系数。
- 2026-11-17 11:44 PST **LLM 部分最后两项实验：运行前的规定和解读（作者 2026-11-17 决定；写在实现、试跑和任何运行之前）。** 两项都是事后决定的：是在看到 GPT-5.4 版 Forge 在全部测试数据上的结果之后加的。冻结的 Forge（7c）及其已有结果不变，仍是论文的主结果。作者同时决定不做：开源模型、合成集上的副作用检查、新的 Facebook100 学校；合成集只跑 `neu`。
  1. **实验 A：换模型的稳健性（Claude Sonnet 5.5）。**
     - **模型**：`anthropic/claude-sonnet-5.5`，经 OpenRouter，参数与 7c 相同。它是 7b 规则下的第二名（① 分不出，② 全为 0，③ GPT-5.4 5/6、Sonnet 4/6、Sol 2/6、Terra 1/6）。它在开发数据上跑过 36 次，没有在任何测试数据上跑过。
     - **提示词和流程一字不改**：用冻结的 `run_search.py` 和 `methods.py`，方法名 `forge3`，只把环境变量 `FORGE_LLM_MODEL` 换掉。运行标签 `sonnet55`，与 GPT-5.4 的运行分开存放。
     - **范围**：合成测试集 120 节点 `neu` 条件每种生成模型的 01–06 号（60 个网络，各 1 次，预算 12，与 GPT-5.4 版在同一批网络上）；10 个测试网络各 3 次重复（第 1–3 次，预算 12）。第二批测试网络不跑。
     - **评估**：测试网络用 S_eval-L（两组种子，`reeval_long.py --tags sonnet55`）；合成集用主结果里合成集的同一套恢复分析（`recovery.py`），口径不变。
     - **分析（现在固定）**：(i) 合成集：机制层面的精确恢复，Stage I 和最终模型、b = 7 和 12，Sonnet 对 GPT-5.4 在同样 60 个网络上配对（都恢复 / 只有一方 / 都没有，精确 McNemar 检验）；沿用 7b 的容差并按规模折算，相差不超过 4 个（60 个中）视为分不出。同时报告选入无关属性的运行数和不可用回复的比例。(ii) 测试网络：主表的算法不变，把 Forge 一列换成 Sonnet 的 3 次运行，与五个 baseline 各 5 次一起排名；为了同口径，GPT-5.4 也只取第 1–3 次重复按同样办法算一遍，两者并列。报告合格的报告模型数、平均名次、对每个 baseline 胜 / 平 / 负的网络数、Wilcoxon + Holm。
     - **解读（现在固定）**：如果 Sonnet 版对五个 baseline 的方向与 GPT-5.4 版相同（在多数计分网络上平均名次更好），并且合成集上的精确恢复分不出或更好，就说"主要结论不依赖于选中了 GPT-5.4"。否则照实报告差在哪里，不说稳健。每个网络只有 3 次重复，这是描述性的对照，不是新的主结果。
     - **费用**：作者按账单估计 15 美元（GPT-5.4 在 `neu` 60 次上实际花了约 6.8 美元，测试网络每次 0.125 美元，Sonnet 在选模型时的费用是 GPT-5.4 的 1.46 倍）。作业硬上限 25 美元；实际费用超过预计的 1.5 倍（22.5 美元）就停下来问作者。
  2. **实验 B：改提示词的验证（只改诊断出的两处，其余不变；模型仍是 `openai/gpt-5.4`）。** 依据是 2026-11-17 09:15 那条诊断。
     - **改动 1（Stage I 的输入）**：在给 LLM 的属性说明里，对每个分类属性已经列出的每个取值加上该取值节点的平均度数（无向：`mean_degree`；有向：`mean_indegree`、`mean_outdegree`），并给出全体节点的平均值作参照。只加数值，不加任何解读或提示语。Stage III 看到的属性说明不变。
     - **改动 2（Stage III，当前模型不合格的那个分支）**：把这一条 `- attribute and covariate terms rarely repair a structural misfit on their own.` 换成 `- if structural terms have failed to estimate or to converge in the models evaluated so far, try attribute and covariate terms first.` 提示词其余部分逐字不变。
     - **实现**：冻结文件不改。`code/run_search_pf.py` 调用冻结的 `run_search.py`，只在内存里替换这两处（做法同 `run_search_seedalias.py`），并在每次生成提示词时核对被替换的那句话恰好出现一次。运行标签 `promptfix`，方法名仍是 `forge3`，所以搜索种子和每次 LLM 调用的 seed 与冻结版的同一次重复相同。评估设置和缓存与主结果相同（同一个模型的拟合直接沿用）。
     - **范围**：5 个大网络各 3 次，预算 7。**只跑一次，跑完不再调提示词**；结果不论好坏都报告。
     - **跑之前就知道的限制**：(i) 5 个网络里项库中有分类属性主效应项的只有 Caltech（`nodefactor` 的 status、gender、house、year）和 Twitch（mature、partner）。Email-Eu 只有 `nodematch("department")`，Bitcoin 没有任何属性项，College 只有数值属性（`nodecov` 等，冻结版 3 次运行都已经拟合过）。所以"会不会去试分类属性的主效应"只能在 Caltech 和 Twitch 上看。(ii) 冻结版的参照（已有记录）：含 `nodefactor` 的拟合，Caltech 0/21，Twitch 1/21（3 次运行里的 1 次）。(iii) 诊断就是从这 5 个网络上得出的，这不是在新数据上的检验；每个网络 3 次；这不是 Forge 的新版本，不进主表。
     - **衡量和解读（现在固定）**：(a) **行为**：每次运行是否拟合过至少一个分类属性的主效应项，以及含属性项的拟合占比。"盲点来自提示词"得到支持：Caltech 和 Twitch 上各至少 2/3 的运行拟合过分类属性主效应项。只在其中一个网络上成立记"部分支持"；都不成立记"不支持"。(b) **结果**：报告模型（b = 7）按 S_eval-L 重估，与冻结版 Forge、random、TPE 的报告模型一起按 6c 顺序排名。只有在至少 3 个网络上改后版本的平均名次好于冻结版，才说"改提示词后大网络上的结果改善"；否则写"行为变了、结果没有改善"或照实写。(a) 成立而 (b) 不成立也是一个要报告的结果。
     - **费用**：预计 2–3 美元（冻结版在大网络上每次 0.129 美元，15 次）。硬上限 5 美元；超过预计的 1.5 倍（4.5 美元）就停下来问作者。
  3. **试跑（两项都先跑 5 次，作者确认后再跑其余）。** A：3 个合成网络（`closure`、`reciprocity`、`rich_undirected` 的 01 号 `neu`）加 `faux_mesa`、`lazega` 的第 1 次重复；预计约 0.9 美元。B：5 个大网络各跑第 1 次重复；预计 0.7–1.0 美元。试跑用的就是正式的设置和种子，是正式运行的一部分，之后不重跑。**试跑阶段我只看费用、LLM 调用是否正常、有没有报错，不看模型结果**；任何一项试跑的费用超过预计的 1.5 倍就停。
  4. **LLM 调用日志**：每次调用的完整记录（提示、回答、设置、token、费用、耗时）已经逐次落盘在各运行目录的 `llm_calls/` 下；投稿时与代码一起存 Zenodo。打包脚本和清单另记。
- 2026-11-17 11:50 PST **两项实验的实现、核对和试跑。**
  1. **实验 B 的实现核对（提交之前）**：`code/pf_degree_by_level.R` 算出的各取值节点数与 context 里的计数逐个相同。Stage I 输入的差别（`run_search_pf.py --show`）：Twitch 只多 10 行（mature、partner 各取值的平均度数和全体平均），Caltech 多 617 行（155,235 → 173,496 字符，其中 highschool 有 500 个取值），Bitcoin 和 College 没有分类属性，输入不变，Email-Eu 多 department 的 42 个取值。Stage III 提示词在一个已有的开发网络运行上对比：当前模型不合格时只有那一行不同，当前模型合格时逐字相同。冻结文件的 md5 没有变，本机与 CARC 一致。
  2. **试跑已提交**：A 的试跑 14316922（debug 分区，上限 1.3 美元）；B 的试跑 14316923（5 个大网络各第 1 次重复，上限 1.5 美元），提交时在排队。
  3. **A 的试跑结果（只看了费用和调用是否正常）**：5 次运行全部正常结束，各 12 次拟合、10 次 LLM 调用，共 50 次调用，没有解析失败的回复，返回的模型都是 `anthropic/claude-sonnet-5.5`，没有报错；用时 4 分 40 秒。**实际费用 0.889 美元**（预计约 0.9）：3 个合成网络 0.139、0.152、0.157，`faux_mesa` 0.174，`lazega` 0.266。按此推算全部 90 次约 15 美元（合成集 60 次约 9 美元，测试网络 30 次约 6 美元），与作者的估计一致，低于 22.5 美元的停线。作业日志里每次运行那一行带有搜索时的 best q，我看到了这 5 个数，没有打开运行目录，也没有算恢复或合格与否。
  4. **等作者确认后再提交 A 的其余 85 次**（`STAGE=full`，上限 25 美元，已完成的 5 次不重跑）。B 的试跑结束后同样先报费用。
  5. **LLM 调用日志**：`code/pack_llm_logs.py --check` 清点：用于论文的运行 762 次、6,859 次调用、77.34 美元；已作废或开发阶段的运行 240 次、2,980 次调用、29.20 美元；每次调用都有返回的回答；没有任何文件含密钥、授权头、用户名或本机路径。正式打包等最后一批结果拷回之后做。
- 2026-11-17 11:57 PST **OpenRouter key 更换（作者自己输入；记录只为说明哪些运行用的是哪把 key，对结果没有影响）。** 作者 11:55 通过 `carc/set_openrouter_key.sh`（不回显的输入提示）换了新 key，并拷到了 CARC（11:55:27）。作业在启动时读 key：实验 B 试跑的 Caltech、Email-Eu、College（11:45–11:47 启动）用旧 key；Bitcoin（11:55:35 启动）以及之后启动的作业用新 key。新 key 属于另一个账户，更换时余额约 41.7 美元（key 自身的额度 250 美元）。模型、参数和提示词不受 key 的影响。
- 2026-11-17 12:00 PST **第二批 Forge 作业的硬上限由 15 美元降到 10 美元（作者要求；原因是新 key 所在账户的余额约 41.7 美元，略低于各作业上限之和）。** 排队中的作业不能改环境变量，所以用 `CAP_USD=10` 重新提交为 14317207，把 S_eval-L（14316680）和原 S_eval（14316684）的依赖改接到新作业，然后取消了原来的 14316679。取消时它还在排队，没有运行过，没有任何调用或结果。预计费用不变（5–8 美元），其他设置不变。损失的只是约 37 分钟的排队时间。README 和 11:24 那条里的作业号 14316679 以此为准改读 14317207。
- 2026-11-17 13:16 PST **实验 A（Claude Sonnet 5.5）其余 85 次：作者确认，提交（本条写在提交之前）。** 作者看过试跑的实际费用（5 次 0.889 美元，推算全部约 15 美元）后回复"确认"。提交方式与 11:44、11:50 两条所写完全一致：`carc/sonnet55.sbatch`，`STAGE=full`，`CAP_USD=25`（试跑和正式共用同一个账本，已花的 0.889 美元计入上限），标签 `sonnet55`，提示词、流程、预算（12）都不变，已完成的 5 次不重跑。范围：10 个测试网络各 3 次（30 次，其中 2 次已在试跑中完成）+ 合成测试集 n120 `neu` 60 个网络各 1 次（其中 3 次已完成）。
  - 提交前检查（13:15）：新 key 所在账户余额 41.50 美元（额度 50，已用 8.50）；各作业上限之和约 39.1 美元（第二批 Forge 10 + 本作业剩余 24.1 + 实验 B 5），低于余额。
  - 停止规则不变：实际费用超过预计的 1.5 倍（22.5 美元）就停下来问作者；硬上限 25 美元由账本强制执行。
  - 实验 B 试跑此时的状态（只看费用和运行状况，不看结果）：5 个中 3 个已结束（Caltech、Email-Eu、Bitcoin），College 和 Twitch 还在跑；账本 0.679 美元、15 次调用。**B 的其余 10 次没有提交**，等试跑全部结束、把实际费用报给作者并得到确认之后再提交。
  - 已提交：作业 **14318727**（13:16:35，`main` 分区，时限 24 小时），提交时在排队。提交前核对过 CARC 上的 `carc/sonnet55.sbatch`、`code/methods.py`、`code/run_search.py`、`code/llm.py`、`code/forge_eval.py` 与本机逐字节一致。
  - 费用监视：本机后台每 5 分钟读一次账本；累计超过 22.5 美元（预计的 1.5 倍）就自动 `scancel` 该作业并通知作者，不等硬上限。被取消的作业可以续跑（已完成的运行会跳过，已记录的调用会重放，不重复收费）。
- 2026-11-17 14:37 PST **实验 B（改提示词验证）试跑结束；只报费用和运行状况，其余 10 次等作者确认。** 作业 14316923 的 5 个任务全部 COMPLETED（Caltech 26 分钟、Email-Eu 49 分钟、College 2 小时 45 分钟、Bitcoin 18 分钟、Twitch 1 小时 22 分钟），没有 `error.txt`，每次都跑满 7 次拟合。
  - **费用**：账本 0.784 美元、21 次调用（Caltech 0.293、Email-Eu 0.157、Twitch 0.116、College 0.115、Bitcoin 0.102）。预计 0.7–1.0 美元，在预计之内，低于 1.5 美元的停止线。平均每次 0.157 美元，高于冻结版的 0.129 美元，原因是 Stage I 的输入变长了（Caltech 多 617 行）。
  - **按此推算全部 15 次**：再跑 10 次约 1.57 美元，合计约 2.35 美元（预计 2–3，停止线 4.5，硬上限 5）。
  - **调用状况**：21 次调用全部一次成功，没有报错、没有空回答、没有解析失败，返回的模型都是 `openai/gpt-5.4`，没有被丢弃的参数。16 次 Stage III 提示词全部含替换后的句子，没有一次含被删掉的原句，说明内存补丁按设计生效。
  - **说明（如实记录）**：上面最后一项检查顺带透露了一点结果信息：补丁只在当前最优模型不合格时改动提示词，16 次全部被改动，即这 16 次调用时当前最优模型都不合格。除此之外没有看任何拟合结果、BIC 或选出的模型。这不影响后续做法：实验 B 的规则是只跑一次、跑完不调，其余 10 次用的是同一份代码和提示词。
  - **key**：Caltech、Email-Eu、College 三个任务用的是旧 key，现在都已结束；CARC 上已没有任何作业还在用旧 key（仍在运行的 14316263_1 是评估作业，不调用 LLM）。旧 key 可以作废，两处 `.env.old-*` 备份可以删除，由作者决定。
  - **没有提交其余 10 次**（`REPS=3`，上限 5 美元）。等作者确认。
- 2026-11-17 15:53 PST **实验 A（Sonnet 5.5）正式运行结束；第二批的 Forge 结束、基线作业启动即失败并重新提交（本条写在重新提交之前）。** 只记费用和运行状况，没有看任何结果。
  1. **实验 A**：作业 14318727，15:20 开始、15:50 结束（30 分钟），COMPLETED。90 次运行全部有 `summary.json`、全部跑满 12 次拟合、没有 `error.txt`。账本 **15.211 美元**、901 次调用（测试网络 30 次 6.10 美元，合成 `neu` 60 次 9.11 美元），与预计的 15 美元一致，低于 22.5 美元的停止线。返回的模型全部是 `anthropic/claude-sonnet-5.5`，没有被丢弃的参数。901 次调用中有 2 次回答不是合法 JSON（`faux_mesa` 第 3 次重复的第 3 次调用、`syn3_test_closure_n120_05_neu` 的第 7 次调用），按冻结流程处理（该轮没有可用的修改，继续下一轮），两次运行都照常完成；不重跑。
  2. **第二批 Forge**：作业 14317207，14:48–15:03，COMPLETED。7 个网络各 5 次共 35 次运行全部完成，没有 `error.txt`。账本 **4.766 美元**、363 次调用（预计 5–8，上限 10）。
  3. **第二批基线作业 14316678 没有产生任何运行。** 它 14:43 启动后 1 秒就结束：作业环境里没有 `module` 命令，加载不到 Python 3.11，`run_search.py` 在第一行就报语法错误。原因是 11:24 那次提交是在非登录 shell 里执行的 `sbatch`（其他作业都是在登录 shell 里提交的）。脚本最后一行是 `echo`，所以 Slurm 把它记为 COMPLETED，依赖它的两个评估作业被放行。它们还没有开始运行，我在 15:53 把它们挂起了（`scontrol hold`）。同一次提交的 S_eval-L（14316680）和原 S_eval（14316684）也是在非登录 shell 里提交的，会以同样的方式失败。
  4. **处理**：取消 14316680 和 14316684（都没有运行过）；在登录 shell 里重新提交三个作业，脚本、参数、网络清单、种子都不变：基线 `carc/batch2_baselines.sbatch`；S_eval-L `carc/reeval_long_add.sbatch`（`NETS` 为 7 个网络、`TAGS=main`、`SUFFIX=batch2`、`WORKERS=36`、40 核、120G）和原 S_eval `carc/batch2_reeval_seval.sbatch`，两者依赖新的基线作业（`afterok`）。Forge 的 35 次运行保留，不重跑。
  5. **防止再次发生**：`carc/env.sh` 加一行，在没有 `module` 命令时先加载 `/etc/profile.d/modules.sh`；这只影响环境加载，不涉及任何冻结文件。
  6. **对结果的影响**：没有。基线方法不调用 LLM，结果只取决于网络、方法、种子和预算，与 Forge 先跑还是后跑无关。第二批的报告要等基线和两个评估作业完成，比原计划晚几个小时。
- 2026-11-17 15:54 PST **第二批的三个作业已重新提交；实验 A 测试网络部分的 S_eval-L 评估提交（本条写在评估提交之前）。**
  - 重新提交（15:53，登录 shell）：基线 **14321701**；S_eval-L **14321702**（两组种子）和原 S_eval **14321703**，都依赖 14321701（`afterok`）。原来的 14316680 和 14316684 已取消，没有运行过。`carc/env.sh` 的补丁已在 CARC 的非登录 shell 里验证：加载后是 Python 3.11.9 和 R 4.4.3，与登录 shell 相同。
  - 实验 A 的评估按 11:44 那条的规定做：`carc/reeval_long_add.sbatch`，`TAGS=sonnet55`，`NETS` 为 10 个测试网络，`SUFFIX=sonnet55`，默认资源（16 核、64G、15 个进程）。预演（`--dry-run`）：每组种子有 25 个模型还没有 S_eval-L 记录（其余的报告模型与已评估过的模型相同，直接沿用）。不调用 LLM，没有费用。合成集部分不需要重估，用 `recovery.py` 的同一套分析。
  - 已提交：实验 A 的 S_eval-L 评估作业 **14321716**（两组种子，15:54）。
- 2026-11-17 22:23 PST **实验 B（改提示词验证）其余 10 次：作者确认，提交（本条写在提交之前）。** 作者看过试跑的实际费用（5 次 0.784 美元，推算再花约 1.57 美元）后回复"确认，提交"。提交方式与 11:44 那条所写一致：`carc/promptfix.sbatch`，`REPS=3`，`CAP_USD=5`（与试跑共用同一个账本，已花的 0.784 美元计入上限），标签 `promptfix`，5 个大网络各补第 2、3 次重复，预算 7；试跑完成的第 1 次重复不重跑。代码和提示词与试跑完全相同（CARC 上的 `code/run_search_pf.py`、`carc/promptfix.sbatch`、`data/promptfix_degree_by_level.json` 与本机逐字节一致），只跑这一次，跑完不调。
  - 提交前检查（22:23）：账户余额 22.36 美元；此时没有其他会调用 LLM 的作业在排队或运行。
  - 停止规则：账本累计超过 4.5 美元（预计上限 3 美元的 1.5 倍）就自动取消并问作者；硬上限 5 美元由账本强制执行。
  - 在登录 shell 里提交（见 15:53 条）。
  - 已提交：作业 **14330098**（5 个任务，22:23:30，`main` 分区），提交时在排队。本机后台每 10 分钟读一次账本，超过 4.5 美元自动取消。
- 2026-11-17 22:25 PST **实验 A 的分析脚本：11:44 那条里没有写细的几处，现在定下来（写在脚本第一次对数据运行之前；此时我没有看过 Sonnet 运行的任何结果）。** 运行状况：实验 A 测试网络部分的 S_eval-L 评估作业 14321716 已完成（两组种子各 25 个模型；s1 有 1 个 `DENSITY_RUNAWAY`，其余 OK），已拷回 `analysis/reeval_long_s{1,2}_sonnet55.jsonl`。第二批基线作业 14321701 也已完成（175 次运行，没有 `error.txt`），评估作业在排队。脚本是 `code/report_sonnet.py`，输出 `analysis/report_sonnet55.md`。
  1. **合成集**：60 个网络（n120、`neu`、01–06 号），每个网络两种模型各 1 次运行。三个量：Stage I 的第一个候选模型、b = 7 的报告模型、b = 12 的报告模型，口径与 `recovery.py` 相同（机制 = 项的族 + 属性；精确恢复 = 机制集合与真值完全相同）。每个量给配对表和精确 McNemar 检验（对不一致的对做双侧二项检验）。"分不出"= 两种模型精确恢复的个数相差不超过 4。**"合成集上分不出或更好"要求三个量都满足**（取较严的读法）；有任何一个量 Sonnet 少 5 个或更多，就不算。
  2. **测试网络**：`report.py` 的 `section_b`（主表算法，S_eval-L）原样调用，只把 Forge 一列的运行换成 Sonnet 的第 1–3 次，或 GPT-5.4 的第 1–3 次；baseline 仍是各 5 次。b = 7 和 12 都报告。**"方向相同"在 b = 12（主表的报告点）上判定**：对每个 baseline，在计分网络（至少一种方法得到合格模型的网络）中 Forge 平均名次更好的网络数是否超过一半；五个 baseline 上这个"是 / 否"Sonnet 版与 GPT-5.4 版（第 1–3 次）全部相同，才算方向相同。b = 7 的同一张表并列给出，不参与判定。
  3. **不可用回复的比例** = 回答无法解析的调用数 / 全部调用数，按模型分别在合成集 60 次运行和测试网络运行上数。**选入无关属性的运行数**沿用 `recovery.py` 的定义（模型里有与连边无关的属性的项）。
  4. 结论一句话按 11:44 的规定由 1 和 2 机械得出，脚本直接打印，不另行斟酌。
- 2026-11-17 22:27 PST **大网络诊断（事后；规则和解读见 10:57 那条）：主要比较已齐，按事先的规则诊断不成立。中间记录，作业 14316263 还在跑补充部分。**
  1. **进度**：两个任务 14:17、14:41 开始。简化模型 45 个：第一组种子 45/45，第二组 44/45（差的是 Twitch 的一个补充模型，不在主要比较里）。Stage I 候选原样再估 27 个：22/27 和 20/27。主要比较用到的模型两组种子都已评估，下面第 2 点的判定不会再变。
  2. **主要比较（R1，每次 Forge 运行排第一的 Stage I 模型去掉全部依赖项，对 random、TPE 在 7 次拟合时的报告模型，6c 顺序的平均名次，9 个模型一起排）**：
     - Caltech：**不明确**。简化模型 3/3 可用，max|z| 10,700.0（只含 edges 是 21,354.0）；平均名次 4.0，好于 random（7.7），差于 TPE（3.3，`nodefactor("year")` 的两个模型是 982.7 和 1,009.7）。
     - Email-Eu：按规则记**支持**（平均名次 4.5，random 4.8，TPE 5.7），但这是靠 random、TPE 多次没有可用模型得来的：简化模型 `edges + nodematch("department")` 的 max|z| 是 433,182.0，与只含 edges 完全相同；TPE 唯一可用的 `edges + odegree(0)` 是 63,710.0。
     - College：**支持**。简化模型 3/3 可用，max|z| 1,764.2–1,995.7（只含 edges 2,433.7）；平均名次 2.0，random 5.5（最好的 2,100.9），TPE 7.5（没有可用模型）。
     - Twitch：**不明确**。三者平均名次都是 5.0。简化模型两个可用（26,649.6 和 27,835.0，只含 edges 28,362.0），一个两组种子都 CRASH；random 的 `edges + nodecov("days")` 是 14,996.6，TPE 最好的是 19,710.7。
     - **判定**：4 个可检验的大网络里 2 个支持，不到事先规定的 3 个，所以"机制对、只是可估计性不足"这个诊断**不成立**。Bitcoin、Manufacturing、Enron 在 R1 下简化后只剩 edges，不可检验（事先已写明）。
  3. **次要比较（R2，保留 `mutual` 和单个度数计数）**：Email-Eu、College、Bitcoin 上简化模型 0/3 可用（含 `mutual` 的模型在一组或两组种子下不收敛；College 上连 `edges + mutual`、`edges + odegree(0)`、`edges + idegree(0)` 都不收敛），记不支持。Manufacturing 记支持（`edges + mutual` 5/5 可用，但 max|z| 与只含 edges 相同，13,158.0，名次好于 random 和 TPE 只因为它们多数运行没有可用模型）。Enron 不支持（29.0 对 14.4 和 17.5）。Caltech、Twitch 与 R1 相同。
  4. **Twitch 上的 CRASH**：`edges + nodecov("days") + nodematch("partner") + nodefactor("partner") + nodecov("views")` 在两组种子下、另一个含 `nodematch("mature")` 的模型在第一组种子下，R 进程以信号 11 退出，位置在 ergm 的 `mple.existence` 调用的线性规划求解（`solve(lprec)`），不是内存不足（作业内存峰值 144–151 GB，上限 180 GB）。按评估器原有的规定记为 CRASH，即不可用；评估器不改，不重跑。
  5. **Stage I 候选原样再估（多给重启和时间；到目前为止）**：已有两组结果的候选里没有一个在两组种子下都可用。Caltech 的 4 个候选用满 9 次 SA 后 |t| 在 0.26–0.73（阈值 0.3），只有一个在第二组种子下收敛；其余网络是密度检查不过或不收敛。没收敛的模型的 q 不作为结果报告。
  6. **更正我自己 11 月 17 日上午的预估**：我当时预计 Caltech 的简化模型会停在 21,354（与只含 edges 相同），实际是 10,700.0，减了一半，但仍比 TPE 的主效应模型差一个数量级。
  7. 报告 `analysis/large_reduction.md`（此时带"未评估完"的警告）。作业结束后补一条最终记录。
- 2026-11-17 22:26 PST **实验 A（Sonnet 5.5）结果：`analysis/report_sonnet55.md`（`code/report_sonnet.py`，按 11:44 和 22:25 两条的规定，只运行了一次，没有改过规定）。** 核对：合成集部分的每个数与 `recovery.py` 对两个标签的输出完全一致；测试网络部分没有任何模型缺 S_eval-L 记录；GPT-5.4 第 1–3 次的 `faux_mesa` BIC 1764.7 与主表相同。
  1. **合成集（60 个网络，配对）**：精确恢复 Stage I 4 对 5（GPT-5.4 对 Sonnet，下同），b = 7 为 40 对 47（只有 GPT 2 个、只有 Sonnet 9 个，McNemar p = 0.065），b = 12 为 47 对 49（只有 Sonnet 2 个，p = 0.500）。按容差（相差不超过 4）：Stage I 和 b = 12 分不出，b = 7 Sonnet 更好。Stage I 第一个候选模型里选入无关属性的运行 18 对 25（Sonnet 更多），b = 12 的报告模型里 4 对 3。无法解析的回答 0/674 对 1/604。两种模型在 `rich_directed` 上都是 0/6。
  2. **测试网络（b = 12，Forge 各取第 1–3 次）**：合格的报告模型都是 12/30。计分的 5 个网络上，对五个 baseline 平均名次更好的网络数：GPT-5.4 为 5、5、5、5、4（对 TPE 输 1 个），Sonnet 为 5、5、5、5、5；方向全部相同。Wilcoxon p 都是 0.062（5 个网络能得到的最小值）或 0.125，Holm 校正后 0.312，**两种模型都不显著**，与主表的情况一致。b = 7 同样（各 4 个计分网络，全部更好）。
  3. **不计分的 5 个网络（没有任何方法得到合格模型，只作描述）**：两种模型互有高低。Sonnet 在 `faux_magnolia`、`uk_faculty` 上名次更好，在 `enron_emails`（19.3 对 8.0）和 `faux_dixon`（10.8 对 3.0）上更差；`enron_emails` 和 `manufacturing_emails` 上 Sonnet 报告模型的 max|z| 明显更大。
  4. **按事先规定得出的结论**：两个条件都满足（合成集三个量都是分不出或更好；b = 12 上对五个 baseline 的方向全部相同），所以写"主要结论不依赖于选中了 GPT-5.4"。同时必须写明的限制：每个网络只有 3 次重复；计分网络只有 5 个；这是描述性的对照，不是新的主结果，也没有显著性上的新证据；上面第 3 点的差异照实报告。
- 2026-11-18 01:16 PST **第二批测试网络的结果：`analysis/report_batch2.md`（脚本 `code/report_batch2.py` 是 2026-11-17 在任何第二批运行开始之前写好的，这次只运行了一次，没有改动）。** 7 个纳入的网络全部报告。
  - **运行状况**：基线 14321701（175 次）、Forge 14317207（35 次）、S_eval-L 14321702（两组种子各 300 个模型）、原 S_eval 14321703（300 个模型）全部 COMPLETED，没有 OUT_OF_MEMORY，没有 `error.txt`，没有 CRASH 状态；`reeval_long.py --dry-run` 确认没有剩余未评估的模型；报告里没有"缺评估记录"的警告。第一批的表与 `report_main.md` 逐行一致，`report_main.md` 没有被改动。
  - **主表（先合格再比 BIC 的平均名次，S_eval-L，b = 12）**：
    - 第二批单独：6 个计分网络（`french_blogs` 上没有任何方法得到合格模型，不计分）。Forge 平均名次 6.10，baseline 12.0–23.7；对五个 baseline 更好 / 持平 / 更差的网络数：stepwise 6/0/0、hill-climb 5/0/1、random local search 6/0/0、random 5/0/1、TPE 6/0/0。Wilcoxon p 0.031–0.094，**Holm 校正后都是 0.156，不显著**。6 个网络时双侧 Wilcoxon 能得到的最小 p 是 0.031，乘 5 后是 0.156，所以这个批次单独不可能在 Holm 校正后达到 0.05。
    - 第一批（原样）：6 个计分网络，6/0/0 ×5，Holm 0.156（与 `report_main.md` 相同）。
    - 两批合并：12 个计分网络，12/0/0、11/0/1、12/0/0、11/0/1、12/0/0；Forge 平均名次 5.53，baseline 14.6–22.7；**Holm 校正后五个都是 0.002**。b = 7：8 个计分网络，Holm 都是 0.039。
  - **全部网络计分的补充分析（S_eval-L，b = 12）**：第二批 7 个网络，Holm 0.078–0.156；合并 17 个网络，Holm 0.001–0.005（b = 7 为 0.000–0.011）。
  - **附录**：原 S_eval 下同一张表，合并 b = 12 的 Holm 为 0.007–0.010，第二批单独为 0.156。**事先规定的分析（第 8 节原文的 best-q 中位数）仍然不显著**：第二批 b = 12（S_eval）Holm 0.234–0.469；合并 17 个网络 Holm 0.253–1.000（S_eval）、0.288–0.519（S_eval-L）。
  - **Forge 不占优的地方（照实记录）**：`karate` 上所有方法 5/5 合格，Forge 的平均名次（11.8）不如 hill-climb（9.1），与 random local search（12.1）接近；`addhealth_c3` 上 Forge 0/5 合格，random 的名次更好；`french_blogs` 上没有任何方法合格，Forge 的名次居中偏后；`chemnet` 上 Forge 1/5 合格。合格的报告模型数（b = 12，35 次运行）：Forge 18、random 13、TPE 10、random local search 8、hill-climb 7、stepwise 5。
  - **怎么写（按 11:14 条的规定）**：三份都报告，并写明第二批是看到第一批结果之后才决定加的。合并后的显著性来自两批相加，不能当作事先计划好的检验；只有"第二批单独"不受"看了结果再加数据"的影响，而它单独是方向一致、Holm 校正后不显著。事先规定的 best-q 分析在哪一种划分下都不显著，这一点仍然必须报告。
  - **系数表已重跑**（`code/coef_table.py`）：加入第二批后 CSV 6,679 行，没有缺 S_eval-L 记录的模型。
- 2026-11-18 02:50 PST **大网络诊断（事后）：作业 14316263 结束，最终结果。判定与 11-17 22:27 那条相同：按事先的规则，诊断不成立（4 个可检验的大网络里 2 个支持）。**
  1. **作业**：两个任务 02:17、02:41 结束，状态 COMPLETED，各用时 12 小时 0 分（最后几个模型用满了 S_eval-L 每个模型 12 小时的时限；作业时限 40 小时，没有被作业时限截断），内存峰值 151 GB 和 144 GB（上限 180 GB），没有内存不足。简化模型 45/45、Stage I 候选 27/27，两组种子都齐；`analysis/large_reduction.md` 不再有警告。
  2. **主要比较和次要比较**：与 22:27 那条的第 2、3 点逐项相同，没有变化。
  3. **Twitch 的 CRASH（补全）**：两个简化模型（都含 `nodecov("days") + nodematch("partner") + nodecov("views")`，一个再加 `nodefactor("partner")`，一个再加 `nodematch("mature")`）在两组种子下都以信号 11 退出，位置相同（ergm 的 `mple.existence` 里的线性规划求解）。记为不可用，不重跑，评估器不改。其中前一个是一次 Forge 运行排第一的提议的简化版，计入主要比较（Twitch 的 2/3 可用）。
  4. **Stage I 候选原样再估（最终）**：27 个候选里**没有一个**在两组种子下都可用，也没有合格的。按两组种子的状态：Caltech 5 个中 3 个两组都不收敛，1 个只在第二组收敛（|t| 0.26），1 个两组都超时；Email-Eu 4 个是密度检查不过、不收敛或超时；College 4 个全部密度检查不过；Bitcoin 6 个是密度检查不过、不收敛或超时；Twitch 8 个是不收敛、密度检查不过或超时。超时共 9 次（第一组 3，第二组 6），都是用满 12 小时。结论：把重启从 2 次加到 8 次、时限从 3 小时加到 12 小时，不能让 Forge 的 Stage I 候选变得可用。这里没有试更长的链（见 10:57 那条）。
  5. **怎么写（建议，等作者定）**：大网络上的局限按两条写。(a) 含结构项的模型估不出来，多给重启和时间也不行；(b) 属性机制也没有选全：去掉结构项后，Forge 的提议只在 College 上明显好于 random 和 TPE，Caltech 上好于 random 但比 TPE 的主效应模型差一个数量级，Twitch 上分不出，Email-Eu 上简化模型与只含 edges 的模型没有差别。"提议方向是对的，只是估不出来"这句话不能写。
- 2026-11-18 11:45 PST **实验 B（改提示词验证）其余 10 次：作业 14330098 结束，8 次完成，2 次因集群文件系统出错中断；按原设置续跑这 2 次（本条写在提交之前）。**
  1. **作业和费用**：5 个任务 02:33–11:34 结束。账本累计 2.010 美元、60 次调用（试跑 0.784 美元 21 次 + 本次 1.226 美元 39 次），低于预计（2–3 美元）和上限（5 美元），没有触发 1.5 倍的停止线。Caltech、Email-Eu、Bitcoin、Twitch 各 3 次重复齐全，每次 7 次拟合，调用记录没有错误。
  2. **中断的 2 次**：`college_msg` 的第 2、3 次重复。两次都已完成 Stage I 调用和第 1 次拟合（结果分别是密度检查不过、超时 3 小时），在第 2 次拟合时写 `/scratch1` 上的缓存文件失败（08:05 的 `[Errno 5] Input/output error` 和 10:25 的 `[Errno 108] Cannot send after transport endpoint shutdown`，都是 scratch 文件系统的错误）。这是基础设施故障，与提示词、模型和拟合结果无关；出错时这两次运行还没有任何可用模型。同一时段在跑的 Twitch 第 2、3 次重复正常完成。Slurm 状态仍是 COMPLETED，是读作业日志才发现的。
  3. **续跑方式**：只重新提交数组任务 2（`college_msg`），`REPS=3`、`CAP_USD=5`、同一账本、同一标签，代码和提示词不变，在登录 shell 里提交。`run_search.py`（冻结，未改）对未完成的运行的既定处理是：保留已记录的 LLM 调用并原样重放（Stage I 的回答不重新生成），轨迹从头重建，已完成的拟合从缓存读取。因此第 1 次拟合的结果（包括那次超时）不变；该次超时的记录形态与以往的超时相同，没有证据表明它是文件系统故障造成的，不重跑。被中断的两个拟合没有留下结果文件，会重新估计；它们留下的锁已超过时限，评估器会按既定规则清除。第 1 次重复已完成，会被跳过。
  4. **这不是调参**：没有看过任何改提示词后的结果再决定续跑（除本条第 2 点列出的两次第 1 拟合的状态，是读错误原因时看到的）；续跑只是把作者已确认的 10 次里没跑完的 2 次跑完。预计再花不到 0.3 美元（后续 Stage III 调用），OpenRouter 余额 21.13 美元。若续跑再次因文件系统出错中断，就再续一次；若因其他原因失败，停下来报告。
- 2026-11-18 11:48 PST **实验 B 的分析脚本：11-17 11:44 那条里没有写细的几处，现在定下来（写在脚本第一次对数据运行之前）。** 续跑作业 **14347079** 已于 11:45 提交（只含 `college_msg`，在排队）。脚本是 `code/report_promptfix.py`，输出 `analysis/report_promptfix.md`；等 `college_msg` 的 3 次齐了再运行，只运行一次。
  1. **(a) 行为**："分类属性的主效应项"指 `nodefactor`、`nodeifactor`、`nodeofactor` 三个族；"拟合过"指轨迹前 7 次拟合里有一次的设定含这样的项，不论该次拟合的结果。"含属性项的拟合"指设定里有任何带属性名的项。冻结版的参照用同一段代码从 `carc_results/main` 的第 1–3 次运行算出（应重现 Caltech 0/21、Twitch 1/21）。判定照 11:44：Caltech 和 Twitch 各至少 2/3 的运行 → 支持；只有一个网络 → 部分支持；都没有 → 不支持。
  2. **(b) 结果**：每个网络里，改后版本 3 次、冻结版 3 次、random、TPE 的全部运行的报告模型（7 次拟合）放在一起按 6c 顺序排名（`report.py` 的 `ranks`，S_eval-L，未改）。"好于"指平均名次严格更小，相等不算。5 个网络里至少 3 个更好才写"改善"。缺 S_eval-L 记录或运行不齐时不下结论。
  3. **评估**：四个已齐的网络和 `college_msg` 第 1 次运行，`reeval_long.py --dry-run` 显示待评估模型数为 0，即它们报告的模型此前都已按 S_eval-L 评估过，不需要新的评估作业。`college_msg` 续跑结束后再查一次，有新模型就用 `carc/reeval_long_add.sbatch` 评估（`TAGS=promptfix`、`SUFFIX=promptfix`）。
  4. **如实记录：定这些细节时我已经看到的信息**。(i) 作业日志里每次运行结尾的一行：同一网络的 3 次运行搜索时的 best_q 相同（Caltech 21354、Email-Eu 57686、Bitcoin 3343.76、Twitch 28362）；(ii) 第 3 点的"待评估数为 0"；(iii) 排查文件系统故障时看了 Twitch 3 次和 College 第 1 次运行每次拟合的状态和缓存时间（没有看设定里的项，没有看 BIC 或 GOF）。这三点合起来提示报告模型多半与已有的模型相同（很可能仍是只含 `edges` 的模型），即 (b) 多半不成立。(a) 所需的信息（拟合了哪些项）我没有看过，除了两次中断运行的第 1 个候选（`college_msg`，没有分类属性）。第 1、2 点的定义只是把 11:44 的规则写成可执行的形式，没有因为上述信息而取对改后版本有利或不利的写法。
- 2026-11-18 16:37 PST **实验 B（改提示词验证）的结果：行为"部分支持"，结果"没有改善"。** 报告 `analysis/report_promptfix.md`（`code/report_promptfix.py`，只运行了这一次）。
  1. **续跑**：作业 14347079 在 16:35 结束（4 小时 45 分），`college_msg` 第 2、3 次各跑满 7 次拟合，状态 OK；Stage I 的回答是重放的，没有重新生成。两个运行目录里的 `error.txt` 是上午故障时留下的（时间 08:10、10:25，早于 `summary.json`），保留不删。15 次运行齐全，66 次调用，没有无法解析的回答和调用错误。**实验 B 总花费 2.118 美元**（预计 2–3，上限 5）。全部报告模型此前都有 S_eval-L 记录（两组种子的 dry run 待评估数为 0），没有提交新的评估作业。
  2. **(a) 行为**（至少拟合过一个分类属性主效应项的运行数）：Caltech 改后 1/3（冻结版 0/3），Twitch 改后 2/3（冻结版 1/3）。按事先的规则（两个网络各至少 2/3）只有 Twitch 达到，记"部分支持"。含这类项的拟合：Caltech 1/21（冻结版 0/21），Twitch 6/21（冻结版 1/21）；冻结版的两个数与 11:44 写下的参照一致。这 7 次拟合没有一次得到可用模型（不收敛 3、密度检查不过 3、超时 1），没有一次运行的报告模型含这类项。含任何属性项的拟合在 5 个网络上都变多了（Caltech 16/21 对 9/21，Twitch 10/21 对 9/21，Email-Eu 9/21 对 6/21，College 9/21 对 8/21，Bitcoin 6/21 对 3/21）。
  3. **(b) 结果**：5 个网络上改后版本的平均名次好于冻结版的有 2 个（Email-Eu、College），相等 3 个，更差 0 个；不到 3 个，按规则写"没有改善"。任何方法在任何大网络上都没有合格模型，名次只是在不合格模型之间按 max|z| 排。两个"更好"的来历：Email-Eu 上改后 3 次报告的都是 `edges + odegree(0)`（max|z| 63710，冻结版是 `edges` 或 `edges + isolates`，max|z| 约 43 万）；College 上改后 3 次都是 `edges`，名次更好只是因为冻结版有一次报告的模型在 S_eval-L 的第一组种子下不收敛、记为不可用。其余 12 次改后运行里，Caltech、Bitcoin、Twitch 报告的全部是只含 `edges` 的模型，与冻结版相同。
  4. **怎么写（按 11:44 的规则）**："盲点来自提示词"部分支持：改提示词后 Forge 更常去试属性项和分类属性主效应，但在 Caltech 上仍只有 1/3 的运行试过；结果没有改善，试过的这些模型在大网络上同样估不出来。这与 02:50 那条大网络诊断的结论一致：大网络上的局限首先是估计问题，不只是提议问题。这不是在新数据上的检验（诊断就来自这 5 个网络），每个网络 3 次，不进主表，提示词不再调。
- 2026-11-18 16:37 PST **LLM 调用记录已打包（供 Zenodo，与代码一起存档）。** `python3 code/pack_llm_logs.py`，在最后一批结果（实验 B）拷回之后运行。`zenodo/forge_llm_calls_reported.tar.gz`：902 次运行、8,189 次调用、99.43 美元（`runs/` 和 `carc_results/`）；`zenodo/forge_llm_calls_superseded.tar.gz`：240 次运行、2,980 次调用、29.20 美元（`archive/`，不用于任何报告的数字）；清单 `zenodo/llm_calls_manifest.csv`，说明 `zenodo/LLM_LOGS_README.md`。打包前的扫描没有在任何调用文件里发现 API key、认证头、用户名或本机路径。注意：压缩包只含 `llm_calls/`；运行目录里的 `error.txt`（如 `carc_results/promptfix/college_msg/forge3/rep{2,3}/`）含集群路径和账户名，若要把整个 `carc_results/` 放上 Zenodo，需先处理。
- 2026-11-24 19:45 PST **补做 Stage IV（拟合后解读）的评估：事后追加，在任何 Stage IV 调用之前写下。** 起因：作者当天指出这一版没有做前几代论文都有的解读实验（WSDM 版：5 个语言模型解读同样 6 个已拟合模型，评机制标签、效应方向、项的引用）。此前 ANS 稿把 Stage IV 降为正文一段、不做评估。作者决定补做，并要求先试 5 次、报告实际费用、确认后再跑完。本实验不改变任何已选模型、系数或 GOF 结果；冻结的 Forge（7c，Stage I v1、Stage III v3）及其文件不动，Stage IV 不属于冻结的搜索流程。protocol id 不变。
  1. **解读对象（固定规则，不挑选）**：17 个测试网络（第一批 10 个加第二批 7 个）上，Forge 每次运行在 12 次拟合后报告的模型（与主表同一个模型，`analyze.reported`）；只取在 S_eval-L 下可用的；同一网络上相同的模型只算一个；只含 `edges` 的模型没有可解读的项，不计入。按现有记录共 52 个模型、16 个网络（`faux_magnolia` 在 12 次拟合时没有可用模型；`manufacturing_emails` 有一个只含 `edges` 的模型被排除）。开发网络和大网络不做：旧版 Stage IV 提示词就是在其中的大网络上写出来的，大网络上 Forge 报告的又几乎都是只含 `edges` 的模型。
  2. **语言模型**：`openai/gpt-5.4`（主实验所用）和 `anthropic/claude-sonnet-5.5`（稳健性实验所用），都经 `code/llm.py`，设置与主实验相同（temperature 0、JSON 输出、固定种子 = `seed_base` + 400000 + 模型序号）。传输失败按 `llm.py` 重试；已返回的回答不重抽，无法解析的回答记为失败并计入分母。
  3. **提示词**：沿用旧版评估提示词（`experiments/stage2_stage3_sa_forge_20260820/code/run_stage4_gof_primary_backend_evaluation.py` 的 `build_prompt`），只做这一版必须的改动：(i) 标签由 4 个扩为 7 个以覆盖 p3 的 term library：`reciprocity`（mutual）、`closure`（gwesp、dgwesp、ttriple、ctriple）、`two_path`（gwdsp、twopath）、`homophily`（nodematch、nodemix、absdiff）、`actor_attribute`（nodefactor、nodeifactor、nodeofactor、nodecov、nodeicov、nodeocov）、`degree`（gwdegree、gwidegree、gwodegree、degree、idegree、odegree、isolates）、`dyadic_covariate`（edgecov）。前六类就是 2026-11-15 为 RQ4 定下的 level 2 分组（`code/rq4_overlap.py` 的 `CLASS`），只把 nodeicov、nodeocov 并入属性主效应，并为 edgecov 新增一类。(ii) 估计器和 GOF 两行改为本协议的量：是否合格、GOF 的 max|z|。(iii) 每个非 `edges` 的项在 `term_interpretations` 里各给一条，并加一句话的文字解读（旧版这里没有文字）。提示词写定后不再改；系数给第一组种子（s1）的估计值，不给标准误，与旧版一致。
  4. **评分（在看到任何回答之前固定，`code/report_stage4.py`）**：参照答案只由所给的项和系数机械地得出。(a) 机制标签：每个模型上，回答的标签集合对参照集合的 precision、recall、F1，对模型取平均（同旧版）。(b) 方向：系数的符号，一个项的全部系数为正记 increase、全为负记 decrease、有正有负记 mixed；按项计分，分母是全部非 `edges` 的项，回答里用原样的项字符串给出且方向一致才算对；另按旧版在机制层面再算一次。(c) 项的引用：`mechanisms[].terms` 里的字符串与所给项完全一致的比例（同旧版），以及 `term_interpretations` 覆盖了多少非 `edges` 的项、有没有所给之外的项。(d) 项层面的标签是否等于参照标签。不调提示词，不因结果增删模型或网络，结果无论好坏都报告。
  5. **能说什么、不能说什么**：这个评估只检查解读是否忠实于已拟合的模型（项、标签、符号），不检查解读对使用者是否有用；WSDM 审稿人指出的正是这一点，专家评估仍然没有做。方向按系数符号计，gwdegree 一类项的符号与实质含义的关系不在评分之内。论文里 Stage IV 仍不列为贡献。
  6. **费用**：按旧实验的单价预计全部 104 次调用约 1–1.5 美元；试跑 5 次（前 3 个网络各自第一个模型用 GPT-5.4，前 2 个网络各自第一个模型用 Sonnet 5.5）预计不到 0.1 美元；上限 3 美元（`FORGE_LLM_BUDGET_USD`，台账 `logs/stage4_ledger_2026-11-24.txt`）。在笔记本上运行（只有语言模型调用，没有拟合）。调用记录在 `runs/ans-p5/stage4/<网络>/<gpt54|sonnet55>/rep<k>/llm_calls/0_stage4.json`（k 是最先报告该模型的那次运行的编号），格式与其他调用相同，跑完后重新运行 `code/pack_llm_logs.py`。
- 2026-11-24 19:42 PST **Stage IV 试跑 5 次完成，等作者确认后再跑其余 99 次。** 脚本 `code/run_stage4.py`（`--trial`）和 `code/report_stage4.py`，评分规则在调用前写定（上一条第 4 点），评分脚本先用人工构造的全对、部分错、空回答各一例自测过。空跑确认 52 个模型、16 个网络、239 个非 `edges` 的项，项与系数全部一一对应。试跑前 OpenRouter 余额 21.02 美元。5 次调用全部返回并可解析，没有丢弃参数，返回的模型与请求一致；实际费用 0.0543 美元（GPT-5.4 三次 0.0293，Sonnet 5.5 两次 0.0250）。按这个单价，其余 99 次约 1.1 美元，全部 104 次约 1.16 美元，在预计的 1–1.5 之内。试跑的 5 个回答在全部指标上都对（GPT-5.4 15/15 个项，Sonnet 5.5 11/11 个项）；只有 5 个，不作任何结论，这 5 次调用计入正式结果、不重跑。
- 2026-11-24 19:50 PST **Stage IV 评估跑完：104 次调用齐全，共 1.159 美元。** 作者确认后运行 `code/run_stage4.py --all`（日志 `logs/stage4_run_2026-11-24.log`），试跑的 5 次是重放的，没有重跑。104 次全部返回并可解析，没有传输失败。`code/report_stage4.py` 运行一次，写出 `analysis/report_stage4.md` 和 `analysis/stage4_scores.csv`。
  1. **按事先固定的评分**（52 个模型、239 个非 `edges` 的项）：机制标签两个模型都是 precision = recall = F1 = 1.000。GPT-5.4：项的引用 239/239，按项的方向 236/239（98.7%），按机制的方向 177/184（96.2%）。Sonnet 5.5：项的引用 218/239（91.2%，9 个模型里有 21 个项用了系数名而不是所给的项字符串），按项的方向 216/239（90.4%），按机制的方向 178/184（96.7%）。没有任何一个系数在两组种子之间变号。
  2. **错误的来历**（`analysis/report_stage4_reading.md`，不属于事先固定的评分）：项原样返回而方向记错的 5 处全部是系数为负的 `absdiff`，句子里符号读对了，`direction` 字段填的是同质性效应的方向而不是系数的方向；提示词没有对这种情况定义"方向"。按规则仍记为错，评分不改。机制层面的 13 处错误里 8 处同源，5 处是同时含 `gwodegree` 和 `odegree(0)` 的模型，两个系数都为正而回答写 mixed。
  3. **评分没有反映的问题**（我逐句读的结果，不是评分者研究，用进论文前需作者核对；58 句全文在 `analysis/stage4_gwdegree_sentences.csv`）：几何加权度数项（29 个）的文字解读不可靠。GPT-5.4 有 22/29 句把正系数读成"连边更集中"、负系数读成"更不集中"，与固定 decay 时通常的读法相反（正系数对应度数分布更均匀，负系数对应集中；Hunter 2007、Levy 2016）；其余 7 句只说"与度数有关"。Sonnet 5.5 多数句子表示难以单独解读，1 句给出通常的读法。系数符号本身都报对了，所以第 1 点的分数看不出这个问题。同质性、互惠、属性主效应、二元协变量这些项的句子我读到的都正确、易懂。
  4. **能写的结论**：给定已拟合模型的项和系数，两个语言模型都保留了项、机制标签和系数符号（GPT-5.4 几乎没有例外，Sonnet 5.5 有时用系数名代替项）。不能写"解读可作为可靠的文字说明"：度数项上不成立。专家或用户评估没有做。按 19:45 那条的规定，提示词不调。
  5. LLM 调用记录已重新打包：`zenodo/forge_llm_calls_reported.tar.gz` 现为 1,006 次运行、8,293 次调用、100.59 美元（比 11 月 18 日多 104 次调用、1.16 美元）；`code/pack_llm_logs.py` 里说明文字加了一句 `stage4` 的路径含义。
- 2026-11-24 20:00 PST **Stage IV v2：提示词加两条固定规定后，在同样 52 个模型上用同样两个语言模型重跑。作者看过 v1 结果后的决定，事后改动，在任何 v2 调用之前写下。** 起因：`analysis/report_stage4_reading.md` 第 3 节发现几何加权度数项的句子把系数符号的含义读反或不给读法（上一条第 3 点），第 1 节发现 `direction` 字段在负的 `absdiff` 上被填成效应方向。作者的指示（当晚，原话四点）：(1) 提示词加一条固定读法：gwdegree、gwidegree、gwodegree 的正系数表示度数分布更均匀（连接更倾向于度数低的节点），负系数表示更集中（Hunter 2007；Levy 2016），同时把 direction 定义为系数的符号；(2) 记为 Stage IV v2，写定后不再改提示词；(3) 同样 52 个模型、两个语言模型重跑，评分规则不变，另把全部度数项的句子导出成表，由作者逐句判读法对错；(4) v1 的结果保留，报告里 v1 和 v2 并列。这推翻了 19:45 那条里"提示词写定后不再改"的规定，是作者的决定。
  1. **v2 提示词 = v1 提示词原文，在"Return exactly:"之前插入下面这一段，其余一字不改**（`code/run_stage4.py` 的 `V2_RULES`）：
     ```
     Definitions fixed for this version:
     - Direction always means the sign of the coefficient, not the direction of the substantive effect: increase = positive, decrease = negative, mixed = coefficients of both signs (within one term, or across the terms cited for one mechanism), unclear = the sign cannot be determined.
     - Fixed reading of gwdegree, gwidegree and gwodegree (decay fixed): a positive coefficient means a more even degree distribution (ties tend to go to actors with low degree); a negative coefficient means a more concentrated degree distribution (ties tend to go to actors that already have high degree) (Hunter 2007; Levy 2016). Use this reading in the sentence for such a term; gwidegree refers to incoming ties, gwodegree to outgoing ties.
     ```
     最后半句（gwidegree 指入度、gwodegree 指出度）是我按项的定义补的，不在作者的原话里；其余是作者原话的英译。写定后不再改。
  2. **其余全部不变**：同样 52 个模型（规则同 19:45 第 1 点）、同样两个语言模型、同样的设置和种子、同样的评分（19:45 第 4 点，`code/report_stage4.py` 的 `score` 不动）。v1 的 104 次调用和 v1 的报告原样保留（`runs/ans-p5/stage4/`；v1 报告另存 `analysis/report_stage4_v1.md`）；v2 的调用在 `runs/ans-p5/stage4v2/<网络>/<gpt54|sonnet55>/rep<k>/llm_calls/0_stage4v2.json`。`analysis/report_stage4.md` 改为 v1、v2 并列。
  3. **度数项读法的对错不由脚本、也不由我判定**：v2 全部度数项的句子导出为 `analysis/stage4v2_gwdegree_sentences.csv`（网络、项、估计值、句子，另有语言模型、模型编号和一列留给作者填判定），由作者逐句判。在作者判完之前，不对 v2 的度数项读法下结论。
  4. **如实记录的限制**：v2 的两条规定是看了 v1 在这 52 个模型上的回答之后写的，又在同样 52 个模型上检验，所以 v2 相对 v1 的改善只说明"加了这两条规定后回答是否照做"，不是在新模型上的验证。方向一项在 v2 里由提示词直接定义为系数符号，这一项的分数因此更接近"是否照抄符号"，论文里要这样说明。读法本身（正系数 = 更均匀）是作者给定的，不是语言模型得出的。
  5. **费用**：v1 实际 1.159 美元；v2 提示词每次多约 150 个 token，预计 1.2–1.3 美元，上限 3 美元（台账 `logs/stage4v2_ledger_2026-11-24.txt`），运行前余额 19.87 美元。先跑同样的 5 次作为检查（单次费用超过 v1 的 1.5 倍、或有回答无法解析就停下来问作者），否则接着跑完：作者这次已明确要求全部重跑，费用与刚跑完的 v1 相同量级，所以检查通过后不再另等确认。
- 2026-11-24 20:01 PST **Stage IV v2 跑完：104 次调用齐全，共 1.179 美元（v1 为 1.159）。** 先跑的 5 次检查通过（0.0578 美元，是 v1 同样 5 次的 1.06 倍，全部可解析），随后跑完其余 99 次（日志 `logs/stage4v2_run_2026-11-24.log`）。104 次全部返回并可解析，没有传输失败。v2 提示词与 20:00 那条写下的文本一致，运行前核对过 v1 提示词与已存的 104 次 v1 调用逐字相同。`code/report_stage4.py` 改为 v1、v2 并列（`score` 函数未动），重新生成 `analysis/report_stage4.md` 和 `analysis/stage4_scores.csv`（加了 version 一列）；v1 的 104 行分数与第一次评分逐项相同。
  1. **评分（规则不变，52 个模型、239 个项）**：机制标签四行都是 1.000。GPT-5.4：按项的方向 v1 236/239 → v2 239/239；按机制的方向 177/184 → 182/184；项的引用两版都全部一致。Sonnet 5.5：按项的方向 216/239 → 227/239（95.0%）；按机制的方向 178/184 → 184/184；用系数名代替项字符串的由 21 个项（9 个模型）降到 12 个项（6 个模型，其中 8 个项在 `mcfarland_c508`），项原样返回时方向没有错。v2 余下的错：GPT-5.4 机制层面 2 处（一个 `closure`、一个同时含 `gwodegree` 和 `odegree(0)` 的 `degree`，系数同号而回答写 mixed），项的标签 1 处（`faux_desert` 上一个 `gwdsp` 同时标了 closure 和 two_path）。
  2. **度数项的句子**：v2 全部 58 句（29 个项 × 2 个语言模型）导出到 `analysis/stage4v2_gwdegree_sentences.csv`，列为网络、项、估计值、句子、语言模型、模型编号、运行编号、direction 字段，以及留给作者填的判定列。没有缺句。只做了关键词清点、不是判读：58 句都出现了规定读法的用词（正系数 "even"，负系数 "more concentrated"），v1 里同样的清点是 GPT-5.4 多数相反。读法对错由作者逐句判，判完之前不下结论。
  3. **怎么理解 v1 与 v2 的差别**（同 20:00 第 4 点）：两条规定是看了 v1 在这 52 个模型上的回答后写的，又在同样的模型上检验；v2 的改善说明语言模型照着规定写了，不说明它自己能得出正确读法。方向一项在 v2 里由提示词定义为系数符号。
  4. LLM 调用记录已重新打包（含 v1、v2）。Stage IV 的提示词到此为止，不再改。
- 2026-11-24 21:55 PST **Stage IV v3（最终版）：两层输出、属性编码输入、按项类型的标准读法表。作者的决定，事后改动；读法表和评分规则在任何 v3 调用之前写下。Stages I–III 不重跑，不改变任何已选模型、系数或 GOF 结果。** 作者当晚的指示（原话六点）：(1) 输出分两层，(a) 逐项技术解读供研究者对照系数核查，(b) 一段面向懂研究背景但不熟悉 ERGM 的读者的白话总结，不出现项名和统计术语；(2) 从根上修读法：输入给出每个属性的编码，提示词加一张按项类型的标准读法表，读法表先写好记进 PROTOCOL 再开始调用；(3) 先只在开发网络的 Forge 模型上写和调，然后冻结，冻结后 (i) 重评 52 个测试模型并标为迭代后的评价，(ii) 在五个对比方法于测试网络上报告的模型上做独立验证；(4) 评分在调用前写定；(5) 把读 v1、v2 发现的错误整理进报告，v1、v2、v3 并列；(6) 先跑 5 次报告费用，确认后再跑完。这推翻了上一条"Stage IV 的提示词到此为止"的说法，是作者的决定。
  1. **起因（v1、v2 读后发现的读法错误，除度数项外新增两类）**：(a) `mutual`：标准读法是条件概率（j 已指向 i 时 i 指向 j 更可能），不少句子写成"互惠的连边比预期多"。我按关键词粗略清点（不是判读）：每个语言模型每版 29 句里，写成数量或倾向的，v1 为 GPT-5.4 2 句、Sonnet 5.5 13 句，v2 为 8 句、14 句。(b) 二元属性上默认形式的 `nodematch`：统计量把"两人同为 1"和"两人同为 0"都算匹配，而句子只说前者。52 个测试模型里这样的项每个语言模型每版 33 个，其中 `swiss_coauthor` 13 个（如 `city_zurich`：0 有 104 人、1 有 52 人），我抽看的 Swiss 句子全部读成"同在苏黎世的两人更可能合作"。(c) v1 的度数项和 `absdiff` 方向字段，见前几条。完整的错误清单进最终报告。
  2. **读法表**（`code/run_stage4_v3.py` 的 `READING_TABLE`，原文如下，放进提示词；方括号里是读法代码）。依据：ergm 4.9.0 的项文档（当晚在本机逐项核对了 mutual、nodematch、nodefactor、nodecov、nodemix、absdiff、twopath、ctriple、gwdsp 的定义和 dgwesp 的五种 shared partner 类型）；度数项的读法是作者给定的（Hunter 2007；Levy 2016）。作者列的九类之外，我补了库里其余的项：`nodemix`、`edgecov`、`twopath`、`ttriple`/`ctriple`、入/出方向的变体、`degree(k)` 一类。
     ```
     Standard readings by type of term. Every reading is conditional: it compares two otherwise identical situations, with the rest of the network and the other terms held fixed. "More likely" always refers to a tie between the actors concerned. Use the row that matches the term and its sign, and put the code in [brackets] into "reading".

     mutual (directed networks)
       Counts pairs with a tie in both directions.
       Positive: a tie from i to j is more likely when j already has a tie to i [reverse_tie_raises]. Negative: less likely [reverse_tie_lowers].
       This is a statement about the chance of one tie given the opposite tie. It is not a statement about how many reciprocated pairs the network has.

     nodematch("A"), default form (one coefficient)
       Counts ties between two actors with the same value of A, whatever that value is.
       Positive: a tie is more likely between two actors with the same value of A than between two actors with different values. Negative: less likely.
       A has more than two categories: [same_category_raises] / [same_category_lowers].
       A has exactly two categories (for example 0 and 1): pairs in which both actors have the first value and pairs in which both have the second value count equally as matches. The coefficient is not about the category coded 1 alone; say that both kinds of matching pair are covered [same_value_both_categories_raises] / [same_value_both_categories_lowers].

     nodematch("A", diff=TRUE) (one coefficient per category)
       Each coefficient counts ties between two actors who are both in that category.
       Positive: a tie between two actors of that category is more likely than a tie between actors of different categories. Negative: less likely. Name the categories.
       All positive [within_category_raises]; all negative [within_category_lowers]; both signs [within_category_mixed].

     nodemix("A") (one coefficient per pairing of categories, except the reference pairing)
       Positive: ties in that pairing are more likely than ties in the reference pairing. Negative: less likely. Name the pairings and the reference.
       All positive [pairing_raises]; all negative [pairing_lowers]; both signs [pairing_mixed].

     nodefactor("A"), nodeifactor("A"), nodeofactor("A") (one coefficient per category, except the reference category)
       Counts how often an actor of that category is at an end of a tie (nodeifactor: receives a tie; nodeofactor: sends a tie).
       Positive: actors of that category have more ties (nodeifactor: receive more; nodeofactor: send more) than actors of the reference category. Negative: fewer. It says nothing about whom they are tied to. Name the categories and the reference.
       nodefactor [category_more_ties] / [category_fewer_ties] / [category_mixed]; nodeifactor [category_receives_more] / [category_receives_fewer] / [category_receives_mixed]; nodeofactor [category_sends_more] / [category_sends_fewer] / [category_sends_mixed].

     nodecov("A"), nodeicov("A"), nodeocov("A") (numeric attribute)
       Counts the sum of A over the two ends of each tie (nodeicov: the receiver's value; nodeocov: the sender's value).
       Positive: actors with higher A have more ties (nodeicov: receive more; nodeocov: send more). Negative: fewer.
       nodecov [higher_value_more_ties] / [higher_value_fewer_ties]; nodeicov [higher_value_receives_more] / [higher_value_receives_fewer]; nodeocov [higher_value_sends_more] / [higher_value_sends_fewer].

     absdiff("A") (numeric attribute)
       Counts the absolute difference in A between the two ends of each tie.
       Negative: a tie is less likely the more the two actors differ in A, that is, actors with similar values are more likely to be tied [larger_difference_lowers]. Positive: a tie is more likely the more they differ [larger_difference_raises].

     edgecov("R") (another relation or pair-level measure R)
       Positive: a tie is more likely for a pair that has R, or a higher value of R [pair_measure_raises]. Negative: less likely [pair_measure_lowers].

     gwesp(...) and dgwesp(..., type=...) (decay fixed)
       Counts, for each tie, the partners its two ends have in common, each additional shared partner counting less.
       Positive: a tie is more likely between two actors who have partners in common [shared_partners_raise_tie]. Negative: less likely [shared_partners_lower_tie].
       In a directed network the shared partner k of a tie from i to j is, for gwesp or type "OTP": i->k->j; type "ITP": j->k->i; type "OSP": i->k and j->k; type "ISP": k->i and k->j. Say which one applies.

     gwdsp(...) (decay fixed)
       Counts, for each pair of actors, tied or not, the partners they have in common (directed: k with i->k->j).
       Positive: pairs tend to have partners in common whether or not they are tied to each other [pairs_share_more_partners]. Negative: pairs tend to have fewer partners in common [pairs_share_fewer_partners]. A negative value next to a positive gwesp or dgwesp means that shared partners are found mainly between actors who are themselves tied.

     twopath
       Counts paths of two steps (i-k-j; directed: i->k->j).
       Positive: more two-step paths [more_two_step_paths]. Negative: fewer [fewer_two_step_paths].

     ttriple, ctriple (directed networks)
       ttriple counts i->j, j->k, i->k. ctriple counts i->j, j->k, k->i.
       Positive: more such triples. Negative: fewer. ttriple [more_transitive_triples] / [fewer_transitive_triples]; ctriple [more_cyclic_triples] / [fewer_cyclic_triples].

     gwdegree(...), gwidegree(...), gwodegree(...) (decay fixed)
       Positive: ties are spread more evenly over actors; an additional tie is more likely to go to an actor with few ties than to one with many. Negative: ties are more concentrated on actors that already have many (Hunter 2007; Levy 2016). gwidegree is about ties received, gwodegree about ties sent.
       gwdegree [ties_more_even] / [ties_more_concentrated]; gwidegree [received_more_even] / [received_more_concentrated]; gwodegree [sent_more_even] / [sent_more_concentrated].

     isolates; degree(k), idegree(k), odegree(k)
       isolates counts actors with no tie at all; degree(k) actors with exactly k ties; idegree(k) actors who receive exactly k; odegree(k) actors who send exactly k.
       Positive: more such actors than the other terms alone would give. Negative: fewer.
       isolates [more_isolated_actors] / [fewer_isolated_actors]; degree, idegree, odegree [more_actors_with_k] / [fewer_actors_with_k] / [actors_with_k_mixed].
     ```
  3. **输入的改动**：(i) 每个项后面直接列出它的系数（v1、v2 是项和系数分两个列表，Sonnet 因此常用系数名代替项）；(ii) 多类别的项注明哪些类别有系数、参照类别是哪个（由属性编码和系数名机械得出）；(iii) 列出模型用到的每个属性的编码：类别数、是否只有两类、各类别人数，数值属性给最小值、中位数、最大值，二元关系协变量给说明和成对数。编码取自 `data/contexts/<网络>.json`（Stage I 用的同一份）。全部 373 个模型的提示词已在不调用的情况下构造成功，没有缺编码或找不到参照类别的情况。
  4. **输出**：`mechanisms` 和 `term_interpretations`（项、标签、方向 = 系数符号、`reading` 读法代码、一到两句技术解读）为第 (a) 层；`plain_summary`（80–160 词，一段）为第 (b) 层；`fit_caution`（模型不合格时一句白话提醒，且必须原样作为白话总结的最后一句；合格时为空）；`limitations`。白话总结里禁用的词写在提示词里：ERGM, exponential random graph, GOF, goodness of fit, closure, homophily, coefficient, estimate, parameter, statistic, statistical, significant, odds, log-odds, conditional, dyad, triad, transitive, degree, geometrically weighted, two-path, isolates, decay, covariate, term, node, edge, vertex, and every term name (nodematch, gwesp and so on)。
  5. **三组模型（规则同 19:45 第 1 点：12 次拟合后报告、S_eval-L 下可用、同一网络上相同模型只算一个、不含只有 `edges` 的）**：开发集 = 4 个开发网络上 Forge 报告的 10 个模型（37 个项）；测试集 = v1、v2 的同样 52 个模型（239 个项），**标为迭代后的评价**，因为 v2 的规定和 v3 的读法表都是看了这些模型上的回答后写的；独立验证集 = 17 个测试网络上五个对比方法（stepwise、hill-climb from null、random local search、random、TPE）报告的模型，去掉与 Forge 那 52 个相同的，共 311 个模型、1,004 个项、81 个合格，这些模型从未被 Stage IV 解读过。语言模型仍是 GPT-5.4 和 Sonnet 5.5，设置同前。
  6. **写、调、冻结的规则**：提示词只在开发集上调（`--set dev`，每改一次提示词换一个迭代编号 i1、i2、…，调用存 `runs/ans-p5/stage4v3dev_<迭代>/`，每次改了什么、为什么，记一条变更记录）。脚本里 `FROZEN` 为假时拒绝运行测试集和验证集。冻结时记一条变更记录并把 `FROZEN` 置真，此后提示词、读法表、评分都不再改。调的过程中可以改的是提示词的措辞和读法表的表述；评分规则（第 7 点）不改。**需要作者知道的限制**：开发集的 10 个 Forge 模型里没有 `nodematch`（任何形式）、`nodefactor`、`nodemix`、`gwdegree`、`gwidegree`、`odegree`、`nodeicov`、`ttriple`、`ctriple`，也就是说这次要修的二元 `nodematch` 读法在开发集上无从检验。开发网络上五个对比方法报告的 66 个模型覆盖了这些项（`nodematch` 2 个、`nodematch diff=TRUE` 9 个、`nodeifactor`/`nodeofactor` 各 7 个、`gwidegree` 7 个、`gwdegree` 4 个等）。是否把它们也用于调提示词由作者定；在作者说之前只用 Forge 的 10 个。
  7. **评分（在任何 v3 调用之前固定，`code/report_stage4_v3.py`）**。原有三项照旧，直接调用未改动的 `report_stage4.score`：(a) 机制标签的 precision、recall、F1；(b) 项的引用和覆盖；(c) 方向（系数符号），按项和按机制。新增：(d) **读法**：项以原样字符串返回且 `reading` 等于按读法表由项的类型、类别数和符号机械得出的代码才算对，分母是全部非 `edges` 的项。这一项检查的是"选对了读法表的哪一行、哪个符号"，句子本身对不对由 (h) 的人工判读决定。(e) **因果或模型以外的说法**：对第 (a) 层的句子和白话总结（不含 `limitations`）做固定的关键词筛查：因果用词（caus…、leads to、led to、drives、driven by、results in、influenc…、impact…、effect of、explains why）、显著性用词（significan…、p-value、p < / p =），前面 40 个字符内有否定词（not、no、never、without、cannot、rather than）的不计；以及出现了该网络有、但模型的项没有用到的属性名。报告有命中的回答数，并把每处命中列出供人工核对。(f) **不合格的说明**：模型不合格时，`fit_caution` 非空且原样出现在白话总结里才算通过；模型合格时 `fit_caution` 为空才算通过。(g) **白话总结里的统计术语**：按上面禁用词的固定正则清点命中，另查是否出现小数；报告无命中的回答数和词数是否在 80–160 之间。(h) **人工判读用表**：全部第 (a) 层句子和全部白话总结导出，附读法表给出的标准读法代码，留"作者"和"同事"两列各自独立填读法对错；这两列的结果不由脚本、也不由我填。无法解析的回答在所有分母里记为错。
  8. **能说什么**：独立验证集上的分数是 v3 在没见过的模型上的表现，可以作为主要证据；测试集 52 个模型上的 v3 分数只能写成迭代后的评价。(d)–(g) 都是机械检查，只说明回答遵守了规定；读法是否正确、白话总结是否真的好懂，要看 (h) 的两位判读者，仍然不是用户研究。
  9. **费用**：v3 的提示词约 1.07 万字符（v1 约 2,300），回答也更长，预计每个模型两个语言模型合计约 0.045 美元：开发集每轮约 0.45 美元，测试集约 2.3 美元，验证集（311 个模型、622 次调用）约 14 美元，合计约 17–18 美元；运行前 OpenRouter 余额 18.69 美元（19.87 减 v2 的 1.18），**余额不够稳妥地跑完全部**。按作者的规定先跑 5 次（开发集迭代 i1：前 3 个开发网络各自第一个模型用 GPT-5.4，前 2 个用 Sonnet 5.5），报告实际费用，等作者确认并决定验证集的规模后再继续。上限：开发集 3 美元、测试集 6 美元、验证集 25 美元（各自的台账在 `logs/`）。
- 2026-11-24 21:57 PST **Stage IV v3 试跑 5 次完成（开发集迭代 i1），等作者确认后再继续。** 脚本 `code/run_stage4_v3.py`、`code/report_stage4_v3.py`；评分函数在调用前写好，并用人工构造的全对、全错、空回答各一例自测过（自测后改了一处：未返回的回答不计入"无因果说法"等项的通过数，与"无法解析记为错"的规定一致）。5 次调用（`glasgow_s50`、`krackhardt`、`florentine` 各自第一个 Forge 模型用 GPT-5.4，前两个用 Sonnet 5.5）全部返回并可解析，没有丢弃参数。**实际费用 0.0876 美元**：GPT-5.4 平均每次 0.0159，Sonnet 5.5 平均每次 0.0200，即每个模型两个语言模型合计约 0.036 美元（事前估 0.045）。据此：开发集每轮（10 个模型）约 0.36 美元，测试集 52 个约 1.9 美元，验证集 311 个约 11.2 美元，按开发集调两轮算合计约 14 美元；余额 18.60 美元。5 个回答在原有三项和读法代码上全对（18 个项），没有因果、显著性或模型外属性的命中，白话总结没有禁用词；`florentine` 的白话总结 68 词，不到 80（模型只有两个项），调提示词时要处理长度规定。只有 5 个回答，不作结论。尚未做的：开发集其余 15 次调用和提示词的调整、冻结、测试集重评、独立验证、人工判读用表、v1–v3 并列的报告和 v1、v2 错误清单。
- 2026-11-24 23:39 PST **Stage IV v3 开发集迭代 i1 跑完并读过；改一轮提示词（迭代 i2），在任何 i2 调用之前记下。作者已确认继续（原话"继续跑完"）；作者没有回答是否把开发网络上对比方法的模型用于调提示词，所以仍只用 Forge 的 10 个模型。**
  1. **i1 的结果（开发集 10 个模型、37 个项、两个语言模型共 20 次调用，0.3646 美元；`runs/ans-p5/stage4v3dev_i1/`，分数存 `analysis/stage4v3_dev_i1_scores.csv`）**：两个语言模型在标签、项的引用、方向（按项 37/37、按机制 30/30）、读法代码（37/37）上全对；因果、显著性、模型外属性的关键词筛查没有命中；3 个不合格模型的说明都通过；白话总结都没有禁用词。词数在 80–160 之间：GPT-5.4 6/10，Sonnet 5.5 10/10。不在范围内的 4 个都是只有两个项的模型（`florentine` 两个、`kapferer` 两个），GPT-5.4 写了 43–68 词。
  2. **读回答时发现的问题（机械评分看不到的）**：(i) 80–160 词的规定对只有两个项的模型太长：GPT-5.4 不凑字数因而"不合规"，Sonnet 5.5 为了凑够 80 词加了规定以外的内容（`kapferer` rep1 的白话总结里写了"Overall, interactions are relatively rare"，这是在解读 `edges`；还写了"The fit check did not show a clear mismatch"，模型合格时不该谈拟合）。(ii) `kapferer` rep2 的 `isolates` 系数是 −4503599627370496（即负无穷：观察到的网络里没有孤立点）。Sonnet 5.5 说明了这是边界估计、只能读符号；GPT-5.4 当作普通的负系数来读。(iii) Sonnet 5.5 在两层里都按系数的大小排项或下"小""轻微"的判断（"small compared with the shared-partner term"，`twopath` 0.046 对 `gwesp` 0.916；"this tendency is slight"，`absdiff("wealth")` 0.020，而 wealth 的取值范围是 3–146）。不同项的统计量单位不同，这种比较不成立；只有同类型、同单位的项（例如两个是/否的成对协变量 `friendship` 和 `reports_to`）才能比。
  3. **i2 对提示词的改动（读法表不动，评分函数不动）**：(a) 白话总结的长度改为"不超过 160 词，每个项一两句即可，项少的模型几句话就够，不要凑字数"；(b) 白话总结不评论关系的总体多少（`edges` 不解读），模型合格时不提拟合；(c) 两层都加一条：不按估计值的大小给项排序，也不据此说强、弱、大、小，例外是同类型同单位的两个项；(d) 加一条边界估计的规定：绝对值大于 1,000,000 的估计值代表正负无穷，表示该项所数的结构在观察到的网络里不存在（负）或处处出现（正），解读里要说明，并且只读符号。
  4. **评分**：按 21:55 第 6 点，评分规则不改，`score_v3` 里"80–160 词"的检查照旧计算并照旧报告。但 i2 起提示词的长度规定不再是 80–160，这一列从此只是记录，不再表示"是否遵守了提示词"；另加一列描述性计数"非空且不超过 160 词"，对应 i2 的规定。这一列是事后加的，在任何测试集或验证集调用之前写下。(c)、(d) 两条新规定没有对应的机械评分，是否遵守留给人工判读。
  5. **限制不变**：开发集里仍没有 `nodematch`、`nodefactor`、`nodemix`、`gwdegree`、`gwidegree` 等项，这些项的读法表表述只能按文档写好后直接用于测试集和验证集。
- 2026-11-24 23:41 PST **Stage IV v3 开发集迭代 i2 跑完并读过；再改一轮（迭代 i3），在任何 i3 调用之前记下。i3 之后不再调，直接冻结，除非 i3 出现无法解析或评分倒退。**
  1. **i2 的结果（20 次调用，0.3498 美元；`runs/ans-p5/stage4v3dev_i2/`，分数存 `analysis/stage4v3_dev_i2_scores.csv`）**：Sonnet 5.5 各项机械评分仍然全对。GPT-5.4 有两处与 i1 不同：(i) 方向按机制 29/30：`krackhardt` rep2 的 `two_path`（`gwdsp` 和 `twopath` 都是负的）答成了 `mixed`，i1 时是对的，提示词里关于 `mixed` 的定义没有变，记为该语言模型的一次错误；(ii) 模型外属性的筛查命中 1 处：`krackhardt` rep1 的白话总结里有"pair-level indicators"，`level` 是该网络里模型没用到的一个属性名。这是关键词筛查的误报，但这个词组本身不是白话。白话总结词数：两个项的模型现在写 37–75 词，没有再凑字数；"不超过 160 词"两个语言模型都是 10/10，旧的"80–160 词"是 5/10 和 6/10（只作记录）。`isolates` 的负无穷估计两个语言模型现在都说明了"观察到的网络里没有孤立点，只读符号"。Sonnet 5.5 不再拿 `twopath` 与 `gwesp` 的大小相比，也不再说"slight"。
  2. **读 i2 时发现的问题**：(i) i2 加的例外（同类型同单位的两个项可以比较大小）使两个语言模型都在白话总结里比较 `friendship` 和 `reports_to`。比较本身成立，但 GPT-5.4 的说法不是白话（"has the larger fitted increase""among these two pair-level indicators"）。(ii) GPT-5.4 在 `krackhardt` rep3 的白话总结里把关系的方向说反了："managers who already send advice to many others"，而这个网络的关系是"向谁寻求建议"，发出关系的人是求教的人（i1 时同一处写的是"seek advice from many others"，是对的）。
  3. **i3 的改动（读法表不动，评分函数不动）**：(a) 大小比较的例外只留在第 (a) 层；白话总结里不作任何关于大小的陈述，只说更可能还是更不可能；(b) 加一句：有向网络里，两层都按研究背景对关系的描述来说谁对谁（谁提名、谁求教、谁发出），不把发出方和接收方说反。
- 2026-11-24 23:43 PST **Stage IV v3 冻结（开发集迭代 i3 的提示词）。此后提示词、读法表、评分都不再改；测试集和验证集的调用从这一条之后才开始。**
  1. **i3 的结果（20 次调用，0.3402 美元；`runs/ans-p5/stage4v3dev_i3/`，分数存 `analysis/stage4v3_dev_i3_scores.csv`）**：两个语言模型在标签（F1 1.000）、项的引用（37/37）、方向（按项 37/37、按机制 30/30）、读法代码（37/37）上全对；因果和显著性筛查无命中；3 个不合格模型的说明都通过，7 个合格模型的 `fit_caution` 都为空；白话总结都没有禁用词，都不超过 160 词（旧的 80–160 词：GPT-5.4 4/10，Sonnet 5.5 6/10，只作记录）。模型外属性的筛查在 GPT-5.4 的 `krackhardt` rep1 上命中 2 处，都是第 (a) 层句子里的"pair-level"（`level` 是该网络里模型没用到的属性名），是关键词筛查的误报；按规定仍然计入命中数（GPT-5.4 9/10），并列在 `analysis/stage4v3_dev_i3_flagged.csv`。
  2. **读 i3 时看到、但不再改的两点**：(i) Sonnet 5.5 在两个白话总结里仍然有大小的说法（`krackhardt` rep2 的"even more so"、rep3 的"especially"，都是 `reports_to` 对 `friendship`），不符合 i3 的规定；(ii) GPT-5.4 的白话总结里仍有"sender -> intermediary -> receiver"这样的写法（`krackhardt` rep1），不是禁用词，但不算白话。这两点没有机械评分，留给人工判读。
  3. **开发集三轮合计** 60 次调用（含试跑的 5 次），1.0546 美元。三轮改了什么见 23:39 和 23:41 两条。开发集只有 10 个模型，而且没有 `nodematch`、`nodefactor`、`nodemix`、`gwdegree`、`gwidegree` 等项：这些项的读法表表述和编码输入在冻结前没有在任何回答上检验过。
  4. **冻结的内容**：`code/run_stage4_v3.py` 里 `ITERATION = "i3"`、`FROZEN = True` 时的 `READING_TABLE`、`build_messages`、`BANNED_WORDS`；`code/report_stage4_v3.py` 的 `score_v3` 和各关键词表。评分函数自 21:55 写定后没有改过计算，只在 23:39 加了一列描述性计数（"不超过 160 词"）。
  5. **接下来**：(i) 测试集 52 个模型（`--set test`，标为迭代后的评价），预计约 1.9 美元，上限 6 美元；(ii) 独立验证集 311 个模型（`--set val`），预计约 11.5 美元，上限 25 美元。超过预计 1.5 倍即停下来问作者。
- 2026-11-24 23:48 PST **Stage IV 测试集 v3 跑完（104 次调用，2.1975 美元，预计 1.9，为 1.16 倍）；独立验证集已开始；三版并列报告里"v1、v2 读出的错误"一节的清点规则，在读任何测试集或验证集的 v3 句子之前写下。**
  1. **测试集 v3 的机械评分（迭代后的评价，`analysis/stage4v3_test_scores.csv`）**：两个语言模型都是 52/52 可解析，标签 F1 1.000，项的引用 239/239，方向按项 239/239、按机制 184/184，读法代码 239/239；不合格说明 25/25，合格模型 `fit_caution` 为空 27/27；白话总结无禁用词 52/52，不超过 160 词 51/52。关键词筛查的命中：GPT-5.4 因果用词 3 个回答（都是 `chemnet` 的 `edgecov("infrep")`，句子里有"influence"；这个协变量本身就叫 influence reputation，是否算因果说法留给人工核对），Sonnet 5.5 模型外属性 1 个回答（`noordin_top` 的白话总结里有"contact"）。命中照规定计数，不因可能是误报而剔除。到这一条为止，我只看过测试集的分数表和命中清单，没有读过测试集的 v3 句子。
  2. **"错误清单"一节怎么数（`code/report_stage4_final.py`）**：作者要求把读 v1、v2 发现的错误整理进报告并三版并列。能精确数的两项直接取回答的字段：负的 `absdiff` 的 `direction` 字段是否为 `decrease`；项是否以系数名返回。另外三类只能按固定的关键词模式清点句子的措辞，模式写在脚本开头：(i) 度数项：正系数的句子有"even/spread/few ties"一类词且没有"concentrat/centraliz/hub"一类词，或负系数的句子有后一类词，记为"用了固定读法的措辞"；反过来记为"相反的措辞"；(ii) `mutual`：沿用 21:55 第 1 点用过的两个模式（条件措辞；数量或倾向措辞）；(iii) 二元属性上默认形式的 `nodematch`：句子是否提到两种匹配（"whatever that value""both categories""neither""both 0"一类词）。**这些都是措辞的计数，不是读法对错的判定**，而且 v3 的读法表就是为了让句子用这些措辞写的，所以 v3 在这几列上高并不独立地说明读对了；读法对错仍由作者和同事两列判读决定。v1 的度数项另有我当时逐句读的结果（GPT-5.4 29 句里 22 句读反），见 `report_stage4_reading.md`，与关键词计数不是一回事，报告里两者都写明。
  3. 同一脚本另外导出 `analysis/stage4_sentences_v1_v2_v3.csv`：52 个测试模型的每个项在三版里的句子并排，加上三版的总结，供作者对照。
- 2026-11-24 23:50 PST **"错误清单"的两个关键词模式在第一次清点后改了一次（事后改动，如实记录）。** 第一次清点（23:48 的模式，测试集）显示两处模式本身不对：(i) 度数项：v2 的句子大多是"more even … rather than concentrating on …"这种对比句，同时含两类词，旧规则把它们记成"两者都不是"（v2 两个语言模型各只有 10/29 被记为用了固定读法的措辞，而 20:00 那条按另一种清点是 58 句全部用了）。改为看哪一类词在句子里先出现。(ii) 二元 `nodematch`："是否提到两种匹配"的模式在 v3 上只命中 14/33 和 16/33；我为此读了测试集里未命中的 v3 句子（这是我第一次读测试集的 v3 句子），它们其实都写了两种匹配，只是措辞是"both … and … both …""corporate-corporate pairs and litigation-litigation pairs""count equally as matches"，旧模式没有覆盖。模式据此放宽。两处修改都只影响这一节的措辞计数；评分函数、读法代码、筛查关键词都没有动。因为第二个模式是看了 v3 的句子后改的，它在 v3 上的计数更不能当作独立证据，报告里写明。`mutual` 的两个模式、`absdiff` 和系数名引用的精确计数没有改。
- 2026-11-24 23:52 PST **更正：上面五条 Stage IV v3 记录（开发集 i2、i3、冻结、测试集跑完和清点规则、关键词模式的修改）的时间。** 我写这五条时没有看时钟，时间是估的（原写 22:20、22:40、22:55、23:10、23:25）；按文件的创建时间，实际是 23:39、23:41、23:43、23:48、23:50，已改正，脚本和报告里引用这些条目的地方一并改了。各条的先后顺序没有问题，有文件时间为证：i1 的调用 23:38 结束，i2 的目录 23:40 建立，i3 的 23:42，冻结时两个脚本的 SHA-256 写入 `logs/stage4v3_frozen_sha256.txt` 是 23:43，测试集的调用 23:43–23:47，验证集 23:47 开始。每条记录都写在它所说的调用之前。因为改了 `code/run_stage4_v3.py` 里冻结注释中的时间（只是注释），该文件的 SHA-256 与 23:43 记下的不同；提示词没有变，`report_stage4_v3.py` 在评分时逐个核对存下的调用与当前提示词是否完全一致。新的 SHA-256 追加在同一个日志文件里。
- 2026-11-24 23:58 PST **Stage IV v3 独立验证集的调用在 531/622 处被中断（OpenRouter 返回 402），随即以更低的并发续跑剩下的 91 次。** 第一轮用 8 个并发：GPT-5.4 的 311 次全部完成，Sonnet 5.5 完成 220 次，台账 10.1426 美元；剩下的 91 次都是 Sonnet 5.5，按调用顺序落在最后 6 个网络上（`vdbunt_students` 2、`chemnet` 20、`swiss_coauthor` 18、`addhealth_c3` 18、`french_blogs` 12、`mcfarland_c508` 21），与回答内容无关。中断时账户余额 5.86 美元（充值 50，已用 44.14），并没有用完；402 的原文是"would exceed your available credits given your current in-flight requests"，即余额减去 8 个在途请求的预留额度不够。没有任何调用以失败计：`llm.py` 遇到 402 直接中止整个运行，不写失败记录。剩下的 91 次预计约 2.1 美元，余额够，所以用 2 个并发续跑（已有的 531 次按存档重放，不重新调用）。验证集合计预计约 12.3 美元，是事前估计 11.5 的 1.07 倍；v3 全部合计约 15.5 美元，是向作者报告的约 14 美元的 1.1 倍，没有超过 1.5 倍的停止线。
- 2026-11-25 00:07 PST **Stage IV v3 全部跑完：独立验证集 622 次调用、12.2250 美元；v3 合计 786 次调用、15.4771 美元（开发集三轮 1.0546、测试集 2.1975、验证集 12.2250），是向作者报告的约 14 美元的 1.11 倍。没有无法解析的回答，没有传输失败。运行后 OpenRouter 余额 3.21 美元。**
  1. **续跑**：剩下的 91 次 Sonnet 5.5 调用用 2 个并发完成（2.08 美元），已有的 531 次按存档重放。验证集的 622 个调用文件与当前提示词逐个核对一致。
  2. **独立验证集的机械评分（311 个模型、1,004 个项；`analysis/stage4v3_val_scores.csv`）**。GPT-5.4：标签 F1 0.999，项的引用 1003/1006，方向按项 993/1004（98.9%）、按机制 749/763（98.2%），读法代码 997/1004（99.3%）；无因果用词 309/311，无显著性说法 311/311，无模型外属性 310/311；不合格说明 230/230，合格模型 `fit_caution` 为空 81/81；白话总结无禁用词 310/311，不超过 160 词 294/311。Sonnet 5.5：标签 F1 1.000，引用 1003/1004，方向按项 1002/1004、按机制 761/763，读法代码 1002/1004（99.8%）；无因果用词 309/311，无显著性说法 311/311，**无模型外属性 290/311（93.2%）**；不合格说明 229/230，合格 81/81；无禁用词 310/311，不超过 160 词 303/311。
  3. **错在哪里（逐项列在报告里）**：项一级的错误全部出在有多个系数的项上（`nodemix`、`nodematch(diff=TRUE)`、`nodeifactor`、`nodeofactor`）或以系数名返回的项上，这些项类型开发集里都没有。GPT-5.4 的 11 处方向错误里，5 处是其中一个系数为负无穷而其余为正（或反过来）时没有答 `mixed`，4 处是 `nodemix` 的系数有正有负却答 `increase`。Sonnet 5.5 有 21 个回答在白话总结末尾加了一句"模型没有用到 grade、race、sex，所以对这些不作说明"之类的话：没有对这些属性下结论，但点了模型外属性的名，提示词是禁止的；开发集的回答里没有出现过，所以冻结前没有处理。`chemnet` 上因果用词的命中都是协变量 influence reputation 的名字。命中一律照计，不因是误报而剔除。
  4. **产出**：`analysis/report_stage4_final.md`（v1、v2、v3 并列；v3 在三组模型上的评分；验证集按项类型和按对比方法的读法代码；命中清单的说明；v1、v2 读出的错误及其在三版里的计数；Swiss 的二元 `nodematch`、`mutual`、度数项各一例三版并排；费用；能说什么不能说什么），由 `code/report_stage4_final.py` 生成。人工判读用表：`analysis/stage4v3_test_sentences_for_judges.csv`（582 行）和 `analysis/stage4v3_val_sentences_for_judges.csv`（2,630 行），"作者""同事"两列是空的，我没有填，也没有对任何一句的读法下对错结论。三版句子并排：`analysis/stage4_sentences_v1_v2_v3.csv`。措辞计数：`analysis/stage4_reading_tallies.csv`。开发集三轮的分数和句子：`analysis/stage4v3_dev_i1|i2|i3_*.csv`。日志已重新打包（`zenodo/`，报告用的运行 9,183 次调用、117.25 美元）。
  5. **能写进论文的说法**：在提示词没有见过的 311 个模型上，两个语言模型保持了项、标签和符号，并按项的类型、类别数和符号选对了读法表的行（99.3% 和 99.8%）；52 个 Forge 模型上的 v3 分数只能写成迭代后的评价。读法是否正确、白话总结是否好懂，机械评分不能说明，要等作者和同事两列判读；没有做用户研究。论文正文没有改。
- 2026-11-26 14:24 PST **补算 PBIC（第 8 节规定"同时报 RMS、Q95、PBIC、term 数"，但所有运行里 `config.json` 的 `compute_pbic` 都是 false，PBIC 一直没有算）。以下规则写在计算之前。**
  1. **定义**：PBIC = −2 × 伪似然的对数（在最大伪似然估计处）+ k × log(dyad 数)，即 `BIC(ergm(net ~ terms, estimate = "MPLE"))`，与 `code/eval_spec.R` 里已有但未启用的那段代码相同；k 是 ergm 自己计入的系数个数（固定在负无穷的系数不计）。它不需要模拟，也不依赖随机种子。
  2. **算哪些模型**：17 个测试网络上，Forge 和五个对比方法各 5 次运行在 7 次、12 次拟合后报告的模型，去重后 588 个（由 `analyze.reported` 和 `report.load_runs` 得到，与主表用的是同一批）。不重新做 MCMC 拟合，不重做 GOF，不调用语言模型；每个模型的"可用""合格"仍取 S_eval-L 的记录。在本机算（R 4.3.1，ergm 4.9.0）。
  3. **报告什么**（事先定下）：(a) 每个网络、每个方法，可用的报告模型的 PBIC 中位数（7 次和 12 次各一张表）；(b) 主表的排序里把 BIC 换成 PBIC（先合格，合格的比 PBIC，其余不变），α = 0.05、0.01、0.10，7 次和 12 次，格式与 `code/sensitivity.py` 的各行相同；(c) 每个网络内，可用的报告模型的 BIC 与 PBIC 的 Spearman 秩相关（只作描述）。
  4. **性质**：PBIC 这个量是第 8 节事先列出的；补算发生在所有结果都已看过之后，(b)、(c) 两种用法是事后定的，论文里只作为稳健性描述，不改变任何方法报告的模型，也不改主表。MPLE 失败或 PBIC 非有限的模型记为缺失并列出个数；(b) 中合格但缺 PBIC 的模型排在有 PBIC 的合格模型之后。
  5. 脚本：`code/pbic_reported.R`（计算）、`code/pbic_report.py`（汇总，写 `analysis/pbic_reported.jsonl` 和 `analysis/pbic_summary.md`）。
- 2026-11-26 14:28 PST **PBIC 补算完成（按上一条的规则，没有改动）。** 588 个报告模型全部得到 PBIC，无缺失；在本机 16 秒算完，没有语言模型调用，没有重做 MCMC 拟合。
  1. **核对**：108 个不含依赖项的报告模型，伪似然就是似然，PBIC 与 S_eval-L 记录里的 BIC 的最大相对差为 6.5e-15；汇总脚本里用 BIC 的各行与 `analysis/test17_summary.md` 的对应行一致。
  2. **(b) 把主表排序里的 BIC 换成 PBIC**（至少一个方法有合格模型的网络）：12 次拟合、α = 0.05，12 个网络，Forge 平均名次 6.42（BIC 为 5.53），其他方法 14.68–21.87，Forge 在至少 11/12 个网络上更好，Holm p 0.0024–0.0039；α = 0.01：14 个网络，7.54 对 15.45–20.18，至少 12/14；α = 0.10：9 个网络，7.02 对 14.68–22.03，至少 8/9。7 次拟合、α = 0.05：8 个网络，6.65 对 14.49–21.66，Holm p 0.039–0.047；α = 0.10 时 7 个网络，Holm p 0.078–0.22（用 BIC 时是 0.078–0.16，同样不显著）。17 个网络全部计入时结论相同。
  3. **(a) 中位数**：12 次拟合后，Forge 的可用报告模型的 PBIC 中位数在 17 个网络中的 11 个上最低（并列各计一次；其他方法 0–3 个）；7 次拟合后是 13 个。这个计数不看是否合格。Faux Magnolia 上 Forge 12 次拟合后没有可用模型；Manufacturing e-mail 上 Forge 的 PBIC 中位数高于其他四个有可用模型的方法。
  4. **(c) BIC 与 PBIC 的秩相关**（每个网络内，可用的报告模型）：0.77–1.00，中位数 0.92。
  5. **产出**：`analysis/pbic_reported.jsonl`、`analysis/pbic_summary.md`；论文侧：`ans_paper_2026_11` 的 5.2 节稳健性一段加了三句，`tab_sensitivity` 加了三行 PBIC，Additional file 2 的材料在 `additional/additional_file_2_pbic.md`。论文里写明 PBIC 是其他结果已知之后算的。

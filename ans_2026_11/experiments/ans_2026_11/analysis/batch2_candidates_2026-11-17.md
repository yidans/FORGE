# 第二批测试网络：按规则判定的结果（2026-11-17，只列清单，没有下载数据，没有运行任何东西）

> **之后的更新（同一天，见 PROTOCOL.md 变更记录 11:14、11:17）。** 下面第 1–6 节是 11:10 给作者看的清单，原样保留。作者看过后改了规则（C1 收博客、账号、页面；C4 补"同一所学校或同一份数据"；分级编码取朋友及以上；多时点取最后一个），然后打开数据核对。**定下的第二批是 7 个**：`karate`、`vdbunt_students`、`chemnet`、`swiss_coauthor`、`addhealth_c3`、`french_blogs`、`mcfarland_c508`。与下面清单的差别：
> - Add Health 社区 9 **排除**：去掉属性缺失的节点后，三个属性各水平的人数与 `faux.dixon.high` 完全相同，是同一所学校。社区 3（32 人）按规则顶上。
> - `mlergm::classes` **排除**：9 个班各 18–26 人。
> - McFarland 课堂 **纳入 508 号课堂**（30 人，只有第一学期）；其余课堂都不到 30 人。
> - `sand::fblog` **纳入**（按改后的 C1）；`sand::aidsblog` 通过新的 C1 但没有属性，仍排除。
> - 各网络的规模和 library 见 `analysis/development/library_batch2_report.csv`。

规则见 PROTOCOL.md 变更记录 2026-11-17 11:05（C1–C6）。本文件是那条规则第 2 点要求保存的整张判定表。

信息来源：本机已装的包（`ergm` 4.9.0、`ergm.multi` 0.3.0、`networkDynamicData` 0.3.0、`igraphdata` 1.0.1、`RSiena` 1.5.0、`concorR` 0.2.1、`network` 1.19.0、`sna` 2.8、`ergm.count` 4.1.2、`tergm` 4.2.2）直接读对象的节点数和属性；本机没装的包只读文档（数据集目录来自 cran.r-universe.dev 的 API，帮助页来自 rdrr.io）。`hergm`、`GERGM`、`NetData` 已从 CRAN 归档，读的是 rdrr.io 上最后一个版本的文档。标"文档"的数字在构建时要对着数据再核对。

## 1. 通过 C1–C6 的（5 个）

| # | 网络 | 包 :: 对象 | 节点 / 边的含义 | n | 方向 | 分类属性 | 数字来源 | 构建时要按规则处理的 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Zachary 空手道俱乐部 | `igraphdata::karate` | 俱乐部成员；俱乐部之外有来往 | 34 | 无向，78 条边 | Faction（2 个水平，16 / 18） | 本机对象 | 边带权重（共同场合数），按 C6 取 > 0。同一数据在 `ergm.count::zach` 里属性更多（club、faction 5 水平、role），按 C5 取清单靠前的 `igraphdata` 版本 |
| 2 | van de Bunt 大学新生 | `networkDynamicData::vanDeBunt_students` | 同一专业的新生；对彼此关系的评级 | 32 | 有向 | gender（2）、program（3）、smoking（2） | 本机对象 | 见第 4 节问题 1、2。同一数据还在 `RSiena::tmp3/tmp4`、`amen::dutchcollege`、`hergm::bunt` 里 |
| 3 | 德国有毒化学品政策网络（chemnet） | `btergm::pol` 等 | 30 个组织（政府、利益集团、政党、科研机构、国际组织）；政治/战略信息交换 | 30 | 有向 | type（5 个水平） | 文档 | 按 C5，`pol` 是文档里第一个列出的关系，作被分析的关系；`scito`、`scifrom`、`infrep` 按 R4 作 `edgecov`；`committee` 是二部矩阵，不用。n 正好在下限上 |
| 4 | 瑞士政治学合作网络（2013） | `btergm::ch_coaut` + `ch_nodeattr` | 156 位政治学者；合著过论文 | 156 | 无向 | status（教授 / 非教授）、male、12 个机构哑变量、7 个城市列 | 文档 | 权重是合著篇数，按 C6 取 > 0；对角线是个人发表总数，删掉。三个连续的二元协变量（距离、主题相似度、英文论文占比相似度）不是二值关系，R4 不收 |
| 5 | Add Health 社区 9 | `amen::addhealthc9` | 学生；提名的朋友（每人最多 5 男 5 女） | 文档没写；我记得是 248，未核实 | 有向 | sex、race（5 个水平）、grade | 文档 | 关系带强度值，按 C6 取 > 0。`addhealthc3`（我记得 32 人）是同一项研究的另一个社区，按 C5 取范围内较大的一个 |

## 2. 文档里没有节点数，要打开数据才能判定的（2 项）

| 网络 | 包 :: 对象 | 已知的 | 缺什么 |
| --- | --- | --- | --- |
| 波兰小学班级的玩伴提名 | `mlergm::classes` | 9 个班，有向二值，属性 sex 和班级 | 9 个班是 9 个群体，按 C5 取 C2 范围内最大的一个班；每个班的人数文档没写。全部不到 30 人就按 C2 排除 |
| McFarland 课堂 | `NetData` 的 `m182`、`S641`、`mrqap173`/`ergm173`、`peerinfl` | 课堂内的友谊评级和互动频率；`mrqap173` 有 gender、race | 各课堂人数文档没写（我记得 `m182` 16 人、`S641` 22 人，未核实）；`peerinfl` 是 36 个课堂，人数和属性类型都没写。同一项研究只取一个 |

## 3. 需要作者定的边界情况（1 项）

| 网络 | 包 :: 对象 | 情况 |
| --- | --- | --- |
| 法国政治博客 | `sand::fblog` | 192 个节点、1,431 条无向边，属性 PolParty（政党）。节点是博客，边是博客之间的链接。C1 写的是"个人或由人组成的组织"之间的社会关系或通讯；按字面，博客是网页，不满足 C1，我判为排除。但博客链接在文献里常被当作社会网络（polblogs），所以单列出来 |

## 4. 检索中发现的规则本身的问题（都在看到任何结果之前；需要作者定，定了再另写一条变更记录）

1. **C6 没有覆盖"关系是分级编码"的情况。** van de Bunt 的边值是 1 = 最好的朋友、2 = 朋友、3 = 友好、4 = 中性、5 = 关系不好（0 = 不认识，导入时不建边）。按 C6 "权重 > 0 为边"，中性和关系不好也会算成边，这不是 C1 说的正向关系。需要一条事先写好的编码规则，例如"取 1–2（朋友及以上）"。我没有按任何一种编码数过边。
2. **C5 "多个时点取第一个"在 van de Bunt 上取到的是基线。** 包文档写明第一次测量时新生彼此基本不认识，所以第一个时点几乎是空网络。照原规则执行，这个网络对所有方法都没有信息量。要么照原规则报告，要么事先改成一个与结果无关的时点规则（例如"取最后一个时点"），并对所有多时点数据一律适用。本批里多时点的只有这一个。
3. **Add Health 社区 9 与第一批的四个 Faux 的关系。** Faux 是用 Add Health 学校拟合的模型模拟出来的，社区 9 是 Add Health 的真实数据；学校是匿名的，无法排除社区 9 就是某个 Faux 的原型。按 C4 的字面它没用过，通过。纳入后第一批加第二批里有 5 个 Add Health 类的学校友谊网络。
4. **Zachary 的 Faction 是事后的结果变量**（俱乐部分裂后成员去了哪一边），不是先于网络的属性。按规则通过，论文里要说明。
5. **chemnet 出现在 V2 候选文件里**，但在"有一项不满足或未核实"那张表里，不在为 V2 保留的四组之内，所以 C4 没有排除它。

## 5. 被排除的（每个数据对象记第一条不满足的条件）

| 包 | 对象 | 第一条不满足的条件 |
| --- | --- | --- |
| `ergm` | `faux.mesa.high`、`faux.magnolia.high`、`faux.dixon.high`、`faux.desert.high`、`kapferer`、`kapferer2`、`flomarriage`、`flobusiness` | C4 用过（或同一批行动者） |
| `ergm` | `cohab_*`、`molecule`、`g4` | C1 模拟或人造 |
| `ergm` | `ecoli1`、`ecoli2` | C1 生物网络 |
| `ergm` | `samplike`、`samplk1–3`（Sampson 修道院） | C2，18 人 |
| `ergm.multi` | `Lazega` | C4 |
| `ergm.multi` | `Goeyvaerts`（318 个家庭内接触网络） | C2，每个 2–7 人 |
| `networkDynamicData` | `enronEmails`、`manufacturingEmails`、`manufacturingReportsTo`、`hospital` | C4 |
| `networkDynamicData` | `onlineNet`（UCI 的 Facebook 式网络，1,899 人） | C4，与 CollegeMsg 是同一数据 |
| `networkDynamicData` | `base`、`middle`、`monog` | C1 模拟 |
| `networkDynamicData` | `harry_potter_support` | C1 虚构人物 |
| `networkDynamicData` | `davisDyn`、`davisActorsDyn` | C1 二部网络及其投影 |
| `igraphdata` | `UKfaculty`、`enron`、`rfid` | C4 |
| `igraphdata` | `Koenigsberg`、`USairports`、`foodwebs`、`immuno`、`macaque`、`yeast`、`kite` | C1 不是社会网络或人造 |
| `Bergm` | `lazega` | C4 |
| `RSiena` | `s501`、`s502`、`s503`、`s50a`、`s50s` | C4 |
| `RSiena` | `N3401`、`N3403`、`N3404`、`N3406`、`HN34xx`（Baerveldt，33–45 名学生） | C3，包里只有邻接矩阵，没有属性 |
| `RSiena` | `tmp3`、`tmp4` | C5，与入选的 van de Bunt 重复 |
| `RSiena` | `allEffects` | 不是网络数据 |
| `concorR` | `krack_advice`、`krack_friend`、`krack_report` | C4 |
| `network` | `flo` | C4 |
| `network` | `emon`（7 个组织间搜救网络） | C2，13–27 个组织 |
| `sna` | `coleman`（73 名男生，两个时点） | C3，没有属性 |
| `ergm.count` | `zach` | C5，与入选的空手道俱乐部重复 |
| `ergm.ego` | `fmhfit` | 不是网络数据（拟合对象） |
| `ergm.rank` | `newcomb` | C2，17 人（并且是排序数据） |
| `tergm` | — | 不带数据 |
| `latentnet` | `davis` | C1 二部网络 |
| `latentnet` | `tribes` | C2，16 个部落 |
| `btergm`、`xergm.common` | `friendship`、`advice`、`primary`、`alcohol`、`delinquency`、`demographics`（Knecht 班级） | C2，26 人 |
| `btergm`、`xergm.common` | `allyNet`、`warNet`、`lNet`、`LSP`、`contigMat` | C1 国家之间 |
| `xergm.common` | `pol` 等（chemnet） | C5，与入选的 `btergm` 版本重复 |
| `hergm` | `bali` | C2，17 人 |
| `hergm` | `bunt` | C5 重复 |
| `hergm` | `kapferer` | C4 |
| `hergm` | `example` | C1 模拟 |
| `mlergm` | `classes` | 待定，见第 2 节 |
| `lolog` | `lazega`、`ukFaculty` | C4 |
| `amen` | `lazegalaw` | C4 |
| `amen` | `sampsonmonks` | C2 |
| `amen` | `dutchcollege` | C5 重复 |
| `amen` | `addhealthc3` | C5，同一项研究取较大的社区 9（两者的节点数都待核对） |
| `amen` | `IR90s`、`coldwar`、`comtrade` | C1 国家之间 |
| `amen` | `sheep` | C1 动物 |
| `amen` | `YX_*`（7 个） | C1 模拟 |
| `ergmito` | `fivenets` | C1 模拟 |
| `GERGM` | `lending_2005`、`net_exports_2005`、`covariate_data_2005` | C1 国家之间 |
| `sand` | `lazega`、`elist.lazega`、`v.attr.lazega`、`hc` | C4 |
| `sand` | `fblog` | C1（边界情况，见第 3 节） |
| `sand` | `aidsblog`（146 个博客） | C1 同上；即使算社会网络，也没有属性（C3） |
| `sand` | `strike` | C2，24 人 |
| `sand` | `calldata`、`delaydata`、`host.locs`、`Ecoli.expr`、`regDB.adj`、`ppi.CC`、`g.bip` | C1 不是社会网络或人造 |
| `NetData` | `kracknets` | C4 |
| `NetData` | `magact96–98` | C1 二部（学生–课外活动） |
| `NetData` | `m182`、`S641`、`mrqap173`、`mrqap182`、`ergm173`、`peerinfl` | 待定，见第 2 节 |

## 6. 数量

确定通过的 5 个（其中 Add Health 社区 9 的节点数待核对）；待核对的 2 项各最多再加 1 个；边界情况 1 个。所以按现有规则是 5–7 个，把法国博客算进来是 6–8 个。5 个确定通过的里有 3 个只有 30–34 个节点。

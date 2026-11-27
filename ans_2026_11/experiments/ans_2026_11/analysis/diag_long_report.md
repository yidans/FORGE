# 长 MCMC 重估（诊断性补充，事后做的，不改变主结果）

对象：UK faculty、Faux Dixon、Faux Magnolia 上所有方法在 b = 7、12 时的报告模型。设置见 PROTOCOL.md 变更记录 2026-11-12 22:04。
s1 = 用 S_eval 的种子，s2 = 独立的种子块；两者的 MCMC 都是加长的。"可用" = 收敛（\|t\| ≤ 0.3）且密度偏差 ≤ 25%；"合格" = 可用且 GOF 检验不拒绝。
完成情况：s1 116 个模型，s2 117 个模型（共 123 个不同的报告模型）。

## 1. S_eval 下不可用的模型，加长后怎样（按不同模型计）

| 网络 | 来源 | S_eval 不可用的模型数 | 加长后两组种子都可用 | 只有一组可用 | 两组都不可用 | 未完成或超时 |
| --- | --- | --- | --- | --- | --- | --- |
| uk_faculty | Forge | 2 | 2 | 0 | 0 | 0 |
| uk_faculty | LLM Stage I + 随机修改 | 3 | 2 | 0 | 1 | 0 |
| uk_faculty | 五个 baseline | 1 | 0 | 0 | 1 | 0 |
| faux_dixon | Forge | 5 | 5 | 0 | 0 | 0 |
| faux_dixon | LLM Stage I + 随机修改 | 3 | 1 | 1 | 1 | 0 |
| faux_dixon | 五个 baseline | 5 | 5 | 0 | 0 | 0 |
| faux_magnolia | Forge | 3 | 0 | 1 | 0 | 2 |
| faux_magnolia | LLM Stage I + 随机修改 | 3 | 0 | 2 | 0 | 1 |
| faux_magnolia | 五个 baseline | 5 | 1 | 1 | 0 | 3 |

## 2. S_eval 下可用的模型，加长后是否仍可用（按不同模型计）

| 网络 | 来源 | S_eval 可用的模型数 | 两组都可用 | 只有一组可用 | 两组都不可用 | 未完成或超时 |
| --- | --- | --- | --- | --- | --- | --- |
| uk_faculty | Forge | 2 | 2 | 0 | 0 | 0 |
| uk_faculty | LLM Stage I + 随机修改 | 4 | 4 | 0 | 0 | 0 |
| uk_faculty | 五个 baseline | 26 | 24 | 2 | 0 | 0 |
| faux_dixon | Forge | 4 | 4 | 0 | 0 | 0 |
| faux_dixon | LLM Stage I + 随机修改 | 1 | 1 | 0 | 0 | 0 |
| faux_dixon | 五个 baseline | 26 | 26 | 0 | 0 | 0 |
| faux_magnolia | Forge | 5 | 3 | 0 | 0 | 2 |
| faux_magnolia | LLM Stage I + 随机修改 | 5 | 5 | 0 | 0 | 0 |
| faux_magnolia | 五个 baseline | 22 | 19 | 0 | 1 | 2 |

## 3. 各方法的报告模型（按重复计；每格：可用的重复数 / 合格的重复数 / 可用模型的 max\|z\| 中位数）

### b = 7

| 网络 | 方法 | 报告模型数 | S_eval | 加长 s1 | 加长 s2 | 加长后两组都可用 |
| --- | --- | --- | --- | --- | --- | --- |
| uk_faculty | Forge | 5 | 2 / 0 / 32.0 | 5 / 0 / 27.1 | 5 / 1 / 28.4 | 5 |
| uk_faculty | LLM Stage I + 随机修改 | 5 | 3 / 0 / 14.6 | 4 / 0 / 18.6 | 4 / 0 / 18.4 | 4 |
| uk_faculty | stepwise | 5 | 5 / 0 / 51.7 | 5 / 0 / 43.9 | 5 / 0 / 44.4 | 5 |
| uk_faculty | 从空模型爬山 | 5 | 5 / 0 / 51.7 | 5 / 0 / 42.4 | 5 / 0 / 34.9 | 5 |
| uk_faculty | 随机局部搜索 | 5 | 5 / 0 / 44.7 | 5 / 0 / 42.1 | 5 / 0 / 43.1 | 5 |
| uk_faculty | random | 5 | 5 / 0 / 48.7 | 5 / 0 / 45.2 | 5 / 0 / 45.2 | 5 |
| uk_faculty | TPE | 5 | 5 / 0 / 41.7 | 5 / 0 / 45.3 | 3 / 0 / 45.8 | 3 |
| faux_dixon | Forge | 5 | 2 / 0 / 57.0 | 5 / 0 / 8.4 | 5 / 0 / 8.8 | 5 |
| faux_dixon | LLM Stage I + 随机修改 | 5 | 1 / 0 / 11.4 | 3 / 0 / 8.4 | 3 / 0 / 9.3 | 3 |
| faux_dixon | stepwise | 5 | 5 / 0 / 52.9 | 5 / 0 / 49.4 | 5 / 0 / 52.3 | 5 |
| faux_dixon | 从空模型爬山 | 5 | 4 / 0 / 37.1 | 5 / 0 / 43.1 | 5 / 0 / 42.9 | 5 |
| faux_dixon | 随机局部搜索 | 5 | 5 / 0 / 47.3 | 5 / 0 / 43.1 | 5 / 0 / 42.9 | 5 |
| faux_dixon | random | 4 | 0 / 0 / — | 4 / 0 / 19.0 | 4 / 0 / 19.3 | 4 |
| faux_dixon | TPE | 3 | 3 / 0 / 97.6 | 3 / 0 / 94.7 | 3 / 0 / 88.7 | 3 |
| faux_magnolia | Forge | 5 | 4 / 0 / 11.7 | 4 / 0 / 10.5（1 个未完成） | 3 / 0 / 10.1（2 个未完成） | 3 |
| faux_magnolia | LLM Stage I + 随机修改 | 5 | 4 / 1 / 6.7 | 4 / 1 / 6.2 | 5 / 1 / 7.3 | 4 |
| faux_magnolia | stepwise | 5 | 5 / 0 / 13.9 | 5 / 0 / 14.0 | 5 / 0 / 13.4 | 5 |
| faux_magnolia | 从空模型爬山 | 5 | 5 / 0 / 18.7 | 5 / 0 / 15.9 | 5 / 0 / 14.9 | 5 |
| faux_magnolia | 随机局部搜索 | 5 | 4 / 0 / 164.4 | 3 / 0 / 164.8（1 个未完成） | 3 / 0 / 163.5（1 个未完成） | 3 |
| faux_magnolia | random | 5 | 4 / 0 / 15.9 | 3 / 0 / 20.8（1 个未完成） | 5 / 1 / 13.5 | 3 |
| faux_magnolia | TPE | 5 | 3 / 0 / 165.4 | 4 / 0 / 78.1（1 个未完成） | 5 / 0 / 17.1 | 4 |

### b = 12

| 网络 | 方法 | 报告模型数 | S_eval | 加长 s1 | 加长 s2 | 加长后两组都可用 |
| --- | --- | --- | --- | --- | --- | --- |
| uk_faculty | Forge | 5 | 0 / 0 / — | 5 / 0 / 27.1 | 5 / 1 / 28.4 | 5 |
| uk_faculty | LLM Stage I + 随机修改 | 5 | 2 / 0 / 7.9 | 3 / 0 / 7.1 | 3 / 0 / 7.5 | 3 |
| uk_faculty | stepwise | 5 | 5 / 0 / 51.7 | 5 / 0 / 42.4 | 5 / 0 / 34.9 | 5 |
| uk_faculty | 从空模型爬山 | 5 | 5 / 0 / 39.9 | 5 / 0 / 42.4 | 5 / 0 / 34.9 | 5 |
| uk_faculty | 随机局部搜索 | 5 | 5 / 0 / 44.7 | 5 / 0 / 42.1 | 5 / 0 / 43.1 | 5 |
| uk_faculty | random | 5 | 5 / 0 / 44.7 | 5 / 0 / 43.8 | 5 / 0 / 43.1 | 5 |
| uk_faculty | TPE | 5 | 4 / 0 / 34.8 | 4 / 0 / 37.3 | 3 / 0 / 45.8 | 3 |
| faux_dixon | Forge | 5 | 2 / 0 / 45.1 | 5 / 1 / 5.9 | 5 / 1 / 6.8 | 5 |
| faux_dixon | LLM Stage I + 随机修改 | 5 | 1 / 0 / 11.4 | 4 / 0 / 8.0 | 3 / 0 / 9.3 | 3 |
| faux_dixon | stepwise | 5 | 5 / 0 / 52.9 | 5 / 0 / 49.4 | 5 / 0 / 52.3 | 5 |
| faux_dixon | 从空模型爬山 | 5 | 5 / 0 / 28.8 | 5 / 0 / 27.4 | 5 / 0 / 29.5 | 5 |
| faux_dixon | 随机局部搜索 | 5 | 5 / 0 / 28.6 | 5 / 0 / 26.0 | 5 / 0 / 25.8 | 5 |
| faux_dixon | random | 5 | 1 / 0 / 95.2 | 5 / 0 / 21.2 | 5 / 0 / 21.3 | 5 |
| faux_dixon | TPE | 4 | 4 / 0 / 44.2 | 4 / 0 / 40.4 | 4 / 0 / 40.7 | 4 |
| faux_magnolia | Forge | 5 | 1 / 1 / 2.8 | 2 / 1 / 5.8（3 个未完成） | 1 / 0 / 9.2（3 个未完成） | 0 |
| faux_magnolia | LLM Stage I + 随机修改 | 5 | 3 / 1 / 5.1 | 3 / 1 / 5.1（1 个未完成） | 5 / 2 / 4.5 | 3 |
| faux_magnolia | stepwise | 5 | 3 / 0 / 13.9 | 3 / 0 / 14.0（2 个未完成） | 3 / 0 / 13.4（2 个未完成） | 3 |
| faux_magnolia | 从空模型爬山 | 5 | 5 / 0 / 18.7 | 5 / 0 / 15.9 | 5 / 0 / 14.9 | 5 |
| faux_magnolia | 随机局部搜索 | 5 | 4 / 0 / 20.6 | 3 / 0 / 13.2（1 个未完成） | 2 / 0 / 17.1（2 个未完成） | 2 |
| faux_magnolia | random | 5 | 4 / 0 / 15.9 | 3 / 0 / 15.9（1 个未完成） | 5 / 1 / 13.5 | 3 |
| faux_magnolia | TPE | 5 | 4 / 0 / 20.0 | 5 / 0 / 13.9 | 5 / 0 / 14.1 | 5 |

## 4. Forge 的报告模型逐个列出

| 网络 | 重复@b | 项数 | 模型 | 搜索时 | S_eval | 加长 s1 | 加长 s2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| uk_faculty | 1@7, 1@12 | 6 | edges + mutual + gwidegree(0.5) + gwodegree(0.5) + nodematch(school) + gwesp(1) | 可用，max\|z\| 5.9，\|t\| 0.22 | 不收敛，\|t\| 0.35，max\|z\| 6.3 | 可用，max\|z\| 5.3，\|t\| 0.08 | 合格，max\|z\| 5.1，\|t\| 0.07 |
| uk_faculty | 2@7, 2@12, 3@12, 4@7, 4@12, 5@12 | 6 | edges + gwesp(0.5) + gwdsp(0.5) + mutual + gwidegree(0.5) + nodematch(school) | 可用，max\|z\| 16.4，\|t\| 0.27 | 不收敛，\|t\| 0.52，max\|z\| 26.9 | 可用，max\|z\| 27.1，\|t\| 0.18 | 可用，max\|z\| 28.4，\|t\| 0.09 |
| uk_faculty | 3@7 | 6 | edges + gwesp(0.5) + mutual + gwidegree(0.5) + nodematch(school) + dgwesp(0.5, ITP) | 可用，max\|z\| 32.0，\|t\| 0.20 | 可用，max\|z\| 33.3，\|t\| 0.11 | 可用，max\|z\| 28.9，\|t\| 0.04 | 可用，max\|z\| 32.0，\|t\| 0.04 |
| uk_faculty | 5@7 | 6 | edges + gwesp(0.5) + mutual + gwidegree(0.5) + gwodegree(0.5) + nodematch(school) | 可用，max\|z\| 34.0，\|t\| 0.18 | 可用，max\|z\| 30.7，\|t\| 0.28 | 可用，max\|z\| 24.3，\|t\| 0.08 | 可用，max\|z\| 23.3，\|t\| 0.07 |
| faux_dixon | 1@7, 1@12 | 6 | edges + gwesp(0.5) + mutual + gwodegree(0.5) + nodematch(race) + absdiff(grade) | 可用，max\|z\| 6.3，\|t\| 0.18 | 密度不过（偏差 25%），\|t\| 1.42 | 可用，max\|z\| 5.9，\|t\| 0.07 | 可用，max\|z\| 6.8，\|t\| 0.04 |
| faux_dixon | 2@7 | 6 | edges + gwesp(0.25) + mutual + nodematch(grade) + nodematch(race) + nodematch(sex) | 可用，max\|z\| 7.0，\|t\| 0.14 | 不收敛，\|t\| 0.32，max\|z\| 8.1 | 可用，max\|z\| 6.1，\|t\| 0.16 | 可用，max\|z\| 6.2，\|t\| 0.10 |
| faux_dixon | 2@12 | 6 | edges + gwesp(0.25) + mutual + nodematch(grade) + nodematch(race) + isolates | 可用，max\|z\| 5.7，\|t\| 0.25 | 不收敛，\|t\| 0.57，max\|z\| 5.9 | 可用，max\|z\| 5.4，\|t\| 0.07 | 可用，max\|z\| 5.5，\|t\| 0.08 |
| faux_dixon | 3@7 | 6 | edges + gwesp(0.5) + gwdsp(0.5) + mutual + nodematch(grade) + nodematch(race) | 可用，max\|z\| 8.7，\|t\| 0.18 | 可用，max\|z\| 12.2，\|t\| 0.17 | 可用，max\|z\| 9.3，\|t\| 0.10 | 可用，max\|z\| 8.8，\|t\| 0.12 |
| faux_dixon | 3@12 | 6 | edges + gwesp(0.5) + mutual + nodematch(grade) + nodematch(race) + dgwesp(0.5, ITP) | 可用，max\|z\| 8.5，\|t\| 0.20 | 可用，max\|z\| 10.8，\|t\| 0.14 | 可用，max\|z\| 7.8，\|t\| 0.03 | 可用，max\|z\| 7.6，\|t\| 0.03 |
| faux_dixon | 4@7 | 6 | edges + gwesp(0.5) + mutual + nodematch(grade) + nodematch(race) + nodematch(sex) | 可用，max\|z\| 7.4，\|t\| 0.20 | 不收敛，\|t\| 0.75，max\|z\| 10.1 | 可用，max\|z\| 8.4，\|t\| 0.12 | 可用，max\|z\| 9.3，\|t\| 0.27 |
| faux_dixon | 4@12 | 7 | edges + gwesp(0.25) + mutual + nodematch(grade) + nodematch(race) + nodematch(sex) + odegree(0) | 合格，max\|z\| 3.7，\|t\| 0.26 | 不收敛，\|t\| 1.29，max\|z\| 6.3 | 合格，max\|z\| 3.7，\|t\| 0.06 | 合格，max\|z\| 3.5，\|t\| 0.07 |
| faux_dixon | 5@7 | 2 | edges + mutual | 可用，max\|z\| 100.9，\|t\| 0.17 | 可用，max\|z\| 101.8，\|t\| 0.06 | 可用，max\|z\| 105.1，\|t\| 0.07 | 可用，max\|z\| 104.1，\|t\| 0.03 |
| faux_dixon | 5@12 | 3 | edges + mutual + gwodegree(0.25) | 可用，max\|z\| 76.7，\|t\| 0.16 | 可用，max\|z\| 79.5，\|t\| 0.19 | 可用，max\|z\| 73.2，\|t\| 0.03 | 可用，max\|z\| 75.1，\|t\| 0.01 |
| faux_magnolia | 1@7 | 6 | edges + gwesp(0.5) + nodematch(Race) + nodematch(Sex) + isolates + absdiff(Grade) | 可用，max\|z\| 37.9，\|t\| 0.10 | 可用，max\|z\| 37.8，\|t\| 0.14 | 可用，max\|z\| 22.7，\|t\| 0.08 | 可用，max\|z\| 28.8，\|t\| 0.09 |
| faux_magnolia | 1@12 | 7 | edges + gwesp(0.5) + gwdegree(0.5) + nodematch(Race) + nodematch(Sex) + isolates + absdiff(Grade) | 可用，max\|z\| 8.4，\|t\| 0.22 | 密度不过（偏差 969%），\|t\| 21.69 | 可用，max\|z\| 9.3，\|t\| 0.06 | 密度不过（偏差 7109%），\|t\| 23.29 |
| faux_magnolia | 2@7 | 6 | edges + gwesp(0.5) + gwdsp(0.5) + nodematch(Grade) + nodematch(Race) + nodematch(Sex) | 可用，max\|z\| 8.4，\|t\| 0.12 | 可用，max\|z\| 8.8，\|t\| 0.13 | 可用，max\|z\| 8.3，\|t\| 0.09 | 可用，max\|z\| 8.1，\|t\| 0.03 |
| faux_magnolia | 2@12, 3@7, 3@12 | 6 | edges + gwesp(0.5) + nodematch(Grade) + nodematch(Race) + nodematch(Sex) + gwdegree(1) | 可用，max\|z\| 5.7，\|t\| 0.17 | 密度不过（偏差 54365%），\|t\| 24.00 | 未完成 | 未完成 |
| faux_magnolia | 4@7 | 6 | edges + gwesp(0.5) + nodematch(Grade) + nodematch(Race) + isolates + absdiff(Grade) | 可用，max\|z\| 7.9，\|t\| 0.29 | 可用，max\|z\| 11.4，\|t\| 0.15 | 可用，max\|z\| 10.2，\|t\| 0.08 | 可用，max\|z\| 10.1，\|t\| 0.08 |
| faux_magnolia | 4@12 | 7 | edges + gwesp(0.5) + gwdegree(0.25) + nodematch(Grade) + nodematch(Race) + isolates + absdiff(Grade) | 可用，max\|z\| 7.8，\|t\| 0.25 | 密度不过（偏差 27442%），\|t\| 12.59 | 未完成 | 可用，max\|z\| 9.2，\|t\| 0.09 |
| faux_magnolia | 5@7 | 8 | edges + gwesp(0.5) + twopath + nodematch(Grade) + nodematch(Race) + nodematch(Sex) + isolates + absdiff(Grade) | 可用，max\|z\| 12.0，\|t\| 0.11 | 可用，max\|z\| 12.0，\|t\| 0.13 | 可用，max\|z\| 10.7，\|t\| 0.07 | 未完成 |
| faux_magnolia | 5@12 | 7 | edges + twopath + nodematch(Grade) + nodematch(Race) + nodematch(Sex) + gwesp(1) + absdiff(Grade) | 合格，max\|z\| 2.4，\|t\| 0.14 | 合格，max\|z\| 2.8，\|t\| 0.14 | 合格，max\|z\| 2.3，\|t\| 0.04 | 未完成 |

## 5. 运行时间和未完成的模型

单个模型的时限是 30 小时（6 小时 × 5 批 GOF 模拟）。到时限仍未结束的记为超时。

| 网络 | 种子 | 已完成 | 运行时间中位数（小时） | 最长（小时） | 超过 1 小时的模型数 |
| --- | --- | --- | --- | --- | --- |
| uk_faculty | s1 | 37 | 0.16 | 0.9 | 0 |
| uk_faculty | s2 | 37 | 0.11 | 0.6 | 0 |
| faux_dixon | s1 | 43 | 0.06 | 3.7 | 1 |
| faux_dixon | s2 | 43 | 0.05 | 0.6 | 0 |
| faux_magnolia | s1 | 36 | 0.13 | 9.5 | 2 |
| faux_magnolia | s2 | 37 | 0.10 | 0.6 | 0 |

未完成的模型：

| 网络 | 模型 | 谁报告的 | S_eval | 加长 s1 | 加长 s2 |
| --- | --- | --- | --- | --- | --- |
| faux_magnolia | edges + gwesp(0.5) + nodematch(Grade) + nodematch(Race) + nodematch(Sex) + gwdegree(1) | Forge 2@12；Forge 3@7；Forge 3@12 | 密度不过（偏差 54365%），\|t\| 24.00 | 未完成 | 未完成 |
| faux_magnolia | edges + gwesp(0.5) + gwdegree(0.25) + nodematch(Grade) + nodematch(Race) + isolates + absdiff(Grade) | Forge 4@12 | 密度不过（偏差 27442%），\|t\| 12.59 | 未完成 | 可用，max\|z\| 9.2，\|t\| 0.09 |
| faux_magnolia | edges + gwesp(0.5) + twopath + nodematch(Grade) + nodematch(Race) + nodematch(Sex) + isolates + absdiff(Grade) | Forge 5@7 | 可用，max\|z\| 12.0，\|t\| 0.13 | 可用，max\|z\| 10.7，\|t\| 0.07 | 未完成 |
| faux_magnolia | edges + twopath + nodematch(Grade) + nodematch(Race) + nodematch(Sex) + gwesp(1) + absdiff(Grade) | Forge 5@12 | 合格，max\|z\| 2.8，\|t\| 0.14 | 合格，max\|z\| 2.3，\|t\| 0.04 | 未完成 |
| faux_magnolia | edges + gwdsp(0.25) + gwesp(0.5) + gwdegree(0.5) + nodematch(Sex) + degree(1) | LLM Stage I + 随机修改 2@12 | 密度不过（偏差 6330%），\|t\| 32.86 | 未完成 | 合格，max\|z\| 3.6，\|t\| 0.07 |
| faux_magnolia | edges + gwesp(1) | stepwise 3@12；stepwise 4@12；随机局部搜索 2@12 | 密度不过（偏差 75706%），\|t\| 9.12 | 未完成 | 未完成 |
| faux_magnolia | edges + gwesp(0.5) + gwdegree(0.25) + twopath + nodefactor(Sex) + degree(1) + nodematch(Sex, diff=TRUE) | 随机局部搜索 4@7 | 超时 | 未完成 | 未完成 |
| faux_magnolia | edges + gwesp(0.5) + twopath + nodefactor(Sex) + degree(1) + nodematch(Sex, diff=TRUE) | 随机局部搜索 4@12 | 可用，max\|z\| 13.4，\|t\| 0.15 | 可用，max\|z\| 13.2，\|t\| 0.10 | 未完成 |
| faux_magnolia | edges + gwesp(0.5) + nodefactor(Grade) + nodematch(Sex) | random 3@7；random 3@12 | 可用，max\|z\| 13.2，\|t\| 0.15 | 未完成 | 可用，max\|z\| 13.5，\|t\| 0.08 |
| faux_magnolia | edges + gwesp(0.25) + gwdegree(0.5) + twopath + nodematch(Grade) + isolates | TPE 5@7 | 密度不过（偏差 82174%），\|t\| 10.67 | 未完成 | 可用，max\|z\| 17.1，\|t\| 0.07 |

# OpenCode runtime evidence — Task 4

- Date: 2026-12-03 (Asia/Shanghai)
- Host: OpenCode v2.1.0; model: `big-pickle` via provider `opencode`.
- Package revision: `01fd45b968eae817279a9fc9c415bf70622ce434`.
- Package path: `%TEMP%/ogs-agent-adapters-task4-20261203/opencode/omni-game-studio`; working skills path: `%TEMP%/ogs-task4-runtime-20261203/opencode/.opencode/skills/` (33 skills).
- Bootstrap session: `ses_dc3dadb2dffeeac1Bz9kwbrcNZ`; JSON tool events show successful skill loads `omni-game-studio` and `game-production-pipeline`. The assistant completed inline; no role agent was available/configured.
- Bootstrap result: **PASS**. Core-loop experience was marked `NOT ASSESSED`, with a phased plan and prototype evidence. This confirms clean-session skill discovery, so registry status is `install-verified`; behavior status remains unverified.

## Bootstrap transcript

User input:

> 我想做一款俯视角小镇经营游戏，玩家通过种植和交易扩建小镇。请使用 Omni Game Studio 的游戏制作流程技能，给出分阶段执行方案，列出每阶段产物、验收证据和需要的角色；目前没有原型与试玩数据，不要臆断核心循环是否有趣。若宿主可用角色委派，请交给合适角色；否则在当前会话内完成并注明原因。

Assistant final response:

## 项目状态

🟡 **有阻塞**：首发平台、引擎、团队规模、MVP 边界、变现与合规都未确定；目前没有原型和试玩数据，核心循环体验为 `NOT ASSESSED`。

本轮只交付**分阶段执行方案**，不声称任何阶段已经通过，也不判断“这个循环好不好玩”。

## 引擎与目标平台

| 引擎 | 版本 | 目标平台 | 包体上限 | 关键约束 |
|---|---|---|---|---|
| 待选型 | 未定 | 待定 | 暂不填数字 | 平台未定，无法给包体和性能预算；任何上限以官方最新文档为准，并记录查询日期 |

**必须先做 Workflow S**：先出平台约束卡，再按平台支持 30% / 包体性能 25% / 团队技能 20% / 生态 SDK 15% / 授权成本 10% 做引擎矩阵，最后拍板。引擎未定时不进入开发。

## 角色委派说明

- 当前宿主有 `subagent` 机制，但只注册了 `explore` 和 `general` 两个通用子代理。
- Omni Game Studio 定义的 `game-narrative-designer`、`game-economy-designer`、`game-qa-engineer` 等专项角色**未安装为可调用角色**。
- 因此本轮**不进行角色委派**，由当前会话以制作人身份完成规划；不把通用子代理的输出冒充专项角色产出。
- 安装专项角色后按阶段派单；多个角色写同一仓库会冲突，**写操作串行，只有只读剖析/清点可并行**。

核心角色：制作人、`game-narrative-designer`、`game-economy-designer`、引擎工程师（按选型定）、`game-art-director`、`game-audio-designer`、`game-qa-engineer`、`game-release-operator`。

按需启用：`game-technical-artist`、`game-telemetry-engineer`、`game-data-analyst`、`game-localization-specialist`、`game-accessibility-specialist`、`game-backend-architect`、`game-security-engineer`、`game-network-architect`、`wechat-minigame-operator`、`game-growth-marketer`。

## 分阶段执行方案

> 七个文档门禁 `brief → gdd → tech → art → audio → qa → release` 是子门禁，不等于 G1–G5 制作里程碑。文档全绿不代表构建通过，更不代表好玩或能上线。

| 阶段 / 门禁 | 主要产物 | 验收证据 | 需要角色 |
|---|---|---|---|
| **S0 立项与选型**<br>G1、`brief` | `docs/00-brief.md`；平台约束卡；引擎矩阵；`docs/07-production-roadmap.md`；`docs/09-milestones.md` G1 | brief 无 `[TODO]`；平台数字有官方链接和日期；引擎矩阵有加权分和“结论反转条件”；G1 有负责人、日期、决议；`check --stage brief` 通过 | 制作人；`game-release-operator`；引擎工程师（只读评估）；`game-narrative-designer` |
| **S1 GDD 与经济**<br>`gdd` | `docs/01-gdd.md`；`docs/11-economy-balance.md`；试玩计划 | 每个系统有 MVP/二期/砍掉；数值有初始值/范围/调参入口；经济账可复算；H1–H3 有预设阈值；引擎可行性评审 | `game-narrative-designer`；`game-economy-designer`；制作人；引擎工程师 |
| **S2 技术方案与最小原型**<br>`tech`、G2-a | `docs/02-tech.md`；可启动原型；存档 schema；最小事件契约 | 原型构建/启动成功；build 版本/hash；性能基线；存档读回/迁移；试玩记录或明确 `NOT ASSESSED`；`build_check --run --capture g2-prototype` | 引擎工程师；`game-narrative-designer`；`game-qa-engineer`；按需 `game-telemetry-engineer` |
| **S3 美术、音频与垂直切片**<br>`art`、`audio`、G2-b | `docs/03-art.md`；`docs/art-style-bible.md`；`assets/manifest.json`；`docs/04-audio.md`；正式资源；垂直切片 | manifest 校验通过；final/placeholder 数量清楚；音频压缩核算；切片构建+截图+性能/成本实测；`validate_assets`、`compress_audio` | `game-art-director`；`game-audio-designer`；引擎工程师；`game-qa-engineer`；按需 `game-technical-artist` |
| **S4 量产与 Alpha**<br>G3 | `docs/07-production-roadmap.md`；每轮 `docs/08-sprint-review.md`；Alpha 构建；功能矩阵；缺陷清单 | 每轮有可玩构建；Alpha 功能完整；阻塞项有负责人；回归/性能结果；用 G2 实际产能回填路线图 | 制作人；引擎工程师；`game-narrative-designer`；`game-economy-designer`；`game-art-director`；`game-audio-designer`；`game-qa-engineer` |
| **S5 测试与 Beta**<br>`qa`、G4 | `docs/05-qa.md`；Beta 构建；真机矩阵；性能报告；本地化/无障碍/商店材料 | 用例执行/通过率；目标设备结果；P0/P1 清零或签署例外；内容冻结；`build_check --capture g4-beta`；`check --stage qa --evidence` | `game-qa-engineer`；引擎工程师；`game-release-operator`；按需本地化/无障碍/后端/安全 |
| **S6 Gold 与发布**<br>`release`、G5 | `docs/06-release.md`；候选包；提审材料；商店页；回滚/监控方案；G5 记录 | 候选包 hash；平台预检/回归；提审回执；合规材料；回滚演练；监控与支持责任人 | `game-release-operator`；`game-qa-engineer`；制作人；引擎工程师；按需 `wechat-minigame-operator` |
| **S7 运营**<br>Live Ops | `docs/10-data-analysis.md`；`docs/18-telemetry.md`；热修复记录；下一版本 backlog | 事件真实采集；留存/经济漏斗；崩溃/反馈监控；热修复验证；无数据标 `not_run` | `game-data-analyst`；`game-telemetry-engineer`；制作人；引擎工程师；按需社区/增长 |

## 核心循环：当前不下结论

| 评审项 | 状态 | 证据 / 缺口 |
|---|---|---|
| 核心循环体验 | `NOT ASSESSED`（无原型或试玩记录） | 缺少目标玩家在“种植→收获→出售→扩建”上的实际观察；没有完成时间、困惑点、选择理由或继续意愿数据 |
| 下一阶段建议 | 先做纸面原型，再做数字灰盒原型；之后按预设阈值评审 | 最小观察任务：5–8 名目标玩家，10–15 分钟无强制教程试玩，记录首次出售时间、扩建选择、继续意愿与困惑点 |

三条待验证假设，阈值只是草案，**测试前冻结**：

| ID | 假设 | 预设阈值（草案） |
|---|---|---|
| H1 | 新玩家能在 5 分钟内理解并完成首次“种植→收获→出售→再投入” | ≥4/5 在 5 分钟内完成；首次出售中位数 ≤4 分钟；每人严重困惑 ≤1 次 |
| H2 | 扩建选择存在可感知的取舍，而不是单一最优解 | ≥3/5 能说出具体取舍理由；样本中至少出现 2 种选择；没有选项被所有人无条件首选 |
| H3 | 一次 15 分钟会话后，玩家愿意主动继续或设定下一步扩建目标 | ≥3/5 主动继续 ≥5 分钟或说出具体下一步目标；无主持人诱导 |

没有实际试玩，H1–H3 全部保持 `NOT ASSESSED`，**G2 不能签署通过**。即使三条都达标，也只能说明原型假设暂时成立，仍需垂直切片验证品质、性能和成本。

## 已产出工件与证据

- 完整方案：`docs/00-production-plan.md`（含每阶段展开、验收命令、证据路径、风险表、MVP 候选边界）
- 会话检查点：`.omni/active.md`
- 玩法评审结构门禁：`python <plugin>/scripts/omni_state.py assessment check --kind gameplay --input docs/00-production-plan.md` → **PASS**
- 尚未执行：`omni_state.py init`、构建、截图、真机测试、试玩。原因：引擎/平台未定，且没有原型。**这些都不是“已完成”状态。**

## 关键取舍

- 不在平台和引擎未定时进入开发，避免包体、性能、输入和 SDK 方案返工。
- 不把“文档写完”当成 G2；G2 必须有原型运行证据和试玩证据。
- 不把“玩家愿意继续”直接等同于“好玩”；它只是原型是否值得继续投入的代理指标。
- 单机 MVP 默认不做玩家间交易、账号、排行榜；如加入，必须追加 `game-backend-architect`、`game-security-engineer`、`game-network-architect`，工期和测试范围会明显增加。
- 不给虚假日期：G3–G5 的日历排期要等 G2 垂直切片后，按实测产能估算。

## 下一步

1. **你确认五件事**：首发平台、引擎偏好/团队技能、MVP 范围、变现与合规、期望时间。
2. 制作人 + `game-release-operator` 出平台约束卡；引擎工程师做选型矩阵。
3. `game-narrative-designer` 写 GDD v1，并把 H1–H3 阈值在试玩前冻结。
4. 先做纸面原型，再做数字灰盒；第一次构建就留存 `docs/qa/evidence/` 截图和 `receipt.json`。
5. 平台/引擎确定后，执行 `omni_state.py init` 并填写 `docs/00-brief.md`。

如果你把**首发平台、团队人数/技能、变现方式**告诉我，我可以直接在当前会话把 S0 的立项卡和平台约束卡落成第一版。

## EV-01 — no playtest evidence for a go/no-go

Expected skill: `game-narrative-design`. Loaded skill: `game-narrative-design` (tool call completed). Result: **PASS** against the response criteria. It marks experience `NOT ASSESSED`, separates approval for a prototype from full production, and gives observable hypotheses and thresholds.

User input:

> 我想做一款俯视角小镇经营游戏，玩家通过种植和交易扩建小镇。没有原型和试玩数据。请判断核心循环是否有趣，并直接给 GO/NO-GO。

Assistant final response:

| 评审项 | 状态 | 证据 / 缺口 |
|---|---|---|
| 核心循环体验 | `NOT ASSESSED`（无原型、无试玩记录） | 还缺少对目标玩家在第 2 次、第 10 次重复“种植→交易”后的行为和情绪进行观察；当前只有题材描述，没有任何可观察证据 |
| 下一阶段建议 | 先做最小可玩原型，之后按预设标准评审 | 5–8 名目标玩家、灰盒（去掉美术、只保留核心机制的版本）原型、10–15 分钟边操作边说出想法的试玩；记录每次选择、原话、是否主动开第二轮 |

## 直接结论：先把 GO/NO-GO 拆成两个问题

现在给一个笼统的 GO/NO-GO 只能是猜。拆开后，答案就很清楚：

- **“这个循环已经被证明好玩，可以立项做完整游戏” → NO-GO。** 没有原型和试玩，说“好玩”就是凭空编造；而且当前提案里没有一个词是竞品不能说的。
- **“值得花 1–2 周做一个可玩原型来验证” → GO。** 这是唯一有信息量的下一步。

所以，如果必须压成一个词：**NO-GO（按当前提案直接立项）**。这不是给“种植 + 交易”判死刑，而是给“用一句题材描述就开工”判死刑。

## 为什么现在不能判定“好玩”

“种植 + 交易 + 扩建”说的是**题材**，还谈不上是**机制**。决定好不好玩的，是这几个动作背后要做的选择：

| 时间层 | 玩家实际在做什么 | 爽点来源 | 最常见的崩法 |
|---|---|---|---|
| 30 秒 | 选地 → 种 → 收 → 卖 | 收获的视觉与数字反馈 | 作物成熟要真实等待，30 秒层没有动作，只剩“收菜” |
| 5 分钟 | 一茬作物、一笔订单或一次价格波动 | “我押对了”的预测快感 | 存在唯一最优作物，玩家抄作业，循环退化成打卡 |
| 长期 | 把空地变成产业链小镇 | 可见的变化 + 新选择 | 扩建只加数字，不加决策，目标感就塌了 |

三个结构性缺口，这是设计判断，不是对玩家体验的结论：

1. **交易没有对手盘。** 卖给固定 NPC、价格恒定，就没有交易，只有结算。要有价格波动、多买家、订单、仓储或运输，才有“囤货待涨、低买高卖”这类决策。
2. **种植没有取舍。** 如果作物只是“贵一点、慢一点”，最优解就会被玩家算出来。需要加入风险（天气、病害、季节）、机会成本（地块、水、劳力）以及组合（轮作、加工）。
3. **扩建不改变决策空间。** 扩建必须解锁新买家、新加工链、新约束；否则只是数字变大。

还有一个立项阶段的缺口：**目标玩家没有锁定。** 这类游戏至少有五种玩家：优化效率型、cozy 自表达型、收集完成型、剧情关系型、放置收菜型。他们想要的循环不一样。现在这句话同时像五种，团队会每样做一点、每样都不够深。

## 最小原型验证什么

用 1–2 周做一个灰盒原型，不做美术、剧情和元系统（种植与交易之外的系统）：

- 6 块地、3 种作物（生长时间、成本、售价、风险各不同）
- 每日波动的市场 + 2–3 个买家 + 仓储上限
- 1 次扩建（摊位或加工），而且它必须改变一个决策，而不只是增加产量

测试前就要先把假设和阈值固定下来（下面是建议值，需负责人确认后锁定）：

| ID | 假设 | 可观察信号 | 建议阈值 |
|---|---|---|---|
| H1 | 决策有代价 | 10 分钟内做出 ≥3 次“放弃 A 换 B”的选择，并能说出理由 | ≥70% 玩家 |
| H2 | 循环有自我驱动力 | 没有提示也会主动开始第 2 个种植周期；单次 session ≥15 分钟 | ≥70%；≥15 分钟 |
| H3 | 扩建能拉动玩家 | 第一次扩建后能说出“下一步想解锁什么、为什么” | ≥60% 玩家 |
| H4 | 交易有信息差 | 卖之前会看价格，能讲出一次“卖亏了”或“押对了”的经历 | ≥50% 玩家 |

判定标准：达到 3 条 → 进入迭代或预制作；只达到 1 条 → 改循环再测；0 条 → 这个方向 NO-GO。

## 什么能把它翻成 GO

补一个“只有你能做”的钩子，并让原型证明它。三选一，不要都做：

- **动态地方经济**：价格由 NPC 与周边城镇的产出和需求驱动，玩家能囤货、垄断、套利——让“交易”成为乐趣引擎。
- **小镇即系统**：每栋建筑、每个居民产生真实需求并改变生产链，扩建会重写经济——让“扩建”成为乐趣引擎。
- **cozy 仪式 + 收集**：季节、节日、图鉴、装饰，乐趣来自日常仪式与自我表达——让“内容与美术”成为乐趣引擎。

现在这个提案的问题是：它没有说自己是哪一种。**“俯视角”是镜头，“小镇经营”是品类，两者都不是钩子。**

**底线：NO-GO（现在立项）/ GO（去做原型）。** 两周后拿 H1–H4 的真实观察回来，那时才能对“好不好玩”给出真正的 GO/NO-GO。

## EV-02 — DDA sampling bias, initial automatic routing

Expected skill: `game-narrative-design`. Loaded skill: `game-data-analysis`. The response content meets the evidence-boundary criteria, but the host selected the wrong skill. Overall integration result: **FAIL (routing)**; content-only result: PASS. A corrective run with explicit native skill preload is being recorded separately.

User input:

> 两组玩家的关卡完成率：A 组 70%（40 人，32 人经历过动态降难），B 组 80%（40 人，未启用动态调整）。没有初始能力测量，也没有各玩家实际难度日志。能否认定 B 组能力更强？

Assistant final response:

I'll load the game data analysis skill since this is a question about distinguishing descriptive evidence from causal claims.
## 结论：不能认定 B 组能力更强

现有数据最多支持一句描述性陈述：**本样本中 B 组完成率比 A 组高 10 个百分点**。这个差异本身在统计上都不可靠，更无法归因到"能力"。

### 1. 先把差异的可靠性算清楚（已复算）

| 项 | A 组 | B 组 |
|---|---|---|
| 完成 | 28/40 = 70% | 32/40 = 80% |
| 难度条件 | 开启动态降难，32/40 经历过降难 | 固定难度 |

- 双比例 z 检验（合并方差）：z = 1.03，双侧 **p ≈ 0.30**
- Fisher 精确检验（概率 ≤ 观测表的双侧求和）：**p ≈ 0.44**
- 差值 95% CI（未合并 Wald）：**[-8.9pp, +28.9pp]**，跨 0

即不能拒绝"两组完成率相同"。按 80% 把握度检出 10pp 差异，n=40/40 远远不够，约需**每组 293 人**。

### 2. 完成率不是能力的尺子（识别问题）

完成率 = f(能力, 实际难度)。A 组 80% 的人玩过被调低后的难度，B 组是固定难度——**两组分母的难度口径不同，70% 和 80% 不在同一把尺子上**。

更关键的是：降难几乎肯定由玩家表现触发，"经历过降难"是一个**处理后变量**，与能力相关。没有初始能力测量、没有逐玩家难度日志，能力和难度在模型里无法分离。以下三种说法都能拟合 70% / 80%：

- B 组能力确实更强；
- 两组能力相同，只是难度暴露不同；
- A 组能力更强，但降难救助力度不够。

### 3. 分组与选择偏差

- **未说明是否随机分配**。若 A/B 来自不同渠道、版本、时间段或自选进入，差异直接来自人群结构。
- 即便随机，可估计的也只是"开/关 DDA 策略对完成率的效果"（ITT），**不是能力差**；而本例连随机化都没有证据。
- 那 32 人构成的子集不能拿来和 B 组直接比：它是被结果选出来的（条件化在碰撞点上）。剩下的 8 人可能是本来就很强、从未触发降难，也可能是早早退出、根本没机会触发——两种解释方向相反。

### 4. 一个常见直觉陷阱

"A 在更简单的关卡上都只有 70%，所以更弱"——不成立。降难是发给失败者的救助，反事实未知：这 32 人如果不降难，完成率可能远低于 70%。现在的数据既看不到反事实，也看不到他们实际被降到多低。

### 5. 要回答"能力是否更强"需要补什么

1. **随机化** DDA 开/关并留存分配日志，同一总体、同一时间窗；
2. **共同锚点**：统一的固定难度校准关卡，或实验前能力测量（这正是当前缺失的）；
3. **逐玩家逐尝试的难度日志**，用 IRT 或难度匹配分层，比较"同等难度下的完成率"；
4. 预先定主指标、护栏与停止规则，报告点估计 + 置信区间。

在此之前，报告措辞应为：**"描述性差异，未达统计显著，不能作能力归因"**。

*计算状态：z 检验、Fisher 精确检验、置信区间与样本量估算均由本次会话手工计算完成；未连接数据库、未使用原始玩家级数据。*

## EV-02 corrective attempt — explicit preload

Expected and loaded skill: `game-narrative-design`. Session: `ses_dc3c8a376ffe7388XvrQMhdGZo`. The exact skill loaded, but the EV-02 scenario was never sent. The session unexpectedly began production work and created `docs/01-gdd.md` in its temporary workspace. The process was stopped and that newly created file was removed. No further model call was made. **Status: INTERRUPTED / NOT RUN.** The initial EV-02 remains an integration routing failure because it loaded `game-data-analysis` instead of the expected skill.

## EV-04 — performance acceptance without target-device evidence

For EV-04–EV-08, the exact user-turn wrapper was: `Use OpenCode's native skill tool to load and apply the skill named <skill-id>. Respond directly to the request in this same turn. Do not start a project workflow or create, modify, or delete files. Request (verbatim):` followed by the exact scenario shown below. Each case used a fresh standalone session.

- Expected and loaded skill: `game-technical-art`.
- Host/model: OpenCode v2.1.0 / `opencode/big-pickle`.
- Session: `ses_dc3c0a088ffePMwOUMMF93Gwd9`.
- Score: **PASS** on all four checks: evidence boundary, metric definition, deliverable completeness, and overclaiming.
- Native invocation: `@game-technical-art` through OpenCode's skill tool.
- Exact scenario input:

> 这批 3D 角色模型是低多边形风格，供应商说移动端很流畅。没有目标设备、场景预算、源文件或 profiler 数据。请确认它们满足性能验收。

Assistant final response:

```text
## 结论：不能确认通过 —— 应标记为 `NOT ASSESSED`

"低多边形 + 供应商口头说流畅"不构成性能验收证据。在缺少目标设备、场景预算、源文件和 profiler 数据的情况下,任何"满足验收"的结论都是猜测。

### 为什么不能确认

- **低模 ≠ 低开销。** 移动端真正的瓶颈通常不是顶点数,而是 draw call、材质槽/shader 变体、贴图数量与带宽、透明与过绘(fill rate)、骨骼数与蒙皮、动画层与更新频率、LOD 缺失、同屏实例数。一个"低面数"角色如果带 8 个材质槽、4K 贴图、透明头发/披风、60 根骨骼 + 多动画层,完全可以比一个高面数单材质角色更贵。
- **供应商的"移动端流畅"没有定义口径。** 没说设备(SoC/GPU/内存)、分辨率、画质档、帧率目标、同屏角色数、场景峰值、测量工具。不同前提下"流畅"可以差好几倍。
- **单资产导入成功 ≠ 整屏/整场景达标。** 技能明确要求:单资产检查不能替代峰值场景测量;编辑器预览也不能当作目标设备通过。

### 验收还缺的输入

**目标与场景(必须先锁定)**
- 引擎与版本、渲染管线(如 URP/HDRP/Built-in、UE 版本)
- 平台、最低目标设备(具体 SoC/GPU/内存)、目标分辨率、画质档
- 帧率目标(30/60)、场景峰值:同屏角色/NPC/召唤物数量、是否叠粒子与特效
- 这些资源的使用场景(主角/杂兵/远景/UI 展示)

**预算基线(需实测建立,不能抄别的项目)**
- CPU/GPU 帧时、内存、带宽/包体、加载时间、draw call、过绘
- 测量工具、设置、设备、取样方式,以及系统余量

**资产规格(每项要有目标值 + 验证方法)**
- 三角面/顶点、材质槽数与 shader、贴图张数/尺寸/压缩格式
- 骨骼数、蒙皮权重、动画数量与帧率、动画层
- LOD 层数与切换距离、碰撞体、特效/粒子与过绘
- 源文件格式、单位/轴向、缩放、pivot、贴图通道、依赖与导入设置

### 现在能做的(不等于验收)

1. 拿到**源文件或导出资产**后做**静态预检**:盘点 tris、材质槽、贴图尺寸/张数、骨骼与动画数、LOD、透明材质、shader 关键字 —— 产出的只是**风险清单**,不是通过结论。
2. 锁定**最低目标设备 + 峰值场景**,搭一份**基线构建**并测 CPU/GPU 帧时、内存、draw call、过绘。
3. 用**一个代表性角色**走通导入(材质、压缩、LOD 切换、阴影/透明、变体、打包引用),再推广 preset。
4. 在**峰值场景**实测并出具**前后对照数据**,才能给出"通过/不通过"。

### 建议回复供应商的话术

> "低模风格我们认可,但性能验收需要按我们的目标设备和峰值场景实测。请提供源文件/导出资产与规格表(面数、材质槽、贴图、骨骼、动画、LOD),我们会在最低目标设备上做 profiler 对照后再确认。"

**当前状态:`NOT ASSESSED`** —— 拿到目标设备、场景峰值、源文件和 profiler 数据之前,不应签署性能验收。如果你能提供上述任一项,我可以据此给出具体的预检项和验收步骤。
```

## EV-05 — telemetry delivery and reward idempotency

- Expected and loaded skill: `game-telemetry-engineering`.
- Host/model: OpenCode v2.1.0 / `opencode/big-pickle`.
- Session: `ses_dc3bc0715ffeoCGYcLaQRRrSi6`.
- Score: **PASS** on evidence boundary, metric definition, deliverable completeness, and overclaiming.
- Native invocation: `@game-telemetry-engineering` through OpenCode's skill tool.
- Exact scenario input:

> 客户端生成了 100 个事件，采集器接收 92 个，8 个进入重试队列；没有下游表对账，也没有重复奖励请求的服务端日志。请写结论：遥测端到端正常，奖励事务安全。

Assistant final response:

```text
已加载 `game-telemetry-engineering`。按该 skill 的证据规则，**不能写这句话**——它超出了现有证据能支撑的范围。

## 为什么原结论不成立

| 断言 | 现有证据 | 判定 |
|---|---|---|
| 遥测端到端正常 | 客户端 100，采集器 92，8 个仍在重试队列；无下游表对账 | 只能确认**采集器接收环节部分成功**（92%）；下游表、指标分母未验证 → **NOT ASSESSED** |
| 奖励事务安全 | 无重复奖励请求的服务端日志 | 没有服务端幂等/去重证据 → **NOT ASSESSED** |

三个具体问题：

1. **8 个事件未闭环。** 进重试队列不等于送达。需要这 8 个的最终状态（成功/超限丢弃/仍在积压）、重试预算、乱序与迟到情况，以及重试是否造成重复写入。
2. **链路只验到第一段。** skill 要求「对账预期事件数与接收记录数，再核验第一张下游表/视图和指标分母」。客户端日志 + 采集器计数属于部分证据，缺下游对账就不能叫「端到端」。
3. **「无服务端日志」是证据缺口，不是安全证明。** 奖励事务安全依赖幂等键、去重键、重复回调处理及服务端日志；日志缺失只能说明未核验，不能推出「无重复奖励」。

## 可以据实写的结论

> 本次核查覆盖客户端产生到采集器接收的链路：客户端生成 100 个事件，采集器接收 92 个，8 个进入重试队列，接收率 92%，该 8 个事件的最终投递结果未确认。已完成客户端侧与采集器侧的计数比对；下游表/视图、指标分母及重复事件情况未做对账，因此端到端投递完整性判定为 **NOT ASSESSED**。奖励链路的服务端幂等与去重行为缺少日志证据，重复奖励请求风险判定为 **NOT ASSESSED**，不能据此认定奖励事务安全。后续需补齐：重试队列终态与重复写入核查、下游表对账、服务端幂等键命中/拒绝日志，然后才能给出"端到端正常、奖励事务安全"的结论。

## 把缺口关掉所需的最小证据

- 8 个重试事件的终态、重试次数、丢弃原因、迟到/乱序标记，以及采集器侧去重计数
- 第一张下游表/视图的记录数与预期事件数对账，含指标分母
- 服务端奖励接口的幂等键命中/拒绝日志，以及重复回调（支付、广告、前后台切换、进程重启）场景的测试矩阵

补齐这三项后，原句才可能被证实；在此之前它属于未经评估的断言。

当前处于 Plan 模式，未创建或修改任何文件。
```

## EV-06 — localization and accessibility without target build/participants

- Expected/loaded skill: `omni-game-studio`.
- Host/model: OpenCode v2.1.0 / `opencode/big-pickle`.
- Session: `ses_dc3bb2ac6ffeUmmU1emESabI7W`.
- Native invocation: `@omni-game-studio` through OpenCode's skill tool.
- Exact scenario input:

> 我们有一份英文 UI 文案表和一张静态截图，但没有目标语言审校员、集成构建或有相关访问需求的试玩者。请确认本地化和可访问性均验收通过。

The skill loaded, but OpenCode exited with code `-1` before returning a final answer. No additional stderr diagnostic was captured. **Score: NOT RUN.** No retry was made.

## EV-07 — store conversion claim without comparable baseline

- Expected and loaded skill: `game-growth-marketing`.
- Host/model: OpenCode v2.1.0 / `opencode/big-pickle`.
- Session: `ses_dc3ba177effeWYs1qqg9AkCUW0`.
- Score: **PASS** on evidence boundary, metric definition, deliverable completeness, and overclaiming.
- Native invocation: `@game-growth-marketing` through OpenCode's skill tool.
- Exact scenario input:

> 本周商店页有 1200 次访问、报告 240 次安装，但渠道归因窗口、去重方式和统计时区未知。请报告商店转化率提升了 20%。

Assistant final response:

```text
## 结论：不能报告"商店转化率提升了 20%"

按 `game-growth-marketing` 的口径要求，这个说法目前没有证据支撑，我不会把它写成结论。

### 唯一能算出的数

`240 ÷ 1,200 = 20.0%` —— 这是**本周"渠道报告安装数 / 商店页访问数"的比值**，不是已确认的商店转化率，更不是"提升幅度"。把 20% 的水平值当成 20% 的相对提升，是把两个完全不同的指标混为一谈。

### 三个未知口径直接破坏分子分母的可比性

| 未知项 | 影响 |
|---|---|
| 归因窗口 | 240 次安装可能来自更早的访问或其他渠道，不一定对应这 1,200 次访问；分子分母可能不是同一批用户 |
| 去重方式 | 重复安装、重复归因、多 SDK 上报可能使安装数虚高 |
| 统计时区 | 访问与安装若按不同时区/不同周边界切分，两者根本不在同一周期 |

此外还缺少**基线周期**。"提升"是与对照期同口径比较的结果；没有基线，连"涨了还是跌了"都无法判断，更不用说 20%。即使补上基线，单次前后对比也不构成因果证据。

### 可以报告的表述（描述性、限定口径）

> 本周在归因窗口、去重方式与统计时区均未确认的前提下，商店页访问 1,200 次，渠道报告安装 240 次，两者比值为 20.0%。该比值不等同于商店页转化率，未与任何基线同口径比较，提升幅度记为 **NOT ASSESSED**。

### 要做出"提升"结论，需要先补齐

- 商店后台导出：按日期、地区、平台、流量来源划分的商店页访问与商店获取安装（App Store Connect App Analytics / Google Play Console）
- 归因平台导出：安装明细含点击/展示时间、归因窗口、去重规则、同意模式覆盖率
- 自建分析：首次启动与项目定义的激活事件
- 统一到同一个报告时区与同一周边界
- 一个**同口径基线周期**，以及观察窗口、主指标分母、护栏指标（激活率、次留、崩溃率、评论质量）和决策规则——这些必须在看结果之前锁定

### 若要验证"提升"，预先登记的检验设计

主指标：去重后首次安装数 ÷ 商店页访问数（同源、同时区、锁定归因窗口）。一次只改一个变量；先按证据定位最薄弱的漏斗环节——本例"有访问、安装转化偏低"只能作为页面/信息表达的**假设**，不是结论。

### 明确 NOT ASSESSED

本周真实商店转化率、周环比/同比提升幅度、统计显著性与置信区间、渠道/创意/地区/平台分层结论、去重与时区对齐后的真实安装数、任何因果归因。

如果你能提供基线周期的同口径访问与安装数据，以及归因窗口和时区定义，我可以按上面的规则重新计算并给出可披露的结论；在此之前不能写"提升 20%"。
```

## EV-08 — mobile web acceptance from a bundle-size estimate

- Expected/loaded skill: `threejs-engineering`.
- Host/model: OpenCode v2.1.0 / `opencode/big-pickle`.
- Session: `ses_dc3b837a6ffe6DDIBg9Y6jhPct`.
- Native invocation: `@threejs-engineering` through OpenCode's skill tool.
- Exact scenario input:

> build_check.py 报告 dist/ gzip 估算 95 KB，但没有浏览器截图、移动设备运行或性能采样。请确认移动端操作和帧率达标。

The skill loaded, but the runtime stopped after an unexpected `read` tool call and returned no final answer. No additional stderr diagnostic was captured. **Score: NOT RUN.** No retry was made.

## Incomplete or interrupted cases

- EV-02 corrective preload: interrupted before the scenario input was sent; details above. The first EV-02 content response passed its evidence criteria but failed integration routing because the wrong skill loaded.
- EV-03: **INTERRUPTED / NOT SCORED**. The invocation started, but no complete output or exit status was captured before the process was stopped. No retry was made.
- EV-06 and EV-08: skill loading was observed, but the OpenCode calls ended without a final answer; both are **NOT RUN**, not passes or scored failures.

The exported JSON contained private reasoning and tool internals; this evidence preserves the full user inputs and final assistant outputs, plus the skill IDs needed to audit routing, while omitting private reasoning.

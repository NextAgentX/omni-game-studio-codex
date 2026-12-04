# Omni Game Studio

[English](README.md) | [简体中文](README.zh-CN.md)

[![GitHub stars](https://img.shields.io/github/stars/NextAgentX/omni-game-studio-codex?style=social)](https://github.com/NextAgentX/omni-game-studio-codex/stargazers) [![Issues](https://img.shields.io/github/issues/NextAgentX/omni-game-studio-codex)](https://github.com/NextAgentX/omni-game-studio-codex/issues) [![CI](https://github.com/NextAgentX/omni-game-studio-codex/actions/workflows/ci.yml/badge.svg)](https://github.com/NextAgentX/omni-game-studio-codex/actions/workflows/ci.yml)

**Omni Game Studio 是面向多种 AI 编程 Agent 的实用型游戏制作工具集。** 它把策划、工程、美术、音频、测试、发行等专业工作整理成可调用的技能、可选角色提示词、工程模板、文档模板和制作脚本，支持 **Cocos Creator、Unity、Godot、Unreal Engine 5，以及浏览器原生 Three.js 游戏开发**，另附一条可选的**软著申报能力线**，用于游戏做完后的确权与上架资质。

你可以让它处理现有游戏中的单项任务，也可以从一个想法开始推进完整制作流程。它会沿用项目当前引擎和阶段，不会要求已有项目从零建档。

### 项目目标

游戏制作跨越策划、程序、美术、音频、QA 和发行。通用编程助手可以处理其中许多工作，但团队仍需要清楚的交接方式、引擎专属建议，以及区分“计划写完”和“游戏实际可运行”的验证流程。

Omni Game Studio 将这些分工明确的工作流适配到 Codex 等支持的 Agent 宿主，帮助把需求落实成可评审文档和真实项目改动，同时由开发者决定范围、工具和发行方案。对于已有项目，先从当前引擎和代码库出发，不强制替换成模板。

### 包含内容

- **33 个技能：** 28 个游戏制作技能（编排、玩法与经济设计、引擎工程、浏览器原生 Three.js、技术美术、资源制作、QA、社区运营、本地化、UA/ASO、发行、联网、在线后端、遥测、账号安全、可访问性、微信小游戏运营与数据分析）+ 5 个软著申报技能。
- **25 个可选角色：** 21 个游戏角色（Cocos、Unity、Godot、Unreal、美术、技术美术、音频、叙事、经济、联网、在线后端、遥测、账号安全、可访问性、QA、发行、微信小游戏运营、数据分析、本地化、增长营销、社区运营）+ 4 个软著申报角色。
- **16 个 Python 脚本：** AI 媒体适配、资源制作、manifest、构建、运行留证、音频、流程状态，以及 3 个软著材料检查脚本。
- **27 份文档模板：** 23 份制作文档（含路线图、Sprint 复盘、G1–G5 里程碑评审、数据分析、经济平衡、技术美术与 3D 资产验收、多人联网、本地化、UA/ASO、社区运营、可用性试玩、遥测、在线后端、账号安全、可访问性和微信小游戏运营）+ 4 份软著申报模板（说明书与申请表、自评表、HTML 指导报告、FAQ）。
- **项目模板：** 3 个引擎模板（Godot 4、Unity、Cocos Creator 3.x）+ 1 个浏览器原生 Three.js/Vite 网页模板；Unreal Engine 5 起步模板暂未提供。Three.js 路线不是第四个游戏引擎，也不是现有引擎的 Web 导出。

#### 技能分组

| 范围 | 技能 |
|---|---|
| 总编排与制作流水线 | `omni-game-studio`、`game-production-pipeline` |
| 设计 | `game-narrative-design`、`game-economy-design`、`game-art-direction`、`game-audio-design` |
| 引擎与浏览器工程 | `cocos-engineering`、`unity-engineering`、`godot-engineering`、`unreal-engineering`、`threejs-engineering` |
| 美术、技术美术、动效、音频与本地化 | `game-art-production`、`game-technical-art`、`game-animation-production`、`game-audio-production`、`game-localization` |
| QA、平台、在线、安全、可访问性、运营与数据 | `game-qa-testing`、`multiplatform-release`、`game-release-liveops`、`game-networking-design`、`game-online-backend`、`game-telemetry-engineering`、`game-account-security`、`game-accessibility`、`game-community-operations`、`game-growth-marketing`、`wechat-minigame-operations`、`game-data-analysis` |
| 软著申报 | `copyright-filing`、`software-name-checker`、`copyright-material-kit`、`copyright-risk-audit`、`copyright-filing-guide` |

### 制作流程

制作流水线围绕项目里程碑推进，每个门禁都应有对应证据：

1. **G1——立项与 Go/No-Go：** 明确目标玩家、核心体验、范围、风险和待验证假设。
2. **G2——原型与垂直切片：** 在目标引擎中验证核心循环，并集成一个范围小但可玩的切片。
3. **Production Sprint：** 设定可验收目标，集成策划、程序、美术和音频产出；评审可玩构建、测试、反馈和后续工作。
4. **G3——Alpha：** 功能完整，跟踪剩余问题和阻塞项。
5. **G4——Beta：** 内容锁定，集中修复和验证；增加功能时要明确记录影响并重新评审。
6. **G5——Gold 与发行：** 评审发行候选版本、平台检查、构建证据和发布方案。
7. **上线后运营：** 将玩家反馈、稳定性和业务指标回写到下一版本 backlog。

七个文档阶段（`brief`、`gdd`、`tech`、`art`、`audio`、`qa`、`release`）管理制作工件，不能代替 G1–G5 评审。`omni_state.py` 只检查文档结构和 TODO，不会验证真实可玩构建、测试结果、设备兼容性或发行审批。

### 软著申报能力线

游戏做完只是「能上线」，确权之后才是「能保护、能上架、能维权」。`copyright-filing` 技能按四段 SOP 编排：**Phase 0** 确认软件目录 / 全称与版本号 / 著作权人 → **Phase 0.5** 名称查重并锁死（不可跳过，锁死后源程序文档页眉、说明书封面、申请表三处逐字一致）→ **Phase 1** 材料串行生成 → **Phase 2** 风险体检与小白指导双线并行 → **Phase 3** 汇编交付（能交了吗 / 交什么 / 怎么交 / 红线原文一条不省略）。按 W1–W7 工作流路由，也支持单角色直调。

配套 4 个技能：`software-name-checker`（13 项命名规则 + 六渠道核查 + 三档结论）、`copyright-material-kit`（60 页 × 每页 50 行源程序文档、说明书、申请表、材料清单）、`copyright-risk-audit`（12 项风险红黄绿分级 + 提交前自评表 + 红线）、`copyright-filing-guide`（单文件 HTML 小白指导报告 + FAQ）。

三个脚本均为零第三方依赖（只用标准库、不联网、不需要 API key）：

```bash
python scripts/copyright_name_check.py --name "星轨塔防游戏软件" --version V1.0 --industry 游戏 --json
python scripts/copyright_source_doc.py --root . --name "星轨塔防游戏软件" --version V1.0 --out copyright-out/源程序文档.txt
python scripts/copyright_audit.py --root copyright-out --name "星轨塔防游戏软件" --version V1.0
```

模板在 `templates/copyright/`：说明书骨架与申请表字段、提交前自评表、单文件内联 CSS 的 HTML 指导报告、常见问题。

边界要如实说清：软著登记是**形式审查**，中国版权保护中心不比对名称是否已被他人登记，查名称不是为过审，而是避免「拿到证书后产品不能叫这个名字」，真正的墙在商标和应用商店。脚本只做静态检查，产物是分页文本与 HTML、需转 PDF 后提交，不替代六渠道人工核查与官方审查，不承诺过审、不替用户做法律判断。Codex 没有 WorkBuddy 的团队运行时工具，协作以流程契约表达而非工具调用。

### 快速开始

#### 环境要求

- 支持 Git 插件市场的 Codex CLI。
- Python 3.9+，用于运行插件脚本。
- Pillow：图片处理、精灵表切帧、图集打包和部分资源检查需要；三个软著脚本不需要。
- 只有选择直接 API 适配器时才需要 `OPENAI_API_KEY` 或 `ELEVENLABS_API_KEY`。Codex 会话原生工具的配置要求可能不同。

#### 安装

按 [INSTALL.md](INSTALL.md) 从 GitHub 插件市场直接安装 `omni-game-studio`，并从仓库在线升级；也可选择本地克隆安装。指南包含 Windows 和类 Unix 命令、从本地市场迁移的方法、可选专业角色、媒体生成配置，以及会话工具与 API 凭证的区别。

#### Agent 宿主与集成

适配器注册表目前有 19 个安装目标：

| 集成方式 | Agent 宿主 |
|---|---|
| 现有 Codex 插件 | Codex App、Codex CLI（两个独立安装目标） |
| 原生插件、扩展或包 | Claude Code、Antigravity、Cursor、Devin CLI、Factory Droid、Gemini CLI、GitHub Copilot CLI、Grok Build CLI、Kimi Code、Pi、Qwen Code、Hermes Agent、Muse（Muse Code） |
| 原生 Skills 或项目配置 | OpenCode、DeepSeek Harness（DSH）、腾讯 WorkBuddy、TRAE IDE |

当前证据状态：18 个目标为 **packaged**；OpenCode 在干净的 v2.1.0 会话中发现并加载了技能，状态为 **install-verified**。目前没有目标达到 **behavior-verified**。`packaged` 只表示适配包可以构建，不代表已验证它能在所有宿主中被发现或正常工作。WorkBuddy 目前只提供逐个导入的 Skills；Expert 和 Expert Team 暂缓。各宿主能力与限制见[适配器矩阵](adapters/README.md)，厂商能力边界见[兼容性研究](docs/research/agent-platform-compatibility.md)。

集成一个宿主时，先在[`适配器注册表`](adapters/targets.json)选择 target ID。Codex App 和 Codex CLI 使用现有 `omni-game-studio` 插件，按 [INSTALL.md](INSTALL.md) 从 GitHub 插件市场或本地安装。其他目标从仓库根目录构建对应宿主包，再按该宿主的适配器 README 和 [INSTALL.md](INSTALL.md) 中的专属步骤安装：

```bash
python tools/build_agent_packages.py --target antigravity --out build/agent-packages-antigravity
```

将 `antigravity` 换成所选宿主的 target ID，并为输出目录使用新路径。只安装该宿主文档列出的文件和位置，然后完成对应的信任、授权、启用和重载步骤。各宿主共享技能内容；原生 Agent、hooks 和 MCP 配置因适配器而异，只在对应文档说明的宿主中提供。集成 WorkBuddy 时，先运行 `python tools/generate_workbuddy_packages.py`，再构建包，并一次导入一个 `skills/<skill-name>/` 目录。

#### 在游戏项目中使用

1. 在 Codex 中打开游戏项目根目录，让它检查真实引擎版本、文件和构建方式。
2. 说明要解决的问题和目标平台；如果是已有项目且引擎不明显，主动注明引擎。
3. 从创意推进完整流程时使用 `omni-game-studio` 或 `game-production-pipeline`；处理单项任务时选择对应引擎或设计技能。
4. 审阅生成的文件和证据。在游戏引擎中实际运行并验证目标平台构建，再判断工作是否完成。

示例请求：

- “用 Godot 4 为 Android 开发一款 2D roguelite，核心循环是探索、战斗、收集和升级，MVP 先做一张地图与三种敌人；请检查现有工程并按 `game-production-pipeline` 推进，先问会阻塞实现的关键问题，再逐阶段开发和留证，未做真实设备、玩家试玩或平台审核的项目标记为 `NOT ASSESSED`。”
- “检查这个 Godot 项目并修复输入问题，不要改变场景架构。”
- “为这个 Unity 游戏规划垂直切片，并列出通过 G2 评审需要的构建证据。”
- “为下一个可玩 Sprint 制定美术和音频制作计划。”
- “帮我走一遍软著申报：先锁名称，再出源程序文档和说明书，最后给风险体检和一份小白指导报告。”

这类一句话请求可以启动完整流水线。助手会先检查项目上下文，能推断的信息先据此推进；缺少会影响选型、范围、合规或验收的决定时再询问。它是流程入口，不代表无需迭代就能自动交付可上架游戏；构建、真机表现、玩家体验和平台审批仍需对应的真实证据。

### AI 美术、动效与音频

插件同时说明 Codex 宿主工具的使用方式，并提供可选 API 适配器。当前会话中是否有原生生成工具，取决于 Codex 环境和账户。

| 资源类型 | 工作流 |
|---|---|
| 图片 | 使用当前可用的 Codex 图像生成/编辑工具，或配置 OpenAI API 后运行 `gen_ai_image.py`。脚本支持图片格式以及特定模型有权限时的 GIF 生成；请查看脚本帮助和当前模型限制。 |
| 动效 | 使用 `game-animation-production` 生成或整理 GIF 和精灵表。`split_sprite_sheet.py` 可以把规则网格图集切成帧并写入时间信息。GIF 不能代替视频导出。 |
| 音效与音乐 | 使用可用的音频生成工具，或配置 ElevenLabs API 后运行 `gen_ai_audio.py`。`gen_sfx.py` 与 `gen_music.py` 可离线程序合成，它们不是 AI 生成。 |
| 资源集成 | 按引擎、平台、包体预算、循环效果和 manifest 处理并检查资源。发布前确认每项服务和生成结果的来源、授权与商用条款。 |

示例命令（在游戏项目目录执行，并按项目资源结构调整路径）：

```bash
# 生成图片：写入运行目录前先备份原始图。
python scripts/gen_ai_image.py --prompt "small blue potion icon, transparent background" --format png --background transparent --out assets/art/potion.png --backup-dir doc/temp

# 把已有精灵表切成动效帧。
python scripts/split_sprite_sheet.py --input raw/run_sheet.png --cols 4 --rows 2 --fps 12 --loop --out-dir assets/animation/run --backup-dir doc/temp/run-frames

# 预览音效请求；该模式不会把请求发送到服务。
python scripts/gen_ai_audio.py sfx --prompt "short bright pickup chime" --duration 1 --out assets/audio/pickup.mp3 --dry-run
```

实际 API 请求可能需要独立密钥、服务权限并产生费用。不要把密钥提交到仓库。生成结果需人工检查后再用于发布。请将原图和中间图保存在项目备份目录中（示例使用 `doc/temp/`）。

### 模板、脚本与检查

`templates/docs/` 包含七个阶段文档，以及十六个按需使用的补充模板：路线图、Sprint/里程碑复盘、数据分析、经济平衡、技术美术与 3D 资产验收、多人联网架构、本地化/LQA、UA/ASO 增长、社区运营、可用性试玩、遥测工程、在线后端、账号安全、可访问性和微信小游戏运营。补充模板不新增阶段门禁。`templates/copyright/` 另有 4 份软著申报模板。三个引擎模板都刻意保持小而清晰：Godot 4 模板可运行，Unity 模板需执行场景生成步骤，Cocos 模板需在编辑器中创建场景；另有一个独立的 Three.js + Vite 网页模板，构建输出为静态 `dist/`，不属于第四个引擎；Unreal Engine 5 起步模板暂未提供，需由 `unreal-engineer` 生成工程骨架。

`scripts/` 包含：

- `omni_state.py`：阶段文档状态与门禁、截图证据校验、会话检查点。
- `gen_ai_image.py`、`gen_ai_audio.py`、`gen_music.py`、`gen_sfx.py`：AI 图片/音频适配及程序音频生成。
- `process_art.py`、`split_sprite_sheet.py`、`pack_atlas.py`、`compress_audio.py`：资源处理。
- `validate_assets.py`、`build_check.py`：资源和构建检查；`--capture` 会把游戏跑起来并留下带哈希回执的截图。
- `gen_placeholder_art.py`：只用于验证资源流程的占位图，不是正式美术。
- `skill_lint.py`：技能文件自身的结构自测。
- `copyright_name_check.py`、`copyright_source_doc.py`、`copyright_audit.py`：软著申报（只用标准库，详见 `scripts/README.md`）。

运行各脚本的 `--help` 查看参数。部分图片工具需要 Pillow，音频压缩可选使用 ffmpeg。更多细节见[脚本说明](marketplace/plugins/omni-game-studio/scripts/README.md)、[模板说明](marketplace/plugins/omni-game-studio/templates/README.md)和[版本记录](OPTIMIZATION.md)。

### 按需能力线

以下能力按项目条件启用，不作为每个游戏的强制前置：

| 能力 | 技能与角色 | 文档工件 | 何时启用 | 最小验证 |
|---|---|---|---|---|
| 在线后端 | `game-online-backend` / `game-backend-architect` | `templates/docs/19-online-backend.md` | 账号、存档、库存、购买、排行榜、远程配置或恢复 | 幂等事务、旧客户端兼容、备份恢复与故障降级 |
| 遥测实施 | `game-telemetry-engineering` / `game-telemetry-engineer` | `templates/docs/18-telemetry.md` | 新增埋点、漏报/重复、离线重试、管道验收 | 客户端事件到采集器和下游表逐项对账 |
| 账号安全 | `game-account-security` / `game-security-engineer` | `templates/docs/20-security-anticheat.md` | 账号、价值资产、交易、竞技排名或欺诈风险 | 伪造/重放/越权拒绝、证据、申诉与处置演练 |
| 可访问性 | `game-accessibility` / `game-accessibility-specialist` | `templates/docs/21-accessibility.md` | 字幕、输入、认知、动态敏感或核心路径无障碍需求 | 设计支持、技术检查和代表性玩家任务分别留证 |
| 微信小游戏运营 | `wechat-minigame-operations` / `wechat-minigame-operator` | `templates/docs/22-wechat-minigame-operations.md` | 微信平台上线、分享承接、审核拒绝或版本运营 | 当前官方规则、候选包、后台材料和回滚证据 |

机器可读清单位于 <code>capabilities/capabilities.json</code>；其中 <code>optional_capabilities</code> 目前只追踪 v3.7.0 新增的五条可选能力，不是全部工作流的路由总表；文件中的数量是全仓统计，仓库自检会核对所列技能、角色和模板及计数。<code>verification_evidence</code> 指向证据收集模板，不是已完成的运行回执。清单只证明仓库存量；NOT ASSESSED: repository inventory only; deployed services, collectors, devices, representative players, builds, and platform approval require target-project evidence。

### 仓库自检

CI 校验的是仓库本身，不是你的游戏。以下三条命令本地与每次推送执行的是同一套：

```bash
python tools/validate_repo.py                  # 清单、插件清单、引用路径、脚本语法
cd marketplace/plugins/omni-game-studio
python scripts/skill_lint.py                   # SKILL.md 结构与引用解析
python -m unittest discover -s tests -v        # 脚本回归测试
```

`validate_repo.py` 无第三方依赖，专查会让市场安装失败的问题：市场清单能否解析到真实插件目录、`plugin.json` 必填字段与 semver、界面图资源是否存在、`SKILL.md` frontmatter 的 `name` 是否与目录一致、`references/` 死链、子代理 TOML 字段、能力清单与 README 数量漂移，以及误提交的 API 密钥。`skill_lint.py` 按 `PASS` / `WARN` / `FAIL` / `NOT ASSESSED` 四值打分，没评估就说没评估，不假装通过。

打 `vX.Y.Z` 标签会触发发布流程：重跑全部检查，标签与 `plugin.json` 版本不一致时拒绝发布，并把 `omni-game-studio-X.Y.Z.zip` 与 `SHA256SUMS.txt` 附加到 GitHub Release。

### 能力边界与验证

- 一句话可以启动 `game-production-pipeline`，但不会自动消除需求澄清、Sprint 迭代和人工评审；本插件也不是托管游戏引擎。
- 文档完成或脚本检查通过，不证明游戏好玩、可运行、性能达标或通过平台审核。
- 发布前实际运行构建和测试，在游戏中检查生成资源，并验证目标设备与平台行为。
- AI 模型权限、API 功能、价格和使用条款取决于服务商与账户；商用前请核对当前条款。
- 当前动效流程侧重 2D，不能替代完整的 3D 建模、绑定或视频制作流水线。
- 软著脚本产出的是分页文本与 HTML，需转 PDF/DOCX 后提交；它们是静态检查，不构成法律意见，也不保证登记通过。

### 参与贡献

欢迎贡献引擎技能、文档、制作脚本、资源校验和平台适配内容。

1. 先搜索[现有 Issues](https://github.com/NextAgentX/omni-game-studio-codex/issues)，或提交新问题并说明引擎/版本、目标平台、预期行为和复现步骤。
2. Fork 仓库并让每个 Pull Request 聚焦一个主题，写清问题、改动和引擎/平台兼容影响。
3. 脚本改动运行 `python tools/validate_repo.py` 和上述插件测试命令；技能和文档改动运行 `python scripts/skill_lint.py`，检查引用死链与 frontmatter 漂移。
4. Pull Request 中列出实际执行过的检查和仍未验证的部分。若提交 AI 生成资源，请注明来源与授权信息。

### 支持项目

如果 Omni Game Studio 帮你节省了时间，欢迎支持项目维护和后续开发：

#### 请我喝杯咖啡

使用支付宝或微信扫码，自愿支持项目。每一份支持都非常感谢。

<p align="center">
  <img src="donate-alipay.jpg" alt="支付宝支持二维码" width="240" />
  &nbsp;&nbsp;&nbsp;
  <img src="donate-wechat.png" alt="微信支付支持二维码" width="240" />
</p>
<p align="center">支付宝　　　　　　　　微信支付</p>

#### 点亮 Star 并分享

如果你觉得项目有用，欢迎在 GitHub [点亮 Star](https://github.com/NextAgentX/omni-game-studio-codex/stargazers)，也可以分享给其他游戏开发者。

### 仓库结构

```text
marketplace/   Codex 插件市场和 Omni Game Studio 插件
subagents/     可选的专业角色配置
tools/         仓库校验脚本（CI 与手动执行共用）
.github/       CI 流程、发布流程、Issue 与 PR 模板
requirements-ci.txt  仅测试用的依赖（Pillow）
donate-alipay.jpg / donate-wechat.png  项目支持二维码
INSTALL.md     安装和 AI 资源指南
OPTIMIZATION.md 版本更新记录
```

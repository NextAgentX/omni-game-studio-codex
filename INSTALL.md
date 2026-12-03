# Omni Game Studio v3.7.1 安装与 AI 素材使用

本仓库支持通过 GitHub 插件市场在线安装和升级，也保留本地市场安装方式；包含 33 个技能（28 个游戏制作 + 5 个软著申报）、16 个脚本、27 份文档模板（23 份制作文档 + 4 份软著模板）、三个游戏引擎起步模板，以及 25 个可选角色配置。本地化、UA/ASO、多人网络、在线后端、遥测、账号安全、可访问性、微信小游戏运营、经济平衡、技术美术、社区运营和可用性试玩等专项按项目需求启用，不新增强制阶段门禁。Unreal Engine 5 有独立技能与角色，但暂未提供起步模板，需由 `unreal-engineer` 生成工程骨架。插件不会自带 API 凭证或保证模型调用额度。

v3.6.0 新增的「软著申报能力线」是可选的独立分支：游戏做完要确权、上架要资质时，用 `copyright-filing` 技能走名称锁死 → 材料生成 → 风险体检 / 小白指导双线并行 → 汇编交付。相关角色（`copyright-filing-lead`、`copyright-material-smith`、`copyright-risk-auditor`、`copyright-guide-designer`）与游戏角色并列，均为可选安装。三个软著脚本只用 Python 标准库，不需要 API key、也不联网；产物是分页文本与 HTML，需按提示转 PDF 后再提交。软著登记是形式审查，脚本只做静态检查，不替代人工核查与官方审查。

制作流程补充模板还包括 `10-data-analysis.md` 至 `22-wechat-minigame-operations.md`，用于运营分析、设计期经济账、技术美术与 3D 资产验收、多人联网、本地化/LQA、UA/ASO、社区运营、可用性试玩、遥测实施、在线后端、账号安全、可访问性和微信小游戏运营。它们按需使用，不替代真实服务事务、事件采集、构建、玩家测试、目标设备验证、后台数据或项目签核。

## 在线安装（推荐）

无需克隆仓库或手动复制文件。Codex CLI 可直接从 GitHub 跟踪插件市场：

```bash
codex plugin marketplace add NextAgentX/omni-game-studio-codex --ref main
codex plugin add omni-game-studio@omni-game-studio-plugins
codex plugin list
```

Windows PowerShell 使用相同命令。安装后重新打开 Codex 会话，让新技能生效。

### 在线升级

发布新版本后，先刷新 GitHub 市场，再移除并重新安装插件以刷新本地缓存（当前 Codex CLI 没有单独的 `plugin update` 子命令）：

```bash
codex plugin marketplace upgrade omni-game-studio-plugins
codex plugin remove omni-game-studio@omni-game-studio-plugins
codex plugin add omni-game-studio@omni-game-studio-plugins
codex plugin list
```

重新安装会读取 GitHub 上最新的插件版本。若 Codex 正在运行，请重启 Codex 或新开会话。也可在 Codex 插件目录中刷新 `Omni Game Studio Plugins` 市场后安装最新版本。

### 从旧本地市场迁移

如果此前通过本地文件夹安装，先移除旧的插件注册和市场注册，再添加 GitHub 市场。该操作不会删除你的本地市场源文件：

```bash
codex plugin remove omni-game-studio@omni-game-studio-plugins
codex plugin marketplace remove omni-game-studio-plugins
codex plugin marketplace add NextAgentX/omni-game-studio-codex --ref main
codex plugin add omni-game-studio@omni-game-studio-plugins
```

若当前 Codex 环境尚不支持 Git 市场，可继续使用下方本地安装方式。仓库的 `subagents/*.toml` 提供 25 个可选角色配置，可按需安装到 `~/.codex/agents/`；插件发布 ZIP 只包含插件目录，因此角色文件需从仓库单独获取。没有这些角色时技能和模板仍可直接使用。

## 插件文件与可选角色

插件安装会同步 `skills/`、`templates/`、`scripts/`、`capabilities/capabilities.json` 等文件。仓库根目录的 `subagents/*.toml` 是 25 个可选角色配置，不会随插件 ZIP 自动安装；需要时按角色清单复制到 Codex agents 目录。技能、模板和能力清单不依赖这些角色即可使用。

## 本地安装（备用）

将 `marketplace/` 完整复制到本机本地市场目录，例如 `~/.codex/local-marketplaces/omni-game-studio-plugins/`（目标目录下应直接有 `.agents/` 和 `plugins/`），然后注册并安装：

```bash
codex plugin marketplace add ~/.codex/local-marketplaces/omni-game-studio-plugins
codex plugin add omni-game-studio@omni-game-studio-plugins
codex plugin list
```

## Agent 宿主适配包

仓库为 19 个安装目标提供包；Codex App 与 Codex CLI 是独立目标。完整矩阵、逐宿主官方能力边界和状态见[适配器目录](adapters/README.md)与[兼容性研究](docs/research/agent-platform-compatibility.md)。以下 13 个扩展宿主的完整操作步骤集中在本节。宿主安装与运行时行为没有 transcript 证据时均标为未验证；`packaged` 只表示可构建。

共同构建约定：从仓库根目录运行命令，`build/` 下每次使用新的输出路径。更新依照各宿主指示替换/重装；卸载只移除明确列出的包资源，不触碰用户文件。检查项确认宿主已发现目标资源即可；这不构成行为验证。

### Antigravity

构建：`python tools/build_agent_packages.py --target antigravity --out build/agent-packages-antigravity`。CLI 安装：`agy plugin install ./build/agent-packages-antigravity/antigravity/omni-game-studio`。包根 `build/agent-packages-antigravity/antigravity/omni-game-studio/` 含 `plugin.json`、技能文件 `skills/<name>/SKILL.md`、`agents/*.md`、脚本、模板和 references。App/独立 IDE 将此插件目录复制至项目 `.agents/plugins/` 或全局 `~/.gemini/config/plugins/`。本仓库未建立 Antigravity 最低版本边界；安装前请核对[官方插件文档](https://antigravity.google/docs/build-plugins)及当前 `agy --help`。

检查 `agy plugin list`、`agy agents` 或 UI 的 Customizations。技能由描述路由；角色是带六工具 allowlist 的 delegate-only subagents，运行受宿主沙箱约束。包不含 hooks 或 MCP；manifest 中的可选配置不随 payload 提供。CLI 更新先 `agy plugin uninstall omni-game-studio` 再安装新包；卸载使用同一 uninstall 命令。UI 安装通过删除目标插件目录卸载。信任与沙箱授权由用户在宿主管理。

### Cursor

Cursor 2.5 起有 marketplace 插件。构建：`python tools/build_agent_packages.py --target cursor --out build/agent-packages-cursor`；本地包根为 `build/agent-packages-cursor/cursor/omni-game-studio/`。将该目录复制到 `~/.cursor/plugins/local/omni-game-studio` 并重载 Cursor。确认插件设置中出现 Omni Game Studio、技能和可用 agents。技能位于 `skills/<name>/SKILL.md`；`agents/*.md` 支持原生委派。可选 hooks 与 MCP 配置不在包内，MCP 仍受 Cursor 权限和团队设置控制。

更新时替换该安装目录并重载；卸载时删除该目录。`/add-plugin` 只用于已发布的 marketplace 条目，本地包未发布市场。插件信任/启用由宿主控制。

### Devin CLI

构建：`python tools/build_agent_packages.py --target devin-cli --out build/agent-packages-devin-cli`。先按需登录 `devin auth login`，再运行 `devin plugins install --local ./build/agent-packages-devin-cli/devin-cli/omni-game-studio`。该命令链接当前机器的目录；保持包目录存在。技能通过 `/omni-game-studio:<skill>` 调用；角色仅在本地 Devin CLI/Desktop 加载；可选 hooks 是 best-effort/fail-open，MCP 可另行配置（CLI OAuth 使用 `devin mcp login`），本包不带 hooks/MCP。

技能文件位于已安装插件根目录 `skills/<name>/SKILL.md`。检查新会话能列出插件及技能。更新本地链接包时重建/替换 payload 后开新会话；仓库源包可用 `devin plugins update omni-game-studio`。卸载用 `devin plugins uninstall omni-game-studio`。Enterprise policy 可禁用 CLI 插件；按宿主登录/策略提示处理授权。本仓库未建立 Devin CLI 最低版本边界；安装前请核对[官方插件文档](https://docs.devin.ai/cli/extensibility/plugins/overview.md)及当前 `devin plugins --help`。

### Factory Droid

构建：`python tools/build_agent_packages.py --target factory-droid --out build/agent-packages-factory-droid`。保持输出目录名 `omni-game-studio-marketplace`，注册：`droid plugin marketplace add ./build/agent-packages-factory-droid/factory-droid/omni-game-studio-marketplace`；安装：`droid plugin install omni-game-studio@omni-game-studio-marketplace --scope user`。安装后技能文件位于插件根目录 `skills/<name>/SKILL.md`。包根 `.../omni-game-studio-marketplace/omni-game-studio/` 包含 `.factory-plugin/plugin.json`、canonical skills、资源及 native droids。

用 `/plugins` 检查安装/激活，技能通过模型调用，`droids/` 可由 Task 工具委派。可选 hooks/MCP 未打包，组织策略可限制激活。更新：`droid plugin marketplace update omni-game-studio-marketplace` 后 `droid plugin update omni-game-studio@omni-game-studio-marketplace --scope user`。卸载：`droid plugin uninstall omni-game-studio@omni-game-studio-marketplace --scope user`；若 CLI 版本的卸载语法不同，以 `droid plugin --help` 为准。安装与组织策略授权由用户确认。

### Gemini CLI

在允许管理扩展的工作区构建并安装：

```text
python tools/build_agent_packages.py --target gemini-cli --out build/agent-packages-gemini-cli
gemini extensions install ./build/agent-packages-gemini-cli/gemini-cli/omni-game-studio
```

审阅扩展同意提示并重启 CLI。包根包含 `gemini-extension.json`、`skills/<name>/SKILL.md` 与 `agents/*.md`。以 `/skills list` 检查发现，技能激活可能要求同意；agents 是 preview，且需支持 subagents 的版本/设置。可选 hooks、MCP 配置不随包提供；工作区信任限制扩展管理，MCP 受宿主安全设置控制。

更新可 `gemini extensions uninstall omni-game-studio` 后从新构建重装；仓库安装也可 `gemini extensions update omni-game-studio`。卸载用 `gemini extensions uninstall omni-game-studio`。本地开发也支持 link，但本指南使用 install 路径。用户审阅并批准宿主 consent prompt。

### GitHub Copilot CLI

需支持 Agent Plugins 1.0 的 Copilot CLI。构建：`python tools/build_agent_packages.py --target github-copilot-cli --out build/agent-packages-github-copilot-cli`。注册本地市场并安装：

```text
copilot plugin marketplace add ./build/agent-packages-github-copilot-cli/github-copilot-cli/omni-game-studio-marketplace
copilot plugin install omni-game-studio@omni-game-studio-marketplace
```

包根为市场下 `omni-game-studio/`，含 `plugin.json`、canonical skills 与 Copilot CLI 原生 agent profiles。检查插件/市场列表并用 `/agent` 查看 agents。可选 hooks、MCP 不随包提供；组织或 MDM 策略可要求/阻止插件。更新本地目录源后 `/restart` 或新会话；缓存源用 `copilot plugin update omni-game-studio`。卸载 `copilot plugin uninstall omni-game-studio`，移除本地市场时使用 CLI 对应的 marketplace remove 操作。按提示审阅并满足组织策略。

### Grok Build CLI

此布局面向 Terminal UI。本仓库未建立 Grok Build CLI 最低版本边界；安装前请核对[官方插件文档](https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md)及当前 `grok plugin --help`。构建并注册：

```text
python tools/build_agent_packages.py --target grok-build-cli --out build/agent-packages-grok-build-cli
grok plugin marketplace add ./build/agent-packages-grok-build-cli/grok-build-cli/omni-game-studio-marketplace
```

检查包后显式信任安装：`grok plugin install omni-game-studio --trust`。安装后技能文件位于市场目录下 `omni-game-studio/skills/<name>/SKILL.md`。插件根 `omni-game-studio/` 含 `plugin.json`、skills、scripts、templates、references 与 native agents。插件须安装、启用且 trusted 才能使用技能/角色；可选 hooks/MCP 要求启用且信任，本包不包含这些配置。

在 `/plugins` 或 `grok plugin list` 检查；若禁用，审阅后 `grok plugin enable omni-game-studio`。更新：`grok plugin marketplace update omni-game-studio-marketplace` 后 `grok plugin update omni-game-studio`。卸载：`grok plugin uninstall omni-game-studio`；按需另行移除本地市场注册。信任始终由用户决定。

### Kimi Code

Kimi Code CLI 0.31.0 起支持插件 agents。构建：`python tools/build_agent_packages.py --target kimi-code --out build/agent-packages-kimi-code`。安装：`/plugins install ./build/agent-packages-kimi-code/kimi-code/omni-game-studio`。检查 `/plugins`，必要时启用，再 `/reload` 或开新会话。包根含 `kimi.plugin.json`、skills 与 agent profiles；技能需插件启用后以 `/skill:omni-game-studio:<skill>` 调用，显式请求委派。实验性 swarm 不在包内。Hooks 为 beta，MCP 可选但都未打包；组织策略可限制安装/启用。

本地安装会复制到 Kimi 管理目录，更新时从新构建重新安装并 reload；卸载在 `/plugins` 中移除插件。遵循宿主审阅与启用提示。低于 0.31.0 时不可依赖插件 agents。

### OpenCode

构建：`python tools/build_agent_packages.py --target opencode --out build/agent-packages-opencode`。将 `build/agent-packages-opencode/opencode/omni-game-studio/` 的内容复制至项目，合并对应版本配置片段到 `opencode.jsonc`：V1 只用 `opencode-v1.jsonc`，V2 只用 `opencode-v2.jsonc`。skills 目标路径 `.opencode/skills/<name>/SKILL.md`。配置片段的 plugins 为空；这不是插件安装，也不注册可执行工具。角色与 MCP 仍由用户原生配置；无 hooks/MCP payload。

检查技能路径与配置语法，然后重启/重载 OpenCode 查看技能。更新时用新构建覆盖本包文件并重新合并相应版本配置；卸载只删除本包拥有的 `.opencode/skills/` 目录并从 `opencode.jsonc` 移除本包配置。V1 与 V2 插件 API 不兼容，CLI 名称/默认路径可能重叠；选择前核对运行版本。安装为手动文件合并，用户自行审阅与信任。

### Pi

构建并安装：

```text
python tools/build_agent_packages.py --target pi --out build/agent-packages-pi
pi install ./build/agent-packages-pi/pi/omni-game-studio-pi
```

包提供 canonical skills，文件位于安装包根目录 `skills/<name>/SKILL.md`，并附轻量 startup extension；项目级安装要求项目 trust，个人安装使用 Pi package manager。审阅扩展代码后依宿主提示信任项目。检查包/技能在 Pi 中可见。生命周期事件 `session_before_compact`、`session_compact`、`session_compact_failed` 由扩展注册，不改变 compaction。Subagent/task-list 工具是可选 companion packages，本包不含；未安装时 inline 完成并说明不能委派。MCP 配置由用户管理。

更新从已配置 source 重新安装/刷新并重新加载。卸载：`pi remove`，指定安装时配置的 source/package。具体 CLI 参数随 Pi 版本而异，用 `pi --help` 核对。

### Qwen Code

构建并走原生 Qwen extension 路径：

```text
python tools/build_agent_packages.py --target qwen-code --out build/agent-packages-qwen-code
qwen extensions install ./build/agent-packages-qwen-code/qwen-code/omni-game-studio
```

包使用 `qwen-extension.json`，提供原生 skills 与 Markdown agent profiles；审阅文件和安装器 consent 后再启用。更新 `qwen extensions update omni-game-studio`；卸载 `qwen extensions uninstall omni-game-studio`。检查扩展与技能列表、agents 能力是否被当前版本加载。Native hook config、workflows、MCP server 不在包内，hooks/MCP 保持用户单独配置。此包不是 Agent Plugins v1：该 portable route 不会激活 agents、hooks、commands、client namespaces 或 legacy SSE MCP。

### Hermes Agent

构建并先安装为 disabled：

```text
python tools/build_agent_packages.py --target hermes-agent --out build/agent-packages-hermes-agent
hermes plugins install ./build/agent-packages-hermes-agent/hermes-agent/omni-game-studio --no-enable
```

检查原生插件代码与注册信息后，用户明确选择启用：`hermes plugins enable omni-game-studio`。包内技能文件位于插件根目录 `skills/<name>/SKILL.md`，并注册为 namespaced、read-only skills；同时注册 `post_compaction` passive observer。事件在已提交 compaction 后触发且忽略返回值，不能单靠它注入重建上下文。无 agents payload；MCP 由用户配置。使用宿主 skill discovery 检查注册。

更新时重新构建并按 Hermes 的本地插件更新机制重新安装；卸载 `hermes plugins remove omni-game-studio`。Python 插件使用公开注册调用，但要按安装的 Hermes 版本审阅兼容性后再启用；当前未声明版本保证。

### Muse Code

构建：`python tools/build_agent_packages.py --target muse --out build/agent-packages-muse`。先审阅插件和 hook，再用 `/plugins install ./build/agent-packages-muse/muse/omni-game-studio`（或 `muse plugins install`）。检查安装内容；若待批准，用户显式执行 `muse plugins approve omni-game-studio`。

包内技能文件位于插件根目录 `skills/<name>/SKILL.md`，采用 Claude-compatible skills 格式，并附 SessionStart hook。将 `.muse/hooks.json` 和 `hooks/session_start.py` 复制到项目同路径；信任 workspace 并在宿主提示时批准 hook。构建不会启用或批准 hook；hook 在信任后由新会话发现。Hook 运行 `python`，需确保宿主可解析；无 MCP payload。技能、hook 支持会因平台/build rollout 变化；部分 workflow/agent 功能也依赖 rollout。Windows 上使用 PowerShell，session messaging 不可用。

更新重新构建并重新安装插件，按新包替换 hook 文件、重新审核并启动新会话。卸载用 `/plugins` 移除插件，并只删除项目中本包提供的 `.muse/hooks.json` 与 `hooks/session_start.py`。宿主批准和 workspace trust 均由用户控制。

## Codex 桌面评审 hooks

插件为 Codex 桌面配置了本地生命周期 hook，用于给三类证据缺失评审补充输出要求，并在最终答复不合格时最多触发两次自动返修。Hook 脚本位于 `marketplace/plugins/omni-game-studio/hooks/`；它只保存评审类型、重试次数和创建时间，不保存提示词或答复正文。

安装插件后，在 Codex 桌面打开 **Settings → Hooks**（或 composer 中的 **Review hooks**），检查 `omni-game-studio` 的当前 hook 定义并信任后，才会运行。修改 hook 配置或脚本后需要再次审核。受支持的事件和信任规则见[官方 Codex Hooks 文档](https://developers.openai.com/codex/hooks)。

生命周期 hooks 面向本地 Codex 桌面插件；包含 hooks 的插件不能提交到 OpenAI 公共插件目录。达到两次返修上限仍未通过时，Codex 会显示警告，需人工修订；此机制不验证证据真实性，也不保证硬性拒发。`omni_state.py assessment check` 仍可单独用于检查保存的 Markdown 草稿。

## AI 图片和动效

Codex 会话内置的图像生成工具由宿主提供，可直接生成或编辑图像；工具是否可用取决于当前会话。插件还提供 OpenAI Images API 直接调用脚本，需单独设置 `OPENAI_API_KEY`；Codex 对话凭据不会自动充当 API 密钥。

```bash
# 根据实际插件缓存路径调整 PL
PL="$HOME/.codex/plugins/cache/omni-game-studio-plugins/omni-game-studio/3.7.1"
python "$PL/scripts/split_sprite_sheet.py" --input raw/run_sheet.png --cols 4 --rows 2 --frames 8 --fps 12 --loop --out-dir assets/animation/run --backup-dir doc/temp/run-frames
python "$PL/scripts/gen_ai_image.py" --prompt "small astronaut waves, 8-frame animation" --format gif --frames 8 --out assets/animation/wave.gif --backup-dir doc/temp
```

示例假定项目在仓库根目录有 `doc/temp/` 备份目录；新项目需先创建它。OpenAI Images API 脚本要求 `--backup-dir` 且会先写原始图片备份，再复制到运行目录。GIF 依赖模型预览权限，按[官方 Images API](https://developers.openai.com/api/reference/resources/images/methods/generate)的支持模型和画面限制选择帧数。切帧脚本只处理已有图片，不调用生成模型。动画还需检查一致性并导入引擎验证。

## AI 音效和音乐

优先使用会话中已有的音频生成工具，也可用插件的 ElevenLabs HTTP 适配器。接口可能产生费用，账户需开通相关权限；设置环境变量 `ELEVENLABS_API_KEY`，不要将密钥写入项目或聊天。脚本默认不会覆盖已有文件。

```bash
# 先预览，不联网、不计费、不需要密钥
PL="$HOME/.codex/plugins/cache/omni-game-studio-plugins/omni-game-studio/3.7.1"
python "$PL/scripts/gen_ai_audio.py" sfx --prompt "short bright pickup chime" --duration 1 --out assets/audio/pickup.mp3 --dry-run
# 去掉 --dry-run 后才实际请求生成
python "$PL/scripts/gen_ai_audio.py" music --prompt "gentle space exploration" --duration 30 --instrumental --out assets/audio/main.mp3
```

参见 [音效 API](https://elevenlabs.io/docs/api-reference/text-to-sound-effects/convert) 和 [音乐 API](https://elevenlabs.io/docs/api-reference/music/compose)。生成后须试听并确认实际授权；`gen_sfx.py` 和 `gen_music.py` 则是程序合成，不属于 AI 生成。

## 验证与边界

在插件目录可执行 `python -m unittest discover -s tests -v`。状态脚本只检查文档；资源终检、构建和设备验证需分别执行。生成工具、模型、服务费用和权限因环境而异，生成结果需要实际验收。

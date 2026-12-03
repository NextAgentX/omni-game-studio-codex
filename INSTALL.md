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

## 其他 Agent 工具

除 Codex App/CLI 外，仓库还提供 Claude Code、DeepSeek Harness (DSH)、WorkBuddy 和 TRAE 的本地适配包。`packaged` 表示包文件可构建，不代表已在对应宿主的干净会话中验证；目前这四个宿主均没有运行时行为验证记录。各适配器的详细说明见 [adapters/](adapters/README.md)。

| 宿主 | 包内容 | 状态与限制 |
|---|---|---|
| Claude Code | 33 个技能、25 个生成的 Agent | `packaged`；本地插件目录可加载，市场发布源尚未定义 |
| DSH | 33 个共享技能，安装到 `.agents/skills/` 直接子目录 | `packaged`；子代理需要宿主另行配置 Provider；不提供通用角色文件 |
| WorkBuddy | 双语元数据的 Skill ZIP-ready 目录 | `packaged`；每个技能单独打包；Expert/Expert Team 暂缓 |
| TRAE IDE | 33 个技能、25 个 Markdown Agent | `packaged`；启用 Subagents Directory beta 后发现角色 |

### Claude Code

在仓库根目录构建本地插件。每次构建使用新的输出目录：

```powershell
python tools/generate_agent_adapter_roles.py --host claude-code --out-dir adapters/claude-code/agents
python tools/build_agent_packages.py --target claude-code --out build/agent-packages-claude-01
claude --plugin-dir build/agent-packages-claude-01/claude-code/omni-game-studio
```

更新时重新生成角色并使用新的 `--out` 路径，再以新路径启动 Claude Code。卸载本地目录包时关闭以该 `--plugin-dir` 启动的会话即可。市场安装需要一个已发布并添加到 Claude Code 的 Marketplace；本仓库尚未发布该市场，因此不要把本地加载当作 Marketplace 安装。

### DeepSeek Harness (DSH)

构建后把 `.agents/skills/` 中的每个技能目录直接复制到目标项目 `.agents/skills/`：

```powershell
python tools/build_agent_packages.py --target dsh --out build/agent-packages-dsh-01
```

复制源为 `build/agent-packages-dsh-01/dsh/omni-game-studio/.agents/skills/`。目标布局应为 `.agents/skills/<skill-name>/SKILL.md`，不要额外套一层适配器目录。更新时构建到新的空输出目录，覆盖同名技能并手动移除已从发行包删除的旧技能；卸载时只移除这 33 个适配器提供的技能目录。技能发现需要 DSH 的 filesystem provider 与 skill consumer。`ctx.subagents` Provider 和 `dsh-tool-subagent` 是独立宿主配置，本包不安装或启用它们。

### WorkBuddy

先从 canonical skill 正文生成 WorkBuddy 元数据，再构建：

```powershell
python tools/generate_workbuddy_packages.py
python tools/build_agent_packages.py --target workbuddy --out build/agent-packages-workbuddy-01
```

输出在 `build/agent-packages-workbuddy-01/workbuddy/omni-game-studio-skills/skills/<skill-name>/`。每个 `<skill-name>/` 是单独的 ZIP-ready Skill；一次只打包/导入一个技能目录，使 ZIP 根目录直接包含 `SKILL.md`。更新时重新生成并构建到新目录，再导入更新后的技能；卸载在 WorkBuddy 客户端/已安装 Skill 的管理界面完成。Open Platform 上传、审核与 Marketplace 发布是单独步骤。此适配器只包含 Skills；Expert 和 Expert Team 暂缓，不需要 Connector 或 MCP。

### TRAE IDE

构建项目级技能与 Agent 文件：

```powershell
python tools/generate_agent_adapter_roles.py --host trae --out-dir adapters/trae/agents
python tools/build_agent_packages.py --target trae --out build/agent-packages-trae-01
```

把包内 `.trae/skills/` 和 `.trae/agents/` 内容分别复制到项目同名目录。启用 TRAE IDE 的 **Subagents Directory** beta 设置后，宿主才会发现这些 Agent。更新时用新输出目录替换这 33 个技能目录和 25 个生成的 Markdown Agent；卸载时只删除这些文件，不要删除用户自有内容。全局 Agent 路径因 TRAE 客户端版本/地区版而异，先按 [TRAE 适配说明](adapters/trae/README.md)核对。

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

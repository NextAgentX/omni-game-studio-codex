# Three.js 轻量网页游戏支持实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use braid-agents:executing-plans to implement this plan task-by-task.

**Goal:** 为 Omni Game Studio 增加可路由、可运行、可构建并能报告下载体积的原生 Three.js 网页游戏路线。

**Architecture:** 新增独立的 `threejs-engineering` 技能和 Vanilla JavaScript + Three.js + Vite 示例模板；扩展项目状态与构建脚本识别 Three.js，并分别报告源文件、`dist/` 原始/gzip 体积与外链；将新路线接入现有编排、发行矩阵和 README。Three.js Web 路线与引擎导出到 Web 的路线分开描述。

**Tech Stack:** Three.js、Vanilla JavaScript、Vite、Python 3.9+ 标准库。

**Spec:** `docs/superpowers/specs/2026-12-03-threejs-web-game-design.md`

## Global Constraints

- 默认 Vite + Vanilla JavaScript，运行依赖只含 `three`，Vite 作为开发依赖。
- 示例使用基础几何体与代码生成内容；HUD 使用 HTML/CSS；不默认加入外部素材、React 或物理引擎。
- CDN 是显式演示选项；体积报告分别列出本地构建文件与远程依赖。
- 源树大小统计排除 `.git`、`node_modules`、`.vite`、`dist`、`build`、`coverage` 以及用户指定的构建输出目录。
- 不承诺固定包体数字，也不把 Three.js 描述为完整游戏引擎。
- 对已有工作树改动逐项读取并最小合并，不回滚或覆盖与本任务无关的改动。
- 用户的直接实现请求视为 Native 执行方式；不派实施子代理。

## Review Focus

1. **误识别普通 Vite 网站或 Cocos 工程**：自动识别须同时满足 Three.js 依赖与 Vite 工程特征，且已有引擎标记优先；任务 2 将这两项作为显式识别规则。
2. **状态脚本拒绝 `threejs`**：init 和 set 两条路径都接受 `threejs`；任务 3 同步 CLI choices、允许值和用户提示。
3. **缺少 npm/build 脚本或产物**：给出失败信息并返回非零，不报告构建成功；任务 2 处理缺命令、构建退出码和空输出目录。
4. **源文件、构建缓存和发布文件混算**：源树统计排除依赖/缓存/构建目录；`dist` 单独逐文件报告 raw 与 gzip 估算；任务 2 固定排除目录与输出路径规则。
5. **CDN 引用被包体数字掩盖**：只扫描构建产物中的 HTML/JS/CSS 外链并去重；任务 2 将外链独立列出，不计入 `dist/` 本地字节合计。

---

## File Structure

### 新增

- `marketplace/plugins/omni-game-studio/skills/threejs-engineering/SKILL.md`：新路线的触发条件、职责边界、轻量实现规范与交付要求。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/package.json`：唯一运行依赖 `three`，提供 `dev`、`build`、`preview` 命令。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/vite.config.js`：配置静态托管用相对 base。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/index.html`：Canvas、HUD 和触屏按钮挂载点。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/src/main.js`：Three.js renderer、camera、scene 初始化及 resize 生命周期。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/src/game.js`：代码生成的 3D 收集小游戏、移动、碰撞、计分和重开。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/src/input.js`：键盘与 pointer/touch 输入抽象。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/src/style.css`：响应式游戏画布、HUD 与触屏按钮样式。
- `marketplace/plugins/omni-game-studio/templates/threejs-web/README.md`：安装、运行、构建、部署及产物说明。

### 修改

- `marketplace/plugins/omni-game-studio/scripts/build_check.py`：识别 Three.js/Vite、构建 `dist/`、报告源文件和发布体积。
- `marketplace/plugins/omni-game-studio/scripts/omni_state.py`：将 `threejs` 加入项目状态初始化与更新的引擎允许值。
- `marketplace/plugins/omni-game-studio/scripts/README.md`：新增 CLI 用法与边界说明。
- `marketplace/plugins/omni-game-studio/templates/README.md`：列出 Web 模板及其成熟度。
- `marketplace/plugins/omni-game-studio/skills/omni-game-studio/SKILL.md`：增加 Three.js 任务路由并与已有引擎 Web 导出区分。
- `marketplace/plugins/omni-game-studio/skills/game-production-pipeline/SKILL.md`：新增 Three.js 模板入口及技术方案工程师路由。
- `marketplace/plugins/omni-game-studio/skills/multiplatform-release/SKILL.md`：说明原生浏览器 Web 工程覆盖范围。
- `marketplace/plugins/omni-game-studio/skills/multiplatform-release/references/engine-matrix.md`：在现有引擎比较表之外新增浏览器原生 Web 路线说明，避免把 Three.js 当完整引擎参与评分。
- `marketplace/plugins/omni-game-studio/skills/multiplatform-release/references/project-structure.md`：新增 Three.js 项目结构与静态资源约定。
- `marketplace/plugins/omni-game-studio/.codex-plugin/plugin.json`：描述、关键词与提示词纳入 Three.js/Vite 网页游戏能力。
- `marketplace/plugins/omni-game-studio/README.md`、`README.md`、`README.zh-CN.md`：更新支持范围、模板数量与入门说明。

## Tasks

### Task 1: 建立可运行的 Three.js 起步工程

**Files:**
- Create the eight files under `marketplace/plugins/omni-game-studio/templates/threejs-web/` listed above.
- Modify `marketplace/plugins/omni-game-studio/templates/README.md` to list the starter.

**Interfaces:**
- Consumes: Three.js and Vite installed from `package.json`.
- Produces: a static Vite app whose production output is `dist/`; browser entry is `index.html` → `src/main.js`.

- [x] Define package scripts `dev`, `build`, and `preview`; keep `three` as the sole runtime dependency and Vite under development dependencies.
- [x] Build the scene with primitive geometry and code-generated collectibles; implement keyboard movement, on-screen touch direction buttons, collision/collection, score, and restart.
- [x] Keep renderer setup/resizing in `main.js`, gameplay state in `game.js`, and keyboard/pointer state in `input.js`; do not add physics or asset libraries.
- [x] Document `npm install`, `npm run dev`, `npm run build`, `npm run preview`, and that only `dist/` is deployed.
- [x] Manually inspect the template source against the functional acceptance list in the approved design; browser behavior remains unverified.

### Task 2: Add Web build and payload reporting

**Files:**
- Modify `marketplace/plugins/omni-game-studio/scripts/build_check.py`.
- Modify `marketplace/plugins/omni-game-studio/scripts/README.md`.

**Interfaces:**
- `detect(project: Path) -> Optional[str]` returns `"threejs"` only when a `three` package dependency and Vite build project are both present.
- `cmd_threejs(project: Path, preset: Optional[str], out: Optional[str]) -> Tuple[Optional[List[str]], List[str]]` returns the npm build command and actionable notes, following existing `cmd_*` conventions.
- `report_web_size(project: Path, output: Path) -> list[str]` returns source-tree bytes (excluding `.git`, `node_modules`, `.vite`, `dist`, `build`, `coverage`, and the resolved output path), per-file output raw/gzip byte counts, and deduplicated external URLs found in built HTML/JS/CSS.

- [x] Add `threejs` to the explicit `--engine` choices and update the unknown-engine help text.
- [x] Detect Three.js projects after the existing engine-specific markers so Cocos and other engine projects retain precedence.
- [x] Implement `cmd_threejs` to require an npm `build` script, run it with the existing `--run` gate, and use `dist/` unless `--out` is supplied.
- [x] Implement standard-library gzip measurement with deterministic compression settings; do not alter files under the build output.
- [x] After the existing non-empty output verification, print source-tree size, `dist/` raw/gzip estimates, per-file values, and URL strings in separate sections.
- [x] Make the `--verify` path produce the same size report when the project is detected or explicitly selected as Three.js.
- [x] Use `dist/` as the default output path; for `--out`, pass Vite's `--outDir` and validate that exact directory instead of deriving output from the last command argument.
- [x] For `--capture` without a user command, report browser capture as `NOT ASSESSED` with the Playwright/preview requirement; do not label the recognized engine unknown.
- [x] Return a failure if npm/build/output is missing or the build exits unsuccessfully; preserve the actual subprocess exit code where possible.
- [x] Document examples for dry-run and real build; state that size reporting does not claim a browser run or performance pass.
- [x] Make the CLI show `threejs` in the engine choices and make its no-capture-command path return a specific `NOT ASSESSED` browser-capture explanation.

### Task 3: Add skill routing and production guidance

**Files:**
- Create `marketplace/plugins/omni-game-studio/skills/threejs-engineering/SKILL.md`.
- Modify `marketplace/plugins/omni-game-studio/skills/omni-game-studio/SKILL.md`.
- Modify `marketplace/plugins/omni-game-studio/skills/game-production-pipeline/SKILL.md`.
- Modify `marketplace/plugins/omni-game-studio/skills/multiplatform-release/SKILL.md`.
- Modify `marketplace/plugins/omni-game-studio/skills/multiplatform-release/references/engine-matrix.md` and `project-structure.md`.
- Modify `marketplace/plugins/omni-game-studio/scripts/omni_state.py`.

**Interfaces:**
- The new skill's canonical name is `threejs-engineering`; the directory name and frontmatter `name` must match.
- The pipeline template path is `templates/threejs-web/` and build output path is `dist/`.
- The persisted project engine id is exactly `threejs`; the supported platform state remains `web`.

- [x] Write the skill's trigger description for standalone browser games using Three.js; include an explicit boundary from Cocos/Unity/Godot/Unreal Web exports.
- [x] Document the low-asset defaults, input/render/gameplay separation, static hosting, external dependency and asset-license handling, and truthful verification labels.
- [x] Add routing for browser-native Three.js projects without adding a subagent role or implying Three.js supplies physics/gameplay systems.
- [x] Add the template to the production pipeline's engine-specific scaffold instructions.
- [x] Add `threejs` to `omni_state.py` init choices, `set --key engine` validation, usage guidance, and error messages without changing stage gates.
- [x] Add a separate browser-native Web section to release guidance; leave the existing Cocos/Unity/Godot scoring matrix's meaning intact.

### Task 4: Update plugin metadata and public documentation

**Files:**
- Modify `marketplace/plugins/omni-game-studio/.codex-plugin/plugin.json`.
- Modify `marketplace/plugins/omni-game-studio/README.md`, root `README.md`, and `README.zh-CN.md`.
- Modify `marketplace/plugins/omni-game-studio/templates/README.md` if final names/commands differ from Task 1.

**Interfaces:**
- Metadata describes a browser-native Three.js/Vite workflow and retains all existing capabilities and user-added changes.
- README counts are recalculated from the current working tree, including the already-added skills and templates present before this task.

- [x] Add Three.js, browser game, WebGL, and Vite discoverability terms plus one starter prompt to plugin metadata.
- [x] Update the supported workflow text and starter counts without calling Three.js a game engine; describe it as an additional browser starter alongside the three engine starters.
- [x] Preserve and integrate the user's existing uncommitted additions to skills, docs, metadata, and README content; never replace whole files from the repository baseline.
- [x] Review every changed path in the final diff and report all commands actually run and not run.

## Execution Method

Native implementation in the current session. Tasks are coupled through shared routing and metadata, while the working tree contains user edits that should be integrated with direct file-level context.

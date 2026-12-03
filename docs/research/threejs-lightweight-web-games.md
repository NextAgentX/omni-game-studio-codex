# Three.js / 轻量网页游戏开源项目参考

研究日期：2026-12-03
用途：为后续玩法与技术方案设计提供可验证的参考，不构成代码或美术资产复用许可意见。仅采用项目官方 GitHub/README/LICENSE 与 Three.js 官方源码。

## 简短结论

- **优先看 `sky-isles`**：小体量完整游戏最贴近“轻量网页游戏”目标，展示第三人称移动、收集/谜题、触屏输入与程序化场景如何共同组成产品闭环。适合参考设计取舍和功能拆分；项目是 Vite/vanilla JS 项目，仍依赖构建工具。
- **优先看 Three.js 官方 FPS 示例**：作为原生 Three.js 最小技术基线，聚焦第一人称、场景/交互组织，适合按需挑选技术模式，不宜直接当完整游戏架构。
- **按需看 `voxelcraft`**：单 HTML 与程序化资源带来极低启动门槛；其体素分块、贪心网格、视距流送可作为性能与系统边界案例。但功能规模远超一般轻量小游戏，README 也明确若干系统仍简化或缺失，不适合照搬范围。
- **按需看 `pmndrs/racing-game`**：适合观察 React Three Fiber 的组件拆分（车辆/效果/UI 等）与社区协作。它是较大型 showcase，若方案目标是无框架、最小下载体积，其 React/R3F 依赖与工程结构会增加成本。

## 项目对照

| 项目 | 可借鉴点 | 许可核对 | 主要取舍 |
|---|---|---|---|
| [Sky Isles](https://github.com/stas4000/sky-isles) | 完整第三人称探索闭环；跳跃/滑翔、收集与谜题；触屏摇杆和拖动视角；程序化几何/纹理/特效、零二进制资产；README 列有单测与 Playwright 桌面/移动测试。 | 仓库 README 声明 MIT 并链接根 LICENSE；根 LICENSE 页面存在。按 MIT 条款复用其代码需保留版权与许可声明。 | 9 座浮岛等内容已是一个完整小品，不代表每个轻量项目都需要该内容量；Vite 项目需要 install/dev/build，不是直接双击单文件。README 中自述的自动化生成过程不构成质量证明。 |
| [Three.js `games_fps.html`](https://github.com/mrdoob/three.js/blob/dev/examples/games_fps.html) | 官方示例目录中的 FPS 游戏样例，约 504 行文件；适合观察原生 Three.js 场景、控制与交互的最小实现边界。 | 适用仓库根 [Three.js LICENSE](https://github.com/mrdoob/three.js/blob/dev/LICENSE)：MIT；保留版权与许可文本。示例可能使用额外依赖/示例模块，复用具体文件前仍需检查其头部及所用组件的声明。 | 示例针对特定玩法与演示，不提供完整产品化菜单、存档、移动适配或通用游戏框架；官方示例的简洁不能推断其适合直接扩展成任意项目。 |
| [Voxelcraft](https://github.com/bridge-mind/voxelcraft) | README 声明单个 `index.html`、无需构建；展示 chunk streaming、贪心网格、面剔除、程序化地形/纹理、输入/交互/存档等系统如何分区。Three.js r128 与 JSZip 从 cdnjs 加载。 | GitHub 显示 MIT license，根 [LICENSE](https://github.com/bridge-mind/voxelcraft/blob/main/LICENSE) 存在；按其实际 MIT 文本及第三方依赖/资源各自许可处理。 | 单文件源码包含很多系统，易形成维护负担；CDN 依赖意味着首次运行需要网络；README 列有未实现或简化系统，不能将功能清单等同于全部经过验证的完整体验。 |
| [pmndrs/racing-game](https://github.com/pmndrs/racing-game) | README 将项目定位为 React 游戏可行性展示，列出状态/工具、模型、特效、UI 等目录；适合借鉴组件边界和游戏 UI/效果并行组织。 | README 表示项目开源、素材仅用 CC0；GitHub 仓库页显示 MIT license。此轮未能读取并逐字核验根 LICENSE 内容，因此代码许可暂记为“仓库标注 MIT，需复核当前分支 LICENSE”；CC0 描述只支持素材层面的说明，不能替代逐资产来源核查。 | React Three Fiber 带来 React 生态与组件组合能力，也带来 React/R3F 依赖和更复杂的构建链；项目体量与多人维护方式不等于轻量单人项目的合适基线。 |

## 供后续方案采用的判断

1. 若目标是轻量、可快速验证的 3D 小游戏，先以官方 FPS 示例理解 Three.js 原生渲染/输入底线，再参考 Sky Isles 的完整体验层（移动、镜头、目标、移动端控制、反馈）。这是基于上述 README 与示例范围的方案推断，不是项目作者的比较结论。
2. 仅在玩法确实需要大规模离散地形时，才从 Voxelcraft 研究 chunk、网格合并和视距管理；不要把其复杂度作为普通场景游戏的默认起点。
3. 若团队已采用 React，评估 racing-game 的组件化方式；否则先比较其依赖/包体和状态同步成本，再决定是否引入 R3F。
4. 本研究只确认项目级 LICENSE 声明。任何拷贝代码、模型、纹理、音频或字体之前，需定位具体文件、核对文件/资源来源及第三方依赖许可，并满足相应署名和再分发要求。MIT 只说明相应被许可代码的条款，不自动覆盖仓库内所有第三方内容。

## 未确定点

- 未在本机运行候选游戏或测量下载体积、首屏时间、帧率与移动端性能；“轻量”比较是依 README 结构与依赖描述作的定性判断。
- `pmndrs/racing-game` 当前 `main` 分支根 LICENSE 正文未能从本次官方来源读取，GitHub 仓库页虽标 MIT，复用源码前需复核 LICENSE 文件及依赖清单。
- 所有仓库的默认分支内容会变化；上述许可核对对应 2026-12-03 可见的官方页面，实际复用时应固定 commit 并再次检查许可与资产出处。
- Voxelcraft 的 Minecraft 风格资源包兼容功能涉及用户提供的外部资源；项目自身 MIT 声明不授予这些外部资源的权利。

## 第一方来源

- [Sky Isles README](https://github.com/stas4000/sky-isles/blob/main/README.md) · [Sky Isles LICENSE](https://github.com/stas4000/sky-isles/blob/main/LICENSE)
- [Three.js FPS 示例源码](https://github.com/mrdoob/three.js/blob/dev/examples/games_fps.html) · [Three.js LICENSE](https://github.com/mrdoob/three.js/blob/dev/LICENSE)
- [Voxelcraft README](https://github.com/bridge-mind/voxelcraft/blob/main/README.md) · [Voxelcraft LICENSE](https://github.com/bridge-mind/voxelcraft/blob/main/LICENSE)
- [pmndrs/racing-game README](https://github.com/pmndrs/racing-game/blob/main/README.md) · [pmndrs/racing-game LICENSE](https://github.com/pmndrs/racing-game/blob/main/LICENSE)

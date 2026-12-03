---
name: "threejs-engineering"
display_name: "Three.js 游戏开发"
display_name_en: "Threejs Engineering"
description: "Build and maintain standalone browser games with Three.js, JavaScript and Vite. Use when the target is a browser-native WebGL/WebGPU game, a small static web game, or a lightweight procedural 3D prototype. Do not use for Cocos, Unity, Godot or Unreal projects that export to Web."
description_zh: "Three.js 游戏开发相关的游戏开发与制作指导。"
description_en: "Build and maintain standalone browser games with Three.js, JavaScript and Vite. Use when the target is a browser-native WebGL/WebGPU game, a small static web game, or a lightweight procedural 3D prototype. Do not use for Cocos, Unity, Godot or Unreal projects that export to Web."
version: "1.0.0"
author: "AgentX"
---

# Three.js 浏览器游戏工程

面向直接运行在浏览器中的小型 3D 游戏。Three.js 是渲染库，不是完整游戏引擎；玩法状态、输入、碰撞、资源生命周期、界面和发布流程需按项目需要自行实现或选择库。

## 移动端评估输出

用户询问移动端操作或帧率是否达标时，先输出这张表，再给下一步：

| 检查项 | 状态 | 当前证据 |
|---|---|---|
| 目标浏览器、系统、设备和视口 | `NOT ASSESSED`（未提供时） | 标明缺项 |
| 核心触屏路径 | `NOT ASSESSED`（无运行记录时） | 标明需要的构建、操作及截图/录屏 |
| 帧率采样与性能预算 | `NOT ASSESSED`（无采样或项目阈值时） | 标明需要的采样和预算 |
| 证据路径 / 工具记录 | `NOT ASSESSED`（尚无记录时） | 填写本轮可访问的来源 |
| 综合验收 | `NOT ASSESSED`（证据不足时） | 不从包体估算推导性能结论 |

只陈述用户输入或当前会话工具结果中实际出现的环境事实。把每个检测结果附到相应的工具记录/证据路径；没有该记录时，把环境标为“未提供”，列出需要的目标设备和构建信息。

每次交付移动端验收答复前，把最终 Markdown 草稿通过标准输入交给 `python scripts/omni_state.py assessment check --kind threejs --input -`。退出码为 0 后再发送；按失败项修订后重跑。聊天答复也采用上表结构。

## 适用范围

- 用户选择 Three.js，目标是 Web 浏览器或可静态托管的网站。
- 用户要轻量原型、程序化场景、小游戏或已有 Three.js 项目维护。
- 不接管 Cocos Creator、Unity、Godot、Unreal 的项目，即使它们也导出 Web。

## 默认工程

新项目优先复用 `templates/threejs-web/`：Vanilla JavaScript + Three.js + Vite，运行依赖只含 `three`，构建输出为 `dist/`。先读现有工程；只在用户需要起步工程时复制模板，不覆盖现有项目文件。

如当前会话可写工作区，按实际请求创建可运行工程，不止给代码片段。常用命令：

```bash
npm install
npm run dev
npm run build
```

如需调用插件的构建体积报告，先用当前宿主可用的资源发现方式找到插件根目录，再运行 `python <plugin-root>/scripts/build_check.py --project <game-root> --run`。Codex 的发现命令见 [references/host-tool-map.md](../../references/host-tool-map.md)。

## 实现约定

1. 先明确核心循环、目标设备、输入方式、画面比例和发布位置，再选择最小结构。
2. 小型游戏优先用基础几何体、材质、Canvas/CSS HUD 与程序化内容，避免默认加入大型模型、纹理、音频、物理、React 或服务端依赖。
3. 保持渲染/场景设置、游戏状态、输入和 UI 的职责清楚；简单项目使用少量模块，玩法需要时再抽象。
4. 实现键盘与触屏时注意方向归一化、指针取消/失焦清理、窄屏布局与安全区；监听 resize 并限制高像素比带来的成本。
5. 可复用几何和材质；对象被移除时按需释放 GPU 资源。限制灯光、透明材质、阴影和 draw calls，并在目标设备测量。
6. 用静态托管时配置相对资源路径或正确的部署 base；不要假设站点部署在域名根目录。

## 资源与依赖

- 报告 `dist/` 的本地文件原始体积与 gzip 估算；源目录、依赖目录和部署产物分开计数。
- CDN/远程字体、模块、图片和音频需单独列出 URL、首次加载成本、可用性与许可；不可把外链隐藏在“本地包体小”的说法里。
- 外部模型、贴图、字体和音频需登记来源及许可。程序化生成也要检查生成代码和第三方依赖的许可。
- 只在玩法需要时添加物理、动画、状态管理或 UI 库，并说明其对下载量和维护面的影响。

## 验收与交付

- 说明开发命令、生产构建命令、部署目录和外部依赖。
- 区分源代码体积、部署文件体积、压缩传输估算与浏览器运行时下载；不要承诺固定包体数字。
- `build_check.py` 只校验构建产物。浏览器验收报告按输出表分别填写浏览器/设备/视口、核心触屏路径、项目预算、帧率采样和证据路径；每项附构建版本、工具结果与未覆盖范围。
- 性能目标从用户提供的项目预算读取；没有预算时将阈值标 `NOT ASSESSED`，请用户提供目标构建、浏览器/设备和预算后再做验证。
- 按用户要求执行构建或浏览器验证；汇报实际运行的命令、环境和未覆盖的平台，不把静态检查说成游戏体验通过。

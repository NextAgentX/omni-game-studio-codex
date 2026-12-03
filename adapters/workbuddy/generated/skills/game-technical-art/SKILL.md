---
name: "game-technical-art"
display_name: "游戏技术美术"
display_name_en: "Game Technical Art"
description: "Bridge game art and engine implementation with asset budgets, import pipelines, shaders, VFX, LOD and target-device profiling plans. Use when defining or reviewing technical art requirements, 3D asset handoff, rendering cost, or art-to-engine validation; it does not generate or rig complete 3D models."
description_zh: "游戏技术美术相关的游戏开发与制作指导。"
description_en: "Bridge game art and engine implementation with asset budgets, import pipelines, shaders, VFX, LOD and target-device profiling plans. Use when defining or reviewing technical art requirements, 3D asset handoff, rendering cost, or art-to-engine validation; it does not generate or rig complete 3D models."
version: "1.0.0"
author: "AgentX"
---

# 游戏技术美术与资源进引擎

把视觉目标转成引擎可导入、目标平台可运行、团队可复用的规格。所有预算由项目目标和实测建立，不把其他项目的面数、贴图尺寸、粒子数或帧率抄作默认门槛。

## 工作流程

1. **确认目标**：锁定引擎/版本、渲染管线、平台与最低目标设备、分辨率、画质档位、场景峰值和资源类型。缺失时列假设，不臆造预算。
2. **建立预算基线**：从可运行构建测 CPU/GPU 帧时、内存、带宽/包体、加载、绘制提交、过绘及峰值场景；说明工具、设置、设备和取样方式。把预算分到资产类别并留出系统余量。
3. **写资产规格**：按项目需要定义网格复杂度与 LOD、材质/着色器成本、贴图尺寸和压缩、骨骼/动画复杂度、特效粒子与过绘、UI 图集、命名/目录/导入设置。每项注明目标平台、单位、理由和验证方法。
4. **打通交接**：提供源文件格式、单位/轴向、坐标/缩放、pivot、材质、贴图通道、LOD、碰撞/骨骼要求、依赖及导入后检查项。不能从美术文件名或截图猜导入参数。
5. **按实际引擎导入**：先读项目已有导入设置、插件和目标版本官方文档；用一份代表性资产验证导入、材质、压缩、LOD 切换、阴影/透明、变体与打包引用，再推广 preset。
6. **在峰值场景分析**：在最低目标设备或明确的替代环境检查 GPU/CPU、过绘、粒子并发、内存和画面质量；比较同场景基线，保留 profiler 证据。单资产检查不能替代整屏/整场景测量。
7. **闭环修订**：超预算时先定位成本来源，再按视觉损失/性能收益/生产成本排序；修改后复测并回填规格。目标设备或构建缺失时标 `NOT ASSESSED`。

## 交付清单

按需填写 `templates/docs/12-technical-art.md`：

- 引擎、版本、渲染管线、平台、最低设备和构建配置
- 资产类别预算与预算依据/余量
- 源资产规范、导入设置、资源依赖和验收步骤
- Shader/VFX/LOD/贴图/动画等适用的风险与剖析结果
- 目标场景前后对照、证据路径和已知限制
- 责任角色、引擎侧待确认项与下轮优化顺序

## 边界

- 该技能提供规格、管线、引擎内资源验证与性能诊断协作；不会凭文本交付完整 3D 建模、雕刻、拓扑、骨骼绑定或动作捕捉。
- 不把固定面数、贴图分辨率、LOD 层数、粒子数或设备帧率当通用硬标准；以目标设备实测和团队能力确定。
- 引擎 API、渲染管线与导入行为按项目锁定版本查官方文档；具体实现由对应引擎工程技能协作。
- 不以编辑器预览、模型导入成功或单个 profiler 数字声称目标设备通过；缺目标构建证据时如实标记。

---
name: "game-animation-production"
display_name: "游戏动画制作"
display_name_en: "Game Animation Production"
description: "Create or integrate game animation and VFX from AI-generated sprite sheets, image sequences, or available video-generation tools; validate frames, timing, and engine integration. Use when a game needs character, UI or VFX animation, when turning a sprite sheet or GIF into engine frames, or when animation timing and frame consistency look wrong."
description_zh: "游戏动画制作相关的游戏开发与制作指导。"
description_en: "Create or integrate game animation and VFX from AI-generated sprite sheets, image sequences, or available video-generation tools; validate frames, timing, and engine integration. Use when a game needs character, UI or VFX animation, when turning a sprite sheet or GIF into engine frames, or when animation timing and frame consistency look wrong."
version: "1.0.0"
author: "AgentX"
---

# AI 游戏动效与动画

根据任务选择形式：UI 微动效与受击反馈优先引擎补间或粒子；角色动作、爆炸和特效可使用 AI 生成的动画 GIF，或生成精灵表再切帧。OpenAI Images API 的 GPT Image 2.6 支持 GIF 生成（2–16 帧），需要模型和组织具备相应权限。复杂视频运动只能使用当前实际可用的视频生成工具；不要假设文本模型或通用脚本会生成视频。

优先查询并使用当前宿主实际可用的原生图像生成或编辑工具。原生工具不可用时，插件直接 API 脚本仅在用户明确选择且本地凭据、模型权限与费用已确认后调用；GIF 功能依赖模型权限，也可能产生费用。宿主名称与路径差异见 [references/host-tool-map.md](../../references/host-tool-map.md)。

原生工具的生成结果可能返回图像、保存到默认目录或支持指定路径；逐次确认实际输出，不推定工具名称或保存行为。Codex 的默认生成目录见 [references/host-tool-map.md](../../references/host-tool-map.md)。项目素材要先复制原图到仓库 `doc/temp/`，再做裁切或切帧；运行时文件也保留一份。

## 生成

1. 查询当前会话实际可用的图像/动画工具及输入输出；优先使用宿主原生生成或编辑能力。不可用时说明缺少什么，由用户选择可接入服务或提供素材；不要声称已生成。
2. 收集主体参考、画风、动作、帧数、网格、画布、透明背景和循环需求。生成精灵表时要求固定视角、统一比例、每帧相同画布和锚点、按从左到右再从上到下排列、无文字与重叠。需要透明背景时优先请求透明输出。
3. 遵守项目的图片备份规则：原图、草稿、裁切图及最终图均按项目要求留存；生成后先备份，再处理。
4. 逐帧检查角色一致性、轮廓、抖动、透明边、动作方向及循环首尾；必要时重新生成或修图。AI 不保证逐帧一致，也不要把视频直接宣称为可用精灵表。

## 切帧与接入

先把 `PL` 设置为插件根目录，或将下方路径改成实际脚本绝对路径：

```bash
python "$PL/scripts/gen_ai_image.py" --prompt "8-frame looping run cycle, same small astronaut, side view, evenly spaced 4x2 sprite grid, transparent background, no labels" --format png --background transparent --out raw/run_sheet.png --backup-dir doc/temp
python "$PL/scripts/split_sprite_sheet.py" --input raw/run_sheet.png --cols 4 --rows 2 --frames 8 --fps 12 --loop --out-dir assets/animation/run --backup-dir doc/temp/run-frames
```

切帧工具只处理已有等网格图片，不调用生成模型。要求尺寸能被网格整除，并拒绝覆盖已有输出目录；`--backup-dir` 指定新目录时先保存帧备份，再复制到输出目录。输出 PNG 序列和通用 `animation.json`，不声称是特定引擎原生格式。按引擎版本创建动画资源、设置 FPS、循环与锚点，运行检查；记录生成来源与授权状态。

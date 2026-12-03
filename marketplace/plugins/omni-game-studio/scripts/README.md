# 脚本目录

全部为 Python 3.9+ 单文件脚本。图像裁切、切帧、占位图、图集打包及图片终检需要 Pillow。AI 图片与 GIF 通过 OpenAI Images API 生成；GIF 需要模型资格。

| 脚本 | 作用 | 依赖 |
|------|------|------|
| `omni_state.py` | 流水线状态与阶段门禁（init / status / check / advance / set）；`evidence` 校验截图证据与新鲜度；`assessment` 校验玩法、多域和 Three.js 评审输出；`checkpoint` 写会话检查点 | 无 |
| `validate_assets.py` | 资源校验；`--final` 为发布终检（拦 draft、缺 license、无 alpha、实底图） | Pillow（终检必需） |
| `gen_placeholder_art.py` | 生成占位图（仅用于验证管线，**不是正式资源**） | Pillow |
| `process_art.py` | 正式图后处理：抠背景色、裁透明边、等比缩放到规格、九宫格可行性检查 | Pillow |
| `gen_music.py` | 程序化 chiptune BGM（5 种风格，输出 WAV + 循环元数据） | 无 |
| `gen_sfx.py` | 合成音效（10 个预设，44.1kHz/16bit/mono） | 无 |
| `gen_ai_audio.py` | AI 音效 / 音乐（ElevenLabs API，支持不联网预览） | 服务密钥和额度 |
| `gen_ai_image.py` | OpenAI API 图片与短动画 GIF 生成，先备份再复制 | API 密钥、权限和可能产生的费用 |
| `split_sprite_sheet.py` | 等网格精灵表切帧，输出序列和动画元数据 | Pillow |
| `compress_audio.py` | 音频压缩与体积核算；无 ffmpeg 时给引擎侧替代方案 | ffmpeg（可选） |
| `pack_atlas.py` | 图集打包（shelf packing，输出通用 JSON 索引） | Pillow |
| `build_check.py` | 引擎识别、构建命令生成、产物校验；含 Three.js/Vite 静态构建与源目录、发布文件 gzip 估算、外链报告；`--capture` 构建后启动引擎截图留证并写回执 | 无（读截图尺寸时用 Pillow） |
| `skill_lint.py` | 技能结构自测：7 条检查、四值判分，发版前跑一次 | 无 |
| `copyright_name_check.py` | 软著名称静态预检：13 项命名规则、独创性评分、三档结论与备选名；不替代六渠道人工核查 | 无 |
| `copyright_source_doc.py` | 源程序分页文本：60 页 × 每页 50 行、页眉含全称与版本号、标注第三方版权头与疑似密钥；产物需转 PDF 后提交 | 无 |
| `copyright_audit.py` | 申报材料自评：三处名称一致、页数行数、待补项计数、密钥与版权头扫描、12 项自评表与「能交 / 不能交 / 补什么再交」结论 | 无 |

## 装 Pillow

```bash
python -m pip install pillow
```

## 快速自检

```bash
python omni_state.py init --root /tmp/demo --engine godot
python gen_sfx.py --list
python gen_placeholder_art.py --out /tmp/demo/a.png --size 128x128 --label demo
python validate_assets.py --manifest /tmp/demo/assets/manifest.json --root /tmp/demo
python build_check.py --project /tmp/demo
python build_check.py --project /path/to/threejs-game               # 识别并打印 npm 构建命令
python build_check.py --project /path/to/threejs-game --run          # 构建 dist/ 并报告本地/远程体积
python build_check.py --project /path/to/threejs-game --out build/web --run
python build_check.py --project /path/to/threejs-game --verify dist  # 校验并报告已有发布文件
python build_check.py --project /tmp/demo --capture-only first-look --dry-run
python omni_state.py assessment check --kind gameplay --input docs/gameplay-review.md
python omni_state.py assessment check --kind multi-domain --input docs/acceptance-review.md
python omni_state.py assessment check --kind threejs --input -  # read Markdown from stdin
python skill_lint.py
```

批量占位生成只处理清单中标记 `"placeholder": true` 的图片条目；示例清单默认未标记，需要先按实际需要填写。

## 设计原则

- **退出码有意义**：0 通过 / 1 失败 / 2 缺依赖。CI 可直接用。
- **不猜**：引擎识别不出来就报错让你指定，不默认选一个。
- **不静默成功**：构建失败返回真实退出码，产物为空判失败。
- **占位可追溯**：`placeholder: true` 保留在 manifest 里，使用 `--final` 阻止发布。
- **门禁边界**：`omni_state.py` 只检查各阶段文档，不会自动验证资源、构建或真机表现。应分别运行资源终检和构建检查；产物存在也不证明内容正确或是本次生成。
- **网页包体口径**：Three.js 报告把源目录与发布产物分开；逐项列出本地文件的原始字节和标准库 gzip 估算，并列出构建产物中的 URL 字符串供核对（URL 字符串不一定会触发远程请求）。gzip 数字是估算值；体积报告不代表网页已在浏览器运行、性能达标或视觉验收通过。
- **评审输出门**：`omni_state.py assessment check` 检查标准状态字段、验证步骤和环境声明的同一行来源标记；它验证结构与引用格式，不会证明引用材料真实或结论正确。
- **Codex 答复返修 hook**：`hooks/assessment_hooks.py` 在证据缺失评审请求上附加输出要求，并在 `Stop` 时运行同一结构检查，最多请求两次返修；Codex 桌面需先审核并信任该插件 hook。无关请求不触发，hook 只保存评审类型和重试计数，不保存对话正文；达到重试上限仍失败时会提示人工核对。
- **证据有绑定**：`--capture` 写出的 `receipt.json` 记录所覆盖文件的 sha256。被覆盖的文件改了，证据就显示过期——过期的截图不算证据。
- **没有就说不适用**：截不到画面时返回 `NOT ASSESSED` 而不是成功码。Three.js 网页需要预览服务器和 Playwright/浏览器自动化截图命令；可通过 `--capture-cmd` 接入。评不出来不等于评过了。
- **状态保护**：初始化不会覆盖已有状态；`set` 仅允许修改 project、engine、engine_version 和 platforms。

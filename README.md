# Omni Game Studio

**A practical game-development studio toolkit for AI coding agents.** Plan, build, art-direct, produce assets, engineer, test, and ship games with workflows that adapt to your project and engine.

[English](README.md) | [简体中文](README.zh-CN.md)

[![GitHub stars](https://img.shields.io/github/stars/NextAgentX/omni-game-studio-codex?style=social)](https://github.com/NextAgentX/omni-game-studio-codex/stargazers) [![Issues](https://img.shields.io/github/issues/NextAgentX/omni-game-studio-codex)](https://github.com/NextAgentX/omni-game-studio-codex/issues) [![CI](https://github.com/NextAgentX/omni-game-studio-codex/actions/workflows/ci.yml/badge.svg)](https://github.com/NextAgentX/omni-game-studio-codex/actions/workflows/ci.yml)

Omni Game Studio is an engine-aware game-production toolkit for Codex and other supported agent hosts. It brings together focused skills, optional specialist role prompts, starter projects, document templates, and production scripts for **Cocos Creator, Unity, Godot, Unreal Engine 5, and standalone Three.js browser games**. It also adds an optional software copyright (软著) filing line for rights protection and store submission.

Use it for one focused task in an existing game or for a project that is still an idea. The workflow follows your chosen engine and project stage; it does not force an existing project through a from-scratch setup.

### Contents

- [Why this project](#why-this-project)
- [What is included](#what-is-included)
- [Production workflow](#production-workflow)
- [Software copyright filing](#software-copyright-filing)
- [Getting started](#getting-started)
- [AI art, animation, and audio](#ai-art-animation-and-audio)
- [Templates, scripts, and checks](#templates-scripts-and-checks)
- [Repository checks](#repository-checks)
- [Limits and verification](#limits-and-verification)
- [Contributing](#contributing)
- [Support the project](#support-the-project)

### Why this project

Game work crosses design, engineering, art, audio, QA, and release. A general-purpose coding assistant can help with each area, but teams still need clear handoffs, engine-specific guidance, and a way to distinguish a written plan from a working build.

Omni Game Studio provides focused workflows for those jobs. It helps turn requirements into reviewable artifacts and real project changes while keeping the developer in control of scope, tools, and release decisions. For an existing project, start with its current engine and codebase instead of replacing them with a template.

### What is included

| Area | Included |
|---|---|
| Skills | 33 Codex skills: 28 for game production and 5 for China software copyright filing |
| Optional role prompts | 25 specialist TOML profiles: 21 game roles (Cocos, Unity, Godot, Unreal, art, technical art, audio, narrative, economy, networking, online backend, telemetry, security, accessibility, QA, release, WeChat mini-game operations, data analysis, localization, growth marketing, community operations) and 4 copyright-filing roles |
| Production scripts | 16 Python tools for AI media adapters, asset processing, manifests, builds, run evidence, audio, pipeline state, and copyright document checks |
| Document templates | 27 documents: 23 production templates plus 4 copyright-filing templates (manual and application fields, self-assessment, HTML guide, FAQ) |
| Project starters | Three engine starters (Godot 4, Unity, Cocos Creator 3.x) plus one browser-native Three.js/Vite starter; no Unreal Engine 5 starter yet |

#### Skill map

| Focus | Skills |
|---|---|
| Orchestration and production pipeline | `omni-game-studio`, `game-production-pipeline` |
| Design | `game-narrative-design`, `game-economy-design`, `game-art-direction`, `game-audio-design` |
| Engine and browser engineering | `cocos-engineering`, `unity-engineering`, `godot-engineering`, `unreal-engineering`, `threejs-engineering` |
| Art, animation, audio, and localization | `game-art-production`, `game-technical-art`, `game-animation-production`, `game-audio-production`, `game-localization` |
| QA, platforms, online services, security, accessibility, operations, and analytics | `game-qa-testing`, `multiplatform-release`, `game-release-liveops`, `game-networking-design`, `game-online-backend`, `game-telemetry-engineering`, `game-account-security`, `game-accessibility`, `game-community-operations`, `game-growth-marketing`, `wechat-minigame-operations`, `game-data-analysis` |
| Software copyright filing | `copyright-filing`, `software-name-checker`, `copyright-material-kit`, `copyright-risk-audit`, `copyright-filing-guide` |

The 20 specialist profiles in `subagents/` are optional repository files; they are not included in the plugin-only release archive. Skills and templates remain usable when role profiles are not installed; Codex can do the work directly.

### Production workflow

The production pipeline follows project milestones, with evidence at each review:

1. **G1 — Concept and go/no-go:** define the player, core experience, scope, risks, and assumptions.
2. **G2 — Prototype and vertical slice:** validate the core loop and integrate a small playable slice in the target engine.
3. **Production Sprints:** plan a testable goal, integrate design/code/art/audio, review a playable build, and record feedback and follow-up work.
4. **G3 — Alpha:** reach feature completeness and track remaining blockers.
5. **G4 — Beta:** lock content, focus on fixes and verification, and explicitly review any proposed feature additions.
6. **G5 — Gold and release:** review the release candidate, platform checks, build evidence, and launch plan.
7. **Live operations:** feed player reports, stability, and product metrics into the next backlog and release cycle.

The seven document gates (`brief`, `gdd`, `tech`, `art`, `audio`, `qa`, and `release`) organize project artifacts; they are not substitutes for G1–G5 reviews. `omni_state.py` checks document structure and TODOs. It cannot verify a playable build, test results, device compatibility, or release approval.

### Software copyright filing

Games often need a China software copyright registration (软著) before store submission or rights enforcement. The `copyright-filing` skill runs a four-phase SOP: **Phase 0** confirm the source directory, full software name and version, and copyright owner; **Phase 0.5** pre-check and lock the name (never skipped — the name must be byte-identical in the source-document header, manual cover, and application form); **Phase 1** generate documents in series; **Phase 2** run the risk audit and beginner guide in parallel; **Phase 3** assemble a submission package with an unabridged red-line list. It routes by W1–W7 workflows and also supports single-role direct dispatch.

Supporting skills: `software-name-checker` (13 naming rules, six-channel checks, three verdicts), `copyright-material-kit` (60-page / 50-lines-per-page source document, manual, application form, material list), `copyright-risk-audit` (12 red/yellow/green risks, pre-submission self-assessment, red lines), and `copyright-filing-guide` (single-file HTML beginner guide plus FAQ).

Three zero-dependency scripts back it (stdlib only, offline, no API key):

```bash
python scripts/copyright_name_check.py --name "星轨塔防游戏软件" --version V1.0 --industry 游戏 --json
python scripts/copyright_source_doc.py --root . --name "星轨塔防游戏软件" --version V1.0 --out copyright-out/source.txt
python scripts/copyright_audit.py --root copyright-out --name "星轨塔防游戏软件" --version V1.0
```

Templates live in `templates/copyright/`: a manual skeleton with application fields and material list, a pre-submission self-assessment checklist, a single-file HTML guide report, and an FAQ.

State the boundary honestly: Chinese software copyright registration is a **formality review**; the registry does not compare names against existing registrations. Name checking exists to avoid trademark and app-store conflicts, not to pass the exam. The scripts are static checks whose output is paginated text and HTML that must be exported to PDF before filing. They do not replace manual verification of the six channels or the official review, do not promise approval, and do not make legal judgments. Codex has no WorkBuddy team runtime, so the collaboration is expressed as a process contract rather than tool calls.

### Getting started

#### Requirements

- Codex CLI with Git plugin-marketplace support.
- Python 3.9+ for the bundled scripts.
- Pillow for image processing, sprite-sheet splitting, atlas packing, and some asset checks.
- `OPENAI_API_KEY` or `ELEVENLABS_API_KEY` only when you choose the corresponding direct API adapter. Native tools available in a Codex session may have different setup requirements.

#### Install

Follow [INSTALL.md](INSTALL.md) to install `omni-game-studio` directly from the GitHub marketplace, upgrade it from the latest repository version, or use a local checkout. The guide includes Windows and Unix-like shell examples, migration from the local marketplace, optional specialist profiles, media-generation setup, and the distinction between session tools and API credentials.

#### Agent hosts and integration

The adapter registry has 19 install targets:

| Integration route | Agent hosts |
|---|---|
| Existing Codex plugin | Codex App, Codex CLI (separate install targets) |
| Native plugin, extension, or package | Claude Code, Antigravity, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, Pi, Qwen Code, Hermes Agent, Muse (Muse Code) |
| Native skills or project configuration | OpenCode, DeepSeek Harness (DSH), Tencent WorkBuddy, TRAE IDE |

Current evidence: 18 targets are **packaged**; OpenCode is **install-verified** because a clean v2.1.0 session discovered and loaded its skills. No target is **behavior-verified**. `packaged` means the adapter files can be built; it does not establish discovery or correct behavior in every host. WorkBuddy includes individual Skills only; Expert and Expert Team support is deferred. The [adapter matrix](adapters/README.md) has per-host capabilities and caveats, while [compatibility research](docs/research/agent-platform-compatibility.md) records the vendor capability boundaries.

To integrate a host, first choose its target ID in [`adapters/targets.json`](adapters/targets.json). Codex App and Codex CLI use the existing `omni-game-studio` plugin; follow [INSTALL.md](INSTALL.md) for GitHub marketplace or local installation. For another target, build its host package from the repository root, then follow the matching adapter README and the host-specific steps in [INSTALL.md](INSTALL.md):

```bash
python tools/build_agent_packages.py --target antigravity --out build/agent-packages-antigravity
```

The target ID and output directory can be changed for the host you chose. Install only the files and paths documented for that host, then apply its trust, consent, enablement, and reload steps. Skills are shared; native agents, hooks, and MCP configuration vary by adapter and are included only where documented. For WorkBuddy, run `python tools/generate_workbuddy_packages.py` before building, then import one `skills/<skill-name>/` bundle at a time.

#### Use it in a game project

1. Open the game project root in Codex so it can inspect the actual engine version, files, and build setup.
2. Describe the task and target platform. For an existing project, state the engine if it is not obvious.
3. For a full project flow, ask Codex to use `omni-game-studio` or `game-production-pipeline`. For a focused task, use the matching engine or design skill.
4. Review generated files and evidence. Run the project in its engine and validate target-platform builds before treating them as complete.

Example requests:

- “Build a 2D roguelite for Android with Godot 4: exploration, combat, collection, and upgrades; keep the MVP to one map and three enemy types. Inspect the project, follow `game-production-pipeline`, ask only questions that block implementation, and record evidence at each stage; mark device, player, or platform checks `NOT ASSESSED` until they have real evidence.”
- “Review this Godot project and fix the input bug without changing its scene architecture.”
- “Plan a vertical slice for this Unity game and list the build evidence needed for G2.”
- “Create an art and audio production plan for the next playable Sprint.”
- “Run a software copyright filing for this game: lock the name, then produce the source document, manual, risk audit and a beginner guide.”

A one-sentence request can start the full pipeline. The assistant should inspect the project first, infer what it can, and ask only for decisions that block engine choice, scope, compliance, or acceptance. This is a workflow entry point, not a promise of a shippable game without iteration: builds, device behavior, player experience, and platform approval still need real evidence.

### AI art, animation, and audio

The plugin describes workflows for Codex-hosted tools and provides optional API adapters. Which native generators are available depends on the current Codex session and account.

| Asset | Workflow |
|---|---|
| Images | Use an available Codex image-generation/editing tool, or opt into `gen_ai_image.py` with an OpenAI API key. The script supports image formats and model-qualified GIF generation; check its help and current API model limits. |
| Animation | Use `game-animation-production` to generate or prepare GIFs and sprite sheets. `split_sprite_sheet.py` cuts a regular sprite sheet into frames and writes timing metadata. A GIF is not a video export. |
| Sound and music | Use an available audio-generation tool or opt into `gen_ai_audio.py` with an ElevenLabs API key. `gen_sfx.py` and `gen_music.py` make procedural audio offline; they are synthesis tools, not AI generation. |
| Integration | Process and validate assets against the engine, target platform, file-size budget, loops, and manifest. Confirm source, license, and commercial-use terms for each service and output. |

Example commands (run them from a game project and adjust paths to its asset layout):

```bash
# Generate an image; the original is backed up before the runtime copy is written.
python scripts/gen_ai_image.py --prompt "small blue potion icon, transparent background" --format png --background transparent --out assets/art/potion.png --backup-dir doc/temp

# Prepare an existing sprite sheet as animation frames.
python scripts/split_sprite_sheet.py --input raw/run_sheet.png --cols 4 --rows 2 --fps 12 --loop --out-dir assets/animation/run --backup-dir doc/temp/run-frames

# Preview the audio request without sending it to the service.
python scripts/gen_ai_audio.py sfx --prompt "short bright pickup chime" --duration 1 --out assets/audio/pickup.mp3 --dry-run
```

Direct API requests may require separate credentials, service permissions, and paid usage. Keep keys out of the repository. Review generated media before shipping it. Preserve original and intermediate images under the project’s configured backup directory (the bundled examples use `doc/temp/`).

### Templates, scripts, and checks

The `templates/docs/` directory contains seven stage documents and sixteen optional production templates for roadmaps, Sprint and milestone reviews, data analysis, economy balance, technical art and 3D asset acceptance, multiplayer architecture, localization, growth marketing, community operations, usability playtesting, telemetry, online backend, account security, accessibility, and WeChat mini-game operations. These optional templates do not add document gates. `templates/copyright/` holds four filing templates. Engine starters are intentionally small: the Godot 4 starter is runnable, the Unity starter needs its scene-generation step, and the Cocos starter needs a scene created in the editor. The separate browser-native Three.js/Vite starter builds to a static `dist/` directory; it is not a fourth game engine or an engine Web export.

The `scripts/` directory includes:

- `omni_state.py` for document-stage tracking and gates, screenshot-evidence checks, and the session checkpoint.
- `gen_ai_image.py`, `gen_ai_audio.py`, `gen_music.py`, and `gen_sfx.py` for image/audio workflows.
- `process_art.py`, `split_sprite_sheet.py`, `pack_atlas.py`, and `compress_audio.py` for asset preparation.
- `validate_assets.py` and `build_check.py` for asset and build checks; `--capture` runs the game and keeps a screenshot with a hash receipt.
- `gen_placeholder_art.py` for pipeline-only placeholders; placeholders are not final game art.
- `skill_lint.py` for structural self-tests of the skills themselves.
- `copyright_name_check.py`, `copyright_source_doc.py`, and `copyright_audit.py` for software copyright filing (stdlib only; see `scripts/README.md`).

Run the script-specific `--help` for parameters. Some image tools require Pillow; audio compression can use ffmpeg. See [scripts/README.md](marketplace/plugins/omni-game-studio/scripts/README.md), [templates/README.md](marketplace/plugins/omni-game-studio/templates/README.md), and [OPTIMIZATION.md](OPTIMIZATION.md) for more detail.

### Optional capability lines

Enable these lines only when the game needs them:

| Capability | Skill and role | Artifact | Use when | Minimum verification |
|---|---|---|---|---|
| Online backend | `game-online-backend` / `game-backend-architect` | `templates/docs/19-online-backend.md` | Accounts, saves, inventory, purchases, leaderboards, remote config, or recovery | Idempotent transactions, old-client compatibility, backup/restore, and degraded behavior |
| Telemetry engineering | `game-telemetry-engineering` / `game-telemetry-engineer` | `templates/docs/18-telemetry.md` | New events, missing/duplicate events, offline retries, or pipeline acceptance | Reconcile client events through collector and first downstream table |
| Account security | `game-account-security` / `game-security-engineer` | `templates/docs/20-security-anticheat.md` | Accounts, valuable state, trades, competitive ranking, or fraud risk | Forgery/replay/authorization rejection, evidence, appeals, and response drills |
| Accessibility | `game-accessibility` / `game-accessibility-specialist` | `templates/docs/21-accessibility.md` | Captions, input alternatives, cognition, motion sensitivity, or an accessible core path | Keep design support, technical checks, and representative-player validation distinct |
| WeChat mini-game operations | `wechat-minigame-operations` / `wechat-minigame-operator` | `templates/docs/22-wechat-minigame-operations.md` | Launch, sharing, rejected review, or version operations on WeChat | Current official rules, candidate package, console materials, and rollback evidence |

The machine-readable inventory lives in <code>capabilities/capabilities.json</code>. Its <code>optional_capabilities</code> array tracks only the five optional lines added in v3.7.0; it is not a complete routing catalog. Counts cover the whole repository. The <code>verification_evidence</code> field points to an evidence-collection template, not a completed run receipt. Validation checks listed targets and README counts. This proves repository inventory only. NOT ASSESSED: repository inventory only; deployed services, collectors, devices, representative players, builds, and platform approval require target-project evidence.

### Repository checks

CI validates the repository itself, not your game. The same three commands run locally and on every push:

```bash
python tools/validate_repo.py                  # manifests, plugin manifest, links, script syntax
cd marketplace/plugins/omni-game-studio
python scripts/skill_lint.py                   # SKILL.md structure and reference resolution
python -m unittest discover -s tests -v        # script regression tests
```

`validate_repo.py` is dependency-free and checks what breaks marketplace installs: JSON manifests resolving to real plugin directories, `plugin.json` required fields and semver, view assets that exist, `SKILL.md` frontmatter names matching their directories, dangling `references/` paths, subagent TOML fields, capability-manifest and README count drift, and accidentally committed API keys. `skill_lint.py` scores each skill as `PASS` / `WARN` / `FAIL` / `NOT ASSESSED` instead of pretending an unassessed skill passed.

Tagging `vX.Y.Z` runs the release workflow: it re-runs all checks, refuses to publish when the tag disagrees with `plugin.json`, and attaches a `omni-game-studio-X.Y.Z.zip` plus `SHA256SUMS.txt` to the GitHub release.

### Limits and verification

- A one-sentence request can start `game-production-pipeline`, but it does not remove requirements clarification, Sprint iteration, or human review. This plugin is not a hosted game engine.
- A completed document or a passing script check does not prove the game is fun, playable, performant, or accepted by a platform.
- Run actual builds and tests, inspect generated media in-game, and verify target-device and platform behavior before release.
- AI model access, API features, pricing, and usage terms depend on the provider and account. Verify current terms before commercial use.
- The included 2D-oriented animation flow does not replace a full 3D modeling, rigging, or video-production pipeline.
- Copyright filing scripts produce paginated text and HTML that must be exported to PDF/DOCX before submission; they are static checks, not legal advice, and do not guarantee registration.

### Contributing

Contributions are welcome across engine skills, documentation, production scripts, asset validation, and platform guidance.

1. Search [existing Issues](https://github.com/NextAgentX/omni-game-studio-codex/issues) or open one with the engine/version, target platform, expected behavior, and reproduction steps.
2. Fork the repository and keep each pull request focused. Explain the problem, the change, and any engine/platform compatibility impact.
3. Run `python tools/validate_repo.py` and the plugin test command above for script changes. For skill or documentation changes, run `python scripts/skill_lint.py` to catch broken references and frontmatter drift.
4. In your pull request, list the checks you actually ran and anything still unverified. For generated media, include its source and license information.

### Support the project

If Omni Game Studio saves you time, you can support its maintenance and future development:

#### Buy me a coffee

Scan with Alipay or WeChat Pay. Support is voluntary and appreciated.

<p align="center">
  <img src="donate-alipay.jpg" alt="Alipay support QR code" width="240" />
  &nbsp;&nbsp;&nbsp;
  <img src="donate-wechat.png" alt="WeChat Pay support QR code" width="240" />
</p>
<p align="center">Alipay　　　　　　　　　WeChat Pay</p>

#### Star and share

If this project is useful to you, please [star it on GitHub](https://github.com/NextAgentX/omni-game-studio-codex/stargazers) and share it with other game developers.

### Repository layout

```text
marketplace/   Codex plugin marketplace and Omni Game Studio plugin
subagents/     Optional specialist role profiles
tools/         Repository validation (used by CI and by hand)
.github/       CI workflows, release workflow, issue and pull request templates
requirements-ci.txt  Test-only dependencies (Pillow)
donate-alipay.jpg / donate-wechat.png  Project-support QR images
INSTALL.md     Installation and AI-asset guide
OPTIMIZATION.md  Version history
```

# Multi-agent adapter design

**Status:** Draft for review  
**Date:** 2026-12-03  
**Scope:** Claude Code, DeepSeek Harness (DSH; assumption), Codex App/CLI, WorkBuddy, TRAE, and the additional harnesses listed in the current Superpowers README.

## Intent

Extend Omni Game Studio from its Codex-centered package to a broad set of agent harnesses while preserving the useful execution behavior users already get in Codex. The adaptation should make the workflows discoverable and runnable in each host, with host-native role delegation, hooks, MCP configuration, and install paths where the host supports them.

The target list follows the current Superpowers README: Claude Code, Antigravity, Codex App, Codex CLI, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, and Muse; it also includes DSH, WorkBuddy, and TRAE from the user's original request. Codex App and CLI are separate install surfaces. DSH is assumed to mean DeepSeek Harness unless corrected.

## What the Superpowers reference demonstrates

Superpowers keeps reusable skills in a shared library, then supplies host-specific installation and bootstrap paths. Its README says installation differs by harness and users install it separately in each one. The repository includes native plugin packaging for some hosts and integration guides or adapters for others. Its OpenCode integration, for example, registers the shared skills through the host's version-specific plugin API and translates workflow actions to that host's tool names.

Its contributor guide treats a new harness as incomplete until a clean session proves that the bootstrap loads and a representative request automatically invokes the expected skill. It asks contributors to include the full session transcript. This provides a useful acceptance pattern for Omni Game Studio: presence of files alone is not evidence of working integration.

References: [Superpowers README](https://github.com/obra/superpowers), [AGENTS.md](https://github.com/obra/superpowers/blob/main/AGENTS.md), [OpenCode integration guide](https://github.com/obra/superpowers/blob/main/docs/README.opencode.md), [Codex plugin manifest](https://github.com/obra/superpowers/blob/main/.codex-plugin/plugin.json).

## Current repository baseline

- The Codex plugin at `marketplace/plugins/omni-game-studio/` contains the 33 skills, scripts, templates, capability inventory, and a Codex plugin manifest.
- The 25 optional roles are separate Codex TOML files under `subagents/` and are not included in the plugin archive.
- `hooks/assessment_hooks.py` and `hooks/hooks.json` implement Codex-specific evidence checks for `UserPromptSubmit` and `Stop`.
- Several skill instructions name Codex tools or commands directly, including plugin path discovery and native image generation.
- The repository already has eight synthetic skill-behavior scenarios. The most recent recorded run predates trusted hook execution and is 5 PASS / 3 FAIL.

## Goals

1. Keep one maintained source for game-production skills, scripts, templates, and capability descriptions.
2. Package that source in the native skill/plugin shape of each target host.
3. Map the same role intent to each host's agent/expert/delegation mechanism where available.
4. Preserve evidence and verification boundaries when host tools or hooks differ.
5. Document installation, update, verification, and host limitations for each target.
6. Keep Codex as the behavior reference and ensure its current installation remains supported.

## Non-goals

- Identical internal tool calls across harnesses; host APIs and tool names differ.
- Claiming feature parity for scheduling, hooks, media tools, or parallel agents when a host does not document equivalent behavior.
- Rewriting all skill content in one pass. Only host-specific assumptions should be extracted or adapted, with behavior changes evaluated separately.
- Publishing to a third-party marketplace or submitting packages on the user's behalf.

## Proposed design

### 1. Canonical workflow source

Continue treating `marketplace/plugins/omni-game-studio/skills/`, `scripts/`, `templates/`, `capabilities/`, and `assets/` as the canonical content source. Keep the working Codex marketplace package in place. Add top-level `adapters/` manifests and tool maps, then build host-specific payloads from the canonical package rather than maintaining copied skill trees by hand.

This adopts the relevant Superpowers pattern—one maintained workflow library plus host-specific manifests and release payloads—while preserving Omni Game Studio's existing nested Codex package and install paths.

Make shared skill instructions host-neutral where practical. Put genuinely host-specific behavior in adapter references and only load those details when a task needs them. Keep media generation tool selection, plugin path lookup, role dispatch, and hook invocation out of generic instructions unless there is a safe cross-host fallback.

### 2. Native adapter per harness

| Host | Adapter shape |
|---|---|
| Claude Code | Native plugin manifest; shared skills; Markdown agent definitions derived from existing role prompts; hook and MCP configuration where semantics match. |
| Antigravity | Native plugin installation from the repository; ensure the main skill's description triggers the bootstrap at session start. |
| Codex App | Preserve the current marketplace package and trusted assessment hooks; verify app installation and bootstrap behavior. |
| Codex CLI | Preserve the current marketplace package and TOML role configs; document CLI install/update and verify skill discovery. |
| Cursor | Use its plugin marketplace where supported; provide native bootstrap and tool mapping. |
| Devin CLI | Use its repository plugin installer; verify skill discovery and role/tool behavior in a clean session. |
| Factory Droid | Provide the native marketplace entry and install instructions; map role/tool behavior. |
| Gemini CLI | Provide the native extension package and install/update instructions; verify extension bootstrap behavior. |
| GitHub Copilot CLI | Provide marketplace configuration and native plugin installation; adapt bootstrap commands for shell/platform differences. |
| Grok Build CLI | Use the official plugin marketplace; document trust/install flow and host tool mapping. |
| Kimi Code | Use its plugin marketplace or repository install path; provide role and bootstrap mapping. |
| OpenCode | Provide its native plugin; account for API/version differences in skill registration, context injection, subagent calls, and tools. |
| Pi | Provide a native package and startup/compaction bootstrap extension; keep optional subagent/task-list integrations optional. |
| Qwen Code | Use its documented extension/Claude-marketplace compatibility path; verify against Qwen's own current contract. |
| Hermes Agent | Provide its native plugin; document lifecycle limitations such as unavailable hooks and session restart needs. |
| Muse | Provide a native plugin and approved startup hook; verify shell portability and trust behavior. |
| DSH | Native DSH plugin/skill registration; use `.agents/skills` discovery where supported; map roles through DSH's provider-backed subagent mechanism; document hook/event differences. |
| WorkBuddy | Package skills for the Skill system; expose role prompts through Experts/Expert Teams; package MCP configuration as a Connector when a real server is needed. Keep skill-only use possible. |
| TRAE | Provide native skill files and project/global installation guidance; add host-formatted agent and hook configuration only for documented features; provide MCP config separately. |

Each adapter will declare its install/update path, skill discovery root, role mechanism, hook support, MCP configuration format, available media/tool assumptions, and known limitations. MCP server implementations remain shared; configuration is generated or documented per host. The root compatibility registry will list all 19 targets and distinguish planned, packaged, install-verified, and behavior-verified status.

### 3. Bootstrap and task routing

Use the existing `omni-game-studio` orchestration skill as the primary workflow entry point. Each adapter must make it discoverable and explain how the host should route game-production requests to it. Add a small host startup/bootstrap instruction only where the native skill selector does not reliably discover the main skill; do not install an always-on hook by default merely to imitate another host.

The bootstrap should name the available capability groups and require the agent to inspect the project and the installed skill paths before promising a role or tool. If the host cannot delegate, the main agent performs that role inline and still creates the same reviewable outputs.

### 4. Roles and tool mappings

Treat each existing role's description and developer instructions as the source prompt. Generate or package host-native definitions from them where practical: Claude/Trae Markdown agents, WorkBuddy Experts/Expert Teams, and Codex TOML. DSH uses its provider-backed delegation interface rather than assuming the Codex role file format is portable.

Maintain concise per-host tool maps only for material differences: subagent invocation, task tracking, file edits, shell, web search, image/audio generation, and plugin-resource lookup. Avoid duplicating generic advice that the host already handles well.

### 5. Hooks and evidence checks

Keep the deterministic assessment checker in the shared Python scripts. Implement thin host-specific hook adapters only after mapping each host's event payload, return behavior, permissions, timeout, and Windows execution model. A hook that cannot block or request a retry must be documented as advisory; the standalone checker remains available in every host.

Do not claim that a hook is active until that host has installed it and the user has accepted any trust prompt. Do not equate a successful structure check with evidence that a game, device, service, or platform was actually tested.

### 6. Distribution

Keep a separate installation guide per host and a root compatibility matrix. Prefer each host's official plugin/marketplace/package mechanism. Where no integrated marketplace package exists, provide a reproducible local or project-level install path and a matching update/uninstall procedure. Build packages from canonical skills/scripts/templates instead of hand-maintained copies.

### 7. Behavior-based acceptance

For each host, record a clean-session smoke transcript that demonstrates:

1. The main Omni Game Studio workflow is discovered for a representative game-production request.
2. The agent routes to a specialist skill when appropriate.
3. It delegates to a native role when supported, or completes the task inline when delegation is unavailable.
4. Scripts and templates resolve from the installed package and are invoked with the host's available shell.
5. Unsupported hooks, tools, and external evidence are not claimed as present.

Then run the existing eight synthetic scenarios per host, preserving complete input/output, model, harness/version, package revision, and pass/fail reasons. Mark unrun hosts and scenarios `NOT RUN`; a shared skills directory alone does not establish behavior parity.

## Rollout

1. Add the host capability registry and deterministic per-host package builder; inventory and remove/abstract the most important Codex-only references while retaining the current Codex package and install paths.
2. Add the initially requested adapters: Claude Code, DSH, WorkBuddy, and TRAE, preserving Codex App/CLI as the reference implementation.
3. Add the remaining Superpowers-listed harnesses: Antigravity, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, and Muse.
4. Update READMEs and packaging checks so each advertised host has an install path and a status backed by evidence.

This rollout is a proposal. The exact packaging layout and which integrations can be distributed through public marketplaces should be finalized after the per-host prototypes are reviewed.

## User-approved direction

- Expand beyond the original five tools to the broader set in the current Superpowers README, while retaining DSH, WorkBuddy, and TRAE.
- Keep one canonical skills/scripts/templates source and use native adapters per host.
- Treat DSH as DeepSeek Harness for planning; revise if the user meant a different product.
- Report each host's state separately as planned, packaged, install-verified, or behavior-verified. Only call a host supported after behavior evidence exists.

## Research sources

- [Cross-platform capability matrix](../../research/agent-platform-compatibility.md)
- [Superpowers Codex package builder](https://raw.githubusercontent.com/obra/superpowers/main/scripts/package-codex-plugin.sh)
- [Superpowers Codex sync tool](https://raw.githubusercontent.com/obra/superpowers/main/scripts/sync-to-codex-plugin.sh)
- [Superpowers README and current harness list](https://raw.githubusercontent.com/obra/superpowers/main/README.md)
- [Superpowers new-harness acceptance policy](https://raw.githubusercontent.com/obra/superpowers/main/AGENTS.md)
- Superpowers reference links listed above; inspected 2026-12-03.

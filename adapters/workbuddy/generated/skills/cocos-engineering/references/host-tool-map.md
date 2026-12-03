# Host tool and lifecycle map

This reference records host-specific facts for shared Omni Game Studio skills. It is based on the repository's agent-platform compatibility research, checked 2026-12-03. A documented host feature does not mean an adapter for that host is implemented, installed, or runtime-verified. Check the current session, host version, project trust, permissions, and installed roles/tools before use. When a behavior is unknown, treat it as unknown and use the inline/file fallback.

## Resource lookup

| Host | Finding the installed plugin root and bundled resources |
|---|---|
| Codex | `codex plugin list` lists installed plugins and their paths. Preserve this command when locating `<plugin-root>/scripts/`, `templates/`, or `references/`. This command is Codex-specific. |
| Other hosts | Use the host's documented installed-plugin/resource lookup, or the active skill's own resolved directory when available. **Unknown:** the reviewed sources do not establish a common command or path contract across hosts. Do not invent a CLI command or assume a shared installation root. |

## Role delegation

| Host | Documented model and limits |
|---|---|
| Codex | Custom agents are configured as TOML files (for example `.codex/agents/*.toml`); ask Codex to delegate when suitable agents are installed and delegation is enabled. Confirm that the named role is available before assigning it. |
| WorkBuddy | Expert Teams package Markdown agent definitions and a team lead may call `AgentTool`; availability depends on the WorkBuddy client/connector and installed package. |
| Claude Code / TRAE | Both document Markdown subagent definitions, with host-specific paths and fields. Claude Code documents Agent-tool delegation; TRAE's subagent feature is documented with a beta setting. |
| Other hosts | DSH documents provider-backed delegation, but no universal role-file format. For any host, the current runtime and role availability are authoritative. If delegation is absent, disabled, or unverified, do the work inline or use non-overlapping files/sections and review the assembled output. |

No adapter planned in this repository should be described as runtime-verified unless it has been tested on that host and version.

## Shell and file operations

The workflow's Python commands are examples for the host shell and assume Python plus access to the plugin files. Hosts differ in shell, working-directory behavior, filesystem permissions, sandboxing, and file-edit tools. Resolve the plugin root first, use the active project root explicitly, and choose commands supported by the current environment. If a host cannot run a command or write a file, report that limitation and provide the exact patch/content or ask for the necessary access. The compatibility research does not establish a portable shell or file-operation API across the hosts.

## Image and audio generation

- Prefer a native image/audio generation or editing tool only after confirming it is actually available in the current session and supports the requested output. Tool names, model access, output format, and save behavior vary by host and account.
- When native capability is unavailable or insufficient, an optional API script may be used only when the user has selected that service and its credentials, model permission, cost, and licensing constraints are clear. Never assume a key or permission exists.
- Some native tools return media inline; others save to a host-managed location or accept an output path. Inspect the actual result and copy project inputs into the required project backup directory before processing. Do not assume a common generated-media directory or direct-save option.
- Codex-specific evidence boundary: some prior Codex workflow guidance used `image_gen` as a candidate native tool and `$CODEX_HOME/generated_images/` as a candidate output path. These are session- and repository-specific observations, not a claim that `image_gen` is available in every Codex session or that this path is a vendor-guaranteed default. At each use, check that the current session actually exposes a suitable image tool, then inspect the returned result and actual output path before copying the original into the project's required backup directory. If either is unavailable or differs, follow the observed tool result; do not infer a path. This does not establish Codex audio generation availability.
- Audio generation availability is host/session-specific. Use an available native audio tool where present, or the explicitly configured optional API route; otherwise use the workflow's offline synthesis options where suitable and label their output accurately.

## Lifecycle checks and scheduling

| Host | Documented lifecycle behavior |
|---|---|
| Codex | `hooks.json` or inline TOML hooks are documented at user, trusted-project, and system layers; non-managed hooks require review/trust. Scheduled-task management is a desktop-app feature, not a general CLI/IDE lifecycle contract. Plugin-bundled hook installation has narrower support than local hooks. |
| Claude Code | Lifecycle hooks are configured through settings/plugins and support command, HTTP, prompt, and agent handlers. Scheduled tasks are surface-specific (Desktop/cloud). |
| TRAE | Global/project `hooks.json` documents SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, and Notification. Imported Claude hooks can have differing payload/return semantics and require adaptation. |
| DSH | Typed plugin/event lifecycle interception is documented; Claude/Codex bridges map configurations and can differ semantically. Host-managed schedules exist in supported presets. |
| WorkBuddy | Public docs reviewed describe skills, experts, and tool-call/multi-agent orchestration, but do not establish a general project/user lifecycle-hook contract or generic scheduled-workflow format. |
| Other hosts | Do not assume hook names, payloads, blocking behavior, trust rules, or scheduling support from another host. Verify the target host's current documentation and runtime; otherwise perform the check explicitly as part of the workflow and record evidence. |

Lifecycle hooks and scheduled tasks are distinct capabilities. A skill instruction does not itself install or activate either one.

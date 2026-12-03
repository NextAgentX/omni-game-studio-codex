# Adapter authoring guide

`targets.json` is the versioned compatibility registry consumed by the package builder and host adapters. It has a stable `schema_version` and one record per install surface. Keep Codex App and Codex CLI as separate records because their installation and verification surfaces differ.

## Record fields

- `id`: stable, lowercase target key; do not rename it after consumers depend on it.
- `display_name`: user-facing host name.
- `install_surface`: the specific app, CLI, or IDE surface this record describes.
- `distribution`: documented or intended way the adapter reaches that surface.
- `skill_mode`, `role_mode`, `hook_mode`, `mcp_mode`: concise capability summary. Preserve documented limits and mark gaps as unknown rather than implying support.
- `adapter_manifest`: repository-relative path to the host adapter manifest. Every non-planned target must point to an existing file. A planned target may reserve a future path.
- `status`: `planned`, `packaged`, `install-verified`, or `behavior-verified`.
- `source_urls`: first-party references backing capability statements.

## Status evidence

Use `planned` until the host package is built. `packaged` means a package exists, not that installation or behavior was verified. Advance to `install-verified` only with evidence of a successful install on the named surface. Advance to `behavior-verified` only with a clean-session transcript showing discovery, specialist routing, available role delegation or inline fallback, resolved package resources, and honest reporting of unsupported capabilities. Record evidence alongside the adapter documentation; do not infer behavior from a manifest's presence.

Codex App and Codex CLI currently remain `packaged` and point to the existing Codex plugin manifest to preserve the established package and install paths. Do not relocate or replace that package as part of adapter work.

## Packaged targets and support status

The registry contains 19 rows. Every row is currently `packaged`: packages are buildable, while host installation/runtime behavior is unverified without host transcripts. `behavior-verified` requires the clean-session evidence described above. Official vendor capability claims and source URLs are maintained in [compatibility research](../docs/research/agent-platform-compatibility.md); detailed installation instructions are authoritative in [INSTALL.md](../INSTALL.md).

| Target | Package | Skills | Roles / delegation | Hooks | MCP | Status and caveat |
|---|---|---|---|---|---|---|
| Codex App | Existing marketplace plugin | Native skills | TOML agents | Trust-controlled hooks | Shared Codex config | `packaged`; separate desktop surface |
| Codex CLI | Existing marketplace plugin | Native skills | TOML agents | Local/trusted project | Shared Codex config | `packaged`; separate CLI surface |
| [Claude Code](claude-code/README.md) | Native plugin | Shared skills | 25 generated Markdown agents | Not bundled | Not bundled | `packaged`; local build, not marketplace publication |
| [Antigravity](antigravity/README.md) | Native plugin | `skills/` | Delegate-only agents, six-tool allowlist | Not bundled | Not bundled | `packaged`; sandbox and UI route vary |
| [Cursor](cursor/README.md) | Local plugin directory | Plugin skills | Native agents | Not bundled | Not bundled | `packaged`; marketplace route is for published entries |
| [Devin CLI](devin-cli/README.md) | Linked local plugin | Namespaced skills | Local CLI/Desktop only | Optional, not bundled | Optional, not bundled | `packaged`; enterprise policy may disable |
| [Factory Droid](factory-droid/README.md) | Local marketplace plugin | Plugin skills | Task-callable droids | Not bundled | Not bundled | `packaged`; managed policy applies |
| [Gemini CLI](gemini-cli/README.md) | Native extension | Consent-based skills | Extension agents preview | Not bundled | Not bundled | `packaged`; trust and preview/version caveats |
| [GitHub Copilot CLI](github-copilot-cli/README.md) | Agent Plugins 1.0 local marketplace | Plugin skills | CLI-specific agents | Not bundled | Not bundled | `packaged`; requires compatible CLI/policy |
| [Grok Build CLI](grok-build-cli/README.md) | Trusted local marketplace plugin | Plugin skills | Plugin agents | Not bundled | Not bundled | `packaged`; install, trust, enable are separate |
| [Kimi Code](kimi-code/README.md) | Native plugin | Namespaced skills | Plugin agents (0.31.0+) | Beta, not bundled | Optional, not bundled | `packaged`; swarm excluded |
| [OpenCode](opencode/README.md) | Native skill/config files | `.opencode/skills` | User-configured | Not configured | User-configured | `packaged`; V1/V2 config differs |
| [Pi](pi/README.md) | Native Git package | Package skills | Optional companion tools | Compaction lifecycle extension | User-configured | `packaged`; trust required for project install |
| [Qwen Code](qwen-code/README.md) | Native extension | Native skills | Markdown agent profiles | Not configured | Not configured | `packaged`; not portable Agent Plugins v1 |
| [Hermes Agent](hermes-agent/README.md) | Opt-in native plugin | Namespaced read-only skills | Native subagents (not bundled) | Passive post-compaction observer | User-configured | `packaged`; review Python plugin/version |
| [Muse Code](muse/README.md) | Claude-compatible plugin + project hook | Plugin skills | Rollout/build dependent | Approved SessionStart only | Not included | `packaged`; workspace trust/approval required |
| [DeepSeek Harness](dsh/README.md) | Project skill directories | Shared skills | Provider configured separately | Unknown/not assessed | User-configured | `packaged`; no universal role file |
| [WorkBuddy](workbuddy/README.md) | Individual Skill bundles | Skills only | Expert/Expert Team deferred | Unknown in reviewed docs | Not required | `packaged`; each skill imported separately |
| [TRAE IDE](trae/README.md) | Project skill/agent files | `.trae/skills` | Markdown subagents, beta setting | Not bundled | Not bundled | `packaged`; path varies by client edition |

Use [INSTALL.md](../INSTALL.md) for repository-level build, install, update, and removal steps. Avoid describing a package as runtime-verified unless a clean-session transcript is recorded for that surface.

## Authoring workflow

1. Read the relevant host row and cited official sources in [the compatibility research](../docs/research/agent-platform-compatibility.md).
2. Add a native manifest and only the host-specific files needed for discovery, roles, hooks, or MCP. Keep canonical skills and shared scripts in `marketplace/plugins/omni-game-studio/`.
3. Update the matching registry record, cite primary sources, and describe unknowns explicitly.
4. Keep host installation instructions and verification evidence with that adapter.
5. Run `python -m unittest tools.tests.test_adapter_registry -v` after changing the registry. Package generation and host runtime verification are separate tasks.

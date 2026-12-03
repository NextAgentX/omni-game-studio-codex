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

## Available packages

`packaged` means the payload can be generated from this repository. It does not prove host installation or runtime behavior; none of the rows below has a clean-session behavior transcript.

| Install surface | Package | Current contents and limits |
|---|---|---|
| Codex App | `packaged` | Existing marketplace plugin; desktop install and CLI remain separate registry rows. |
| Codex CLI | `packaged` | Existing marketplace plugin and local configuration. |
| [Claude Code](claude-code/README.md) | `packaged` | Shared skills and 25 TOML-derived Markdown agents; local plugin build is distinct from Marketplace publication. |
| [DeepSeek Harness](dsh/README.md) | `packaged` | Shared skills installed directly under `.agents/skills`; provider-backed delegation is configured separately in DSH. |
| [WorkBuddy](workbuddy/README.md) | `packaged` | 33 individual Skill bundles with localized metadata; Expert/Expert Team are deferred. |
| [TRAE IDE](trae/README.md) | `packaged` | Shared skills and 25 TOML-derived Markdown agents; agent discovery requires the Subagents Directory beta setting. |

Use [INSTALL.md](../INSTALL.md) for repository-level build, install, update, and removal steps. Avoid describing a package as runtime-verified unless a clean-session transcript is recorded for that surface.

## Authoring workflow

1. Read the relevant host row and cited official sources in [the compatibility research](../docs/research/agent-platform-compatibility.md).
2. Add a native manifest and only the host-specific files needed for discovery, roles, hooks, or MCP. Keep canonical skills and shared scripts in `marketplace/plugins/omni-game-studio/`.
3. Update the matching registry record, cite primary sources, and describe unknowns explicitly.
4. Keep host installation instructions and verification evidence with that adapter.
5. Run `python -m unittest tools.tests.test_adapter_registry -v` after changing the registry. Package generation and host runtime verification are separate tasks.

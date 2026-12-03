# Expanded Adapter Plan Task 2

Status **DONE**. Implemented on `codex/multi-agent-adapters`, starting at `5e7dd9e07221d2d46e678efbe0562ac57d8b1aa9`. Adapter and test changes are committed as `2ff2811` (`Add native OpenCode Pi Qwen Hermes Muse adapters`).

## Implemented packages

| Adapter | Native package contract | Version and capability boundaries |
| --- | --- | --- |
| `adapters/opencode/` | Adapter manifest with separate V1/V2 config fragments and tool maps; canonical skills under `.opencode/skills`. | Documents the `plugin` vs `plugins` config difference and that V1 plugin implementations do not run on V2. This package uses native skills and no executable plugin, hook, or MCP server. |
| `adapters/pi/` | Git-installable `pi-package` with canonical skills and `extensions/startup.ts`. | Registers Pi's `session_before_compact`, `session_compact`, and `session_compact_failed` lifecycle events. Subagent and task-list integration remains optional and is not bundled. Package version is `3.7.1`. |
| `adapters/qwen-code/` | Native `qwen-extension.json` with native skills and Markdown agent profiles. | Separates the native extension path from Agent Plugins v1. Documents that portable v1 does not activate commands, agents, hooks, client namespaces, or legacy SSE MCP. Package version is `3.7.1`. |
| `adapters/hermes-agent/` | Native `plugin.yaml` and Python `register(ctx)` package, registering canonical skills and a `post_compaction` observer. | The observer fires after committed compaction and its return is ignored; it cannot inject skill content. No behavior is claimed for the event beyond observation. Plugin version is `3.7.1`. |
| `adapters/muse/` | Claude-compatible plugin manifest and a project `.muse/hooks.json` SessionStart hook with its script. | Plugin review and hook approval stay user-controlled. The README documents workspace trust, explicit approval, platform differences, and rollout-dependent features. Plugin version is `3.7.1`. |

All five manifests map canonical skills and applicable scripts, templates, and references from `marketplace/plugins/omni-game-studio`. No full skill copies are hand-maintained. Exactly the five owned registry rows changed; the eight Task 1 mappings and Codex App/CLI records remain intact. All five targets are `packaged`, with runtime installation and behavior unverified.

Per-host READMEs include build/install guidance, first-party documentation links, the access date (2026-12-03), and runtime limits.

## Decisions and self-review

- OpenCode's V1 and V2 config files are separate because the same command/install surface is used by two versions and plugin APIs are incompatible. Config and tool maps describe native locations; they do not install plugins or declare executable tools.
- Pi uses its native Git package format. The startup extension includes the required compaction lifecycle event registrations, while companion delegation/task-list packages remain optional.
- Qwen uses its documented native extension format. The README describes Agent Plugins v1 limits separately rather than implying that portable v1 activates native extension components.
- Hermes uses the native plugin API and its `post_compaction` observer event. The callback is observational and returns no value; documentation does not repeat a false “missing event” claim.
- Muse packages a Claude-compatible skill plugin and the separate project hook files. Installation, workspace trust, and hook review are manual; no approval is pre-granted.
- The builder and canonical skill source were not modified. The generated `build/` tree remains untracked and was not staged.

## Verification

| Check | Evidence |
| --- | --- |
| RED | Before adapter implementation, `python -m unittest tools.tests.test_agent_adapter_manifests.NativePackageAdapterTests -v` exited 1 with five failures, one for each target's missing `adapter.json` mapping (the registry still pointed at its planned `manifest.json`). |
| Build | `python tools/build_agent_packages.py --target all --out build/agent-packages-expanded-2` exited 0 and emitted 19 package directories. All five required output roots exist: OpenCode, Pi, Qwen Code, Hermes Agent, and Muse. |
| Package payload | The contract test rebuilds all targets in a temporary directory and verifies the five native entry points and that each package contains the complete canonical skill inventory. A separate output scan found no `__pycache__`, `.pyc`, or `.pyo` in the expanded build. |
| GREEN | `python -m unittest tools.tests.test_agent_adapter_manifests.NativePackageAdapterTests -v` — 6 passed. |
| Full tools suite | `python -m unittest discover -s tools/tests -q` — 65 passed. |
| Patch hygiene | `git diff --cached --check` passed before the implementation commit. |

## Concerns

No host product was installed, no marketplace was published, and no runtime behavior was tested. Host version APIs and platform rollout may change; in particular, validate the Pi extension and Muse's approved hook on the intended host build before relying on them. OpenCode has separate versioned native configuration but no executable plugin payload. The Muse hook is packaged separately from the Claude-compatible skills plugin and must be copied, trusted, and approved by the user.

## Commit

- Implementation and tests: `2ff2811` — `Add native OpenCode Pi Qwen Hermes Muse adapters`.
- This report is committed separately after the implementation so it can record the implementation commit.

# Expanded Adapter Plan Task 1

Status **DONE**. All eight rows are `packaged`. Task 1 ran in the shared worktree on `codex/multi-agent-adapters`, starting at `4a41a9fe076ec27cb90e71621ee35c03b1fa27ec`.

## Implemented packages

| Adapter folder | Native package entry | Roles and documented limits |
| --- | --- | --- |
| `adapters/antigravity/` | Root `plugin.json` | Bundled Markdown subagents explicitly set `subagent: true`. The README covers CLI installation and the documented IDE/App plugin directories. Required MCP variables can defer activation on the host. |
| `adapters/cursor/` | `.cursor-plugin/plugin.json` | Native agents and explicit skill paths. The local development installation uses `~/.cursor/plugins/local/`. Cursor introduced marketplace plugins in 2.5. |
| `adapters/devin-cli/` | `.devin-plugin/plugin.json` | `"platforms": ["local"]` scopes this payload to Devin CLI/Desktop, where plugin subagents load. The README documents linked updates, enterprise controls, and the host's best-effort, fail-open plugin hooks. |
| `adapters/factory-droid/` | `.factory-plugin/marketplace.json` plus nested `.factory-plugin/plugin.json` | Task-callable `droids/`. The local catalog directory basename matches the registered name. User-scoped installation remains subject to managed policy. |
| `adapters/gemini-cli/` | Root `gemini-extension.json` | Extension agents retain the preview label. The README covers extension install consent, workspace trust, skill activation prompts, and the documented agent setting. |
| `adapters/github-copilot-cli/` | `.github/plugin/marketplace.json` plus nested Agent Plugins 1.0 `plugin.json` | Copilot CLI-specific `com.github.copilot/agents/*.agent.md`. Directory-backed catalog and organization/MDM precedence documented. |
| `adapters/grok-build-cli/` | `.grok-plugin/marketplace.json` plus nested `plugin.json` | Plugin-qualified agents. The README describes separate installation, enabled state, and explicit trust, including metadata-only listings for untrusted agents. |
| `adapters/kimi-code/` | Root `kimi.plugin.json` | Plugin-provided custom agents were introduced in 0.31.0. The README preserves the hooks beta caveat, leaves experimental swarm workflows out of the package, and documents managed copies and enablement. |

Each folder contains the builder descriptor and an installation and capability README with first-party sources. The three catalog-based targets ship local catalogs with relative entries that resolve to the nested plugin. The shared skills, scripts, templates, and references map directly from the canonical plugin tree. All targets carry the canonical release version, 3.7.1, and have 33 skills and 25 specialist roles. No payload declares hook commands, startup injection, or MCP servers.

## Decisions and self-review

- Reused Wave One's minimal name/description Markdown role files for the six compatible loaders. The two formats needing different representations have native copies generated from the canonical TOML role prompts. Tests compare all shipped role names, descriptions, and bodies against the TOML sources.
- Selected local install routes where vendors also support publishing. GitHub Copilot CLI uses the documented Agent Plugins 1.0 schema and CLI namespace. Cursor uses the first-party Cursor plugin repository and release notes because the earlier documentation URLs now redirect to Grok Build. Devin uses the official extensibility URLs and limits the plugin itself to the local platform.
- The status contract accepts future evidence-backed status upgrades so later verification can change the registry independently. At this revision, exactly the eight owned records changed and all eight are `packaged`.
- Reviewed the staged mappings, native manifests, role layout, generated profile content, guide sources, registry scope, and whitespace. The reported artifact includes the final guides. Byte comparison against the source mappings passed for all eight payloads after removing Python caches copied from the local checkout by the generic builder.
- Scope covers the eight adapter folders, eight registry records in `adapters/targets.json`, the shared manifest test file, and this report. The shared builder, canonical skills and resources, prior adapter implementations, and root install and compatibility docs have no diff.

## Verification

| Check | Evidence |
| --- | --- |
| RED | `python -m unittest tools.tests.test_agent_adapter_manifests.MarketplaceAdapterTests -v` exited 1 with eight `Missing adapter manifest` assertion failures, one per owned target, before implementation. |
| Build | `python tools/build_agent_packages.py --target all --out build/agent-packages-expanded-1` exited 0 from an absent output root. It generated 14 package directories including the eight new targets. Registry promotion followed this build. |
| GREEN | `python -m unittest tools.tests.test_agent_adapter_manifests.MarketplaceAdapterTests -v` exited 0 with 8 passing tests. Each test builds a fresh target package and checks native entry points, referenced resources, role content, and declared capability limits. |
| Repository tooling | `python -m unittest discover -s tools/tests -q` exited 0 with 57 passing tests. |
| Canonical plugin regressions | From `marketplace/plugins/omni-game-studio`, `python -m unittest discover -s tests -q` exited 0 with 61 passing tests. |
| Repository validator | `python tools/validate_repo.py` exited 0 with 385 checks passed, zero warnings, and zero errors. |
| Patch hygiene | `git diff --cached --check` passed. |

## Independent review and repair

An independent review found that Antigravity's 25 bundled agents were marked as subagents but had no explicit permitted tools, and that package builds could copy local Python cache artifacts from a used checkout. The Antigravity custom-subagent docs specify an empty default tool list, while the plugin guide documents a plugin default of all tools; the adapter now uses an explicit documented allowlist to avoid relying on either default. The profiles set `mainAgent: false`, `subagent: true`, and `commandExecutionPolicy: sandbox`, with `read_file`, `edit_file`, `write_file`, `run_command`, `search_web`, and `send_message`.

The shared role generator now renders this Antigravity-specific metadata, and both generator and package-contract tests assert it. The shared package builder omits `__pycache__`, `.pyc`, and `.pyo` during recursive copies; its regression test checks cache directories and standalone bytecode files.

Post-repair independent review approved with no findings. Verification on the repair snapshot:

| Check | Result |
| --- | --- |
| Agent role generation tests | `python -m unittest tools.tests.test_agent_adapter_generation.AgentAdapterGenerationTests -v` — 3 passed |
| Package builder tests | `python -m unittest tools.tests.test_agent_package_builder.PackageBuilderTests -v` — 17 passed |
| Expanded adapter contract tests | `python -m unittest tools.tests.test_agent_adapter_manifests.MarketplaceAdapterTests -v` — 8 passed |
| All currently packageable targets | Fresh all-target build — 14 packages; no `__pycache__`, `.pyc`, or `.pyo` in output |
| Repository validation | `python tools/validate_repo.py` — 385 checks, zero warnings/errors |

Runtime install and behavior remain unverified for these eight targets; the adapter registry remains `packaged` pending runtime evidence.

## Concerns

Host installation, clean-session discovery and delegation, and marketplace publication remain unverified. Kimi's hooks beta label follows the first-party beta reference cited alongside the current plugin hook documentation. The package omits hook declarations.

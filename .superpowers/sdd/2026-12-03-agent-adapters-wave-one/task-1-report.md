# Wave One Task 1 Report: Claude Code Adapter

## Delivered

- Added a native Claude Code plugin payload with shared skills, scripts, templates, references, generated role definitions, and the host tool map.
- Added a deterministic, reusable TOML-to-Markdown role renderer. It derives `name` and `description` frontmatter and preserves each `developer_instructions` value exactly in the body. Generated all 25 roles under `adapters/claude-code/agents/`.
- Marked only the Claude Code registry row `packaged`; corrected its manifest path to `adapters/claude-code/adapter.json`.
- Documented local development with `claude --plugin-dir ...` separately from marketplace installation. The plugin has not been runtime-tested, marketplace-installed, or published.
- Did not include Claude hooks or MCP configuration. The package maps canonical shared resource directories and does not copy Codex plugin metadata or hooks.
- Fix round 1: documented a fresh output directory per package build because the builder rejects non-empty outputs, and made the `claude --plugin-dir` example use that output path. The renderer now removes only direct `.md` files from its generated role directory before writing current roles, so renamed/deleted TOML roles cannot remain in the packaged tree; non-Markdown files and nested directories are preserved.

## Commands and outcomes

| Command | Outcome |
|---|---|
| `python tools/generate_agent_adapter_roles.py` | Passed; generated 25 role definitions. |
| `python -m unittest tools.tests.test_agent_adapter_generation tools.tests.test_agent_adapter_manifests.ClaudeAdapterTests tools.tests.test_adapter_registry -v` | Passed; 14 tests. |
| `python tools/build_agent_packages.py --target claude-code --out build/agent-packages` | Did not complete because the existing package output directory was non-empty; the builder intentionally refuses to overwrite package output. |
| `python tools/build_agent_packages.py --target claude-code --out build/agent-packages-task1` | Passed; created `build/agent-packages-task1/claude-code/omni-game-studio/`. |
| `claude plugin validate build/agent-packages-task1/claude-code/omni-game-studio` | Default validation passed with warnings. It found the plugin manifest, 33 skills, and 25 agents. It warned about missing author metadata; its directory-readiness diagnostics also reported a missing license and icon. `--profile directory` was not run. |
| `python tools/validate_repo.py` | Passed; 254 checks, 0 warnings, 0 errors. |
| `git diff --check` | Passed; no whitespace errors. |

## Fix round 1 checks

| Command | Outcome |
|---|---|
| `python -m unittest tools.tests.test_agent_adapter_generation -v` | Passed; 2 tests, including exact parity for all 25 TOML roles and stale Markdown cleanup while preserving non-Markdown and nested files. |
| `python -m unittest tools.tests.test_agent_adapter_manifests.ClaudeAdapterTests -v` | Passed; 2 Claude manifest and package-tree tests. |
| `python tools/build_agent_packages.py --target claude-code --out build/agent-packages-claude-fix-r1-02` | Passed; built into a fresh output directory. |
| `claude plugin validate build/agent-packages-claude-fix-r1-02/claude-code/omni-game-studio` | Default validation passed with warnings; recognized 33 skills and 25 agents. It warned about missing author metadata; directory-readiness diagnostics reported the missing license and icon. `--profile directory` was not run. Runtime and marketplace install remain unverified. |
| `python tools/validate_repo.py` | Passed; 254 checks, 0 warnings, 0 errors. |
| `git diff --check` | Passed; no whitespace errors. |

## Limits

The CLI validator did not perform runtime loading or marketplace installation. Marketplace directory readiness is incomplete: author attribution, a license, and an icon are absent. The strict `--profile directory` mode was not run. No values were invented for missing metadata. Marketplace repository coordinates are also not defined, so the README shows the install command shape with a placeholder.

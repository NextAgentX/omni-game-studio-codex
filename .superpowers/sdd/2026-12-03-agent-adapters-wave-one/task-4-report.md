# Wave One Task 4: TRAE adapter report

## Result

Added the TRAE adapter package with project-scoped `.trae/skills/` and `.trae/agents/` payloads. The 25 role files are generated from canonical `subagents/*.toml`; each file retains the TOML name, description, and instruction body. The registry now points to `adapters/trae/adapter.json` and marks the adapter `packaged`.

The README documents project and global skill locations, the client-edition caveat for global agents, the Subagents Directory beta setting, optional project MCP configuration, and the hook payload/response caveat. No hooks or MCP configuration are packaged. TRAE runtime discovery and delegation were not verified in a clean session.

## Commands and results

- `python tools/generate_agent_adapter_roles.py --host trae --out-dir adapters/trae/agents` — generated 25 role definitions.
- `python -m unittest tools.tests.test_agent_adapter_manifests.TRAEAdapterTests -v` — 3 tests passed.
- `python -m unittest tools.tests.test_adapter_registry -v` — 11 tests passed.
- `python tools/build_agent_packages.py --target trae --out build/agent-packages-trae-task4-20261203` — built `trae/omni-game-studio`; package tree contains 25 agent Markdown files and the shared skills tree.

## Limits

Package build success establishes valid source mappings and generated package contents only. It does not establish installation, TRAE runtime discovery, delegation, hooks, or MCP server behavior. The global agent location depends on TRAE client edition, and the beta setting must be enabled for subagent discovery.

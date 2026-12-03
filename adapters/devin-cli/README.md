# Omni Game Studio for Devin CLI

## Build and install

Build from the repository root into a fresh output directory.

```text
python tools/build_agent_packages.py --target devin-cli --out build/agent-packages-devin-cli
```

Sign in with `devin auth login`, then run `devin plugins install --local ./build/agent-packages-devin-cli/devin-cli/omni-game-studio`. This links the package on the current machine. Keep the linked folder in place and refresh its payload before opening a new session. A repository-backed install uses `devin plugins install <source>` and `devin plugins update omni-game-studio`. Enterprise policy can disable CLI plugins.

The plugin root is `./build/agent-packages-devin-cli/devin-cli/omni-game-studio`. It contains `.devin-plugin/plugin.json`, the shared `skills/`, `scripts/`, `templates/`, and `references/` directories, and native role profiles.

## Discovery and permissions

- **Skills**. `/omni-game-studio:<skill>` exposes ordinary SKILL.md files.
- **Roles**. Plugin subagents load in local Devin CLI/Desktop only.
- **Hooks**. Optional lifecycle hooks are best effort and fail open. Payload omits them.
- **MCP**. Optional plugin .mcp.json or mcpServers. CLI OAuth uses devin mcp login. Payload omits MCP servers.

Try `/omni-game-studio:omni-game-studio`. The native manifest limits this package to the local platform because its bundled roles are for local CLI/Desktop agents. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://docs.devin.ai/cli/extensibility/plugins/overview.md>
- <https://docs.devin.ai/cli/extensibility/skills/overview.md>
- <https://docs.devin.ai/cli/extensibility/hooks/overview.md>
- <https://docs.devin.ai/cli/extensibility/mcp/overview.md>

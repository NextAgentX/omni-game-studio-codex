# Omni Game Studio for Devin CLI

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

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

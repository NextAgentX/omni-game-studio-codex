# Omni Game Studio for Antigravity

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

## Discovery and permissions

- **Skills**. `skills/<name>/SKILL.md` with description-based routing.
- **Roles**. Plugin `agents/*.md` are delegate-only subagents. Each receives an explicit six-tool allowlist and runs shell commands under Antigravity's sandbox policy.
- **Hooks**. Optional plugin lifecycle hooks in hooks.json. Payload omits them.
- **MCP**. Optional mcp_config.json. Plugins declaring MCP variables start disabled until configured. Payload omits MCP servers.

Ask Antigravity to use `omni-game-studio` for a game workflow or invoke `/omni-game-studio`. Use `agy agents` to inspect bundled agent definitions. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://antigravity.google/docs/build-plugins>
- <https://antigravity.google/docs/plugins>
- <https://antigravity.google/docs/subagents>

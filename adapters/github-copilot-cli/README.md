# Omni Game Studio for GitHub Copilot CLI

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

## Discovery and permissions

- **Skills**. Agent Plugins 1.0 `skills/<name>/SKILL.md`.
- **Roles**. CLI-specific com.github.copilot/agents/*.agent.md.
- **Hooks**. Optional CLI hooks in com.github.copilot/hooks/hooks.json. Plugin activation is subject to managed policy. Payload omits hooks.
- **MCP**. Optional Agent Plugins 1.0 mcp.json. Payload omits MCP servers.

Ask for `omni-game-studio` to select the skill and use `/agent` to inspect available custom agents. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference>
- <https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli>

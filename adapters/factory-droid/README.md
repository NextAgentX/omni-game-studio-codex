# Omni Game Studio for Factory Droid

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

## Discovery and permissions

- **Skills**. Model-invoked `skills/<name>/SKILL.md`.
- **Roles**. Task-callable Markdown droids in droids/.
- **Hooks**. Optional plugin hooks. Managed policy can govern plugin activation. Payload omits hooks.
- **MCP**. Optional plugin mcp.json subject to managed policy. Payload omits MCP servers.

Ask for the `omni-game-studio` skill and inspect available specialists in `/droids`. Droid uses the Task tool to delegate to eligible droids. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://docs.factory.com/harness/plugins>
- <https://docs.factory.com/harness/subagents>
- <https://docs.factory.com/harness/hooks>
- <https://docs.factory.com/harness/mcp>
- <https://docs.factory.com/enterprise/internal-plugin-marketplaces>

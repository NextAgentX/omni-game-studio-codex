# Omni Game Studio for Cursor

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

## Discovery and permissions

- **Skills**. Plugin `skills/<name>/SKILL.md`.
- **Roles**. Plugin agents/*.md for native delegation.
- **Hooks**. Optional plugin hooks. Payload omits them.
- **MCP**. Optional MCP configuration subject to Cursor permissions and team settings. Payload omits MCP servers.

Ask Cursor to use the `omni-game-studio` skill and, when available, delegate the specialist work to a bundled agent. Check the installed components in Cursor’s plugin settings. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://prod.cursor.com/changelog/2-5>
- <https://github.com/cursor/plugins>
- <https://github.com/cursor/plugins/blob/main/create-plugin/skills/create-plugin-scaffold/SKILL.md>
- <https://prod.cursor.com/blog/marketplace>

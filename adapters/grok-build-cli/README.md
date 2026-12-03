# Omni Game Studio for Grok Build CLI

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

## Discovery and permissions

- **Skills**. Enabled and trusted plugin `skills/<name>/SKILL.md` with slash access.
- **Roles**. Enabled and trusted plugin agents/*.md use the plugin-name:agent-name namespace.
- **Hooks**. Optional plugin hooks require an enabled, trusted plugin. Payload omits them.
- **MCP**. Optional plugin .mcp.json requires an enabled, trusted plugin. Payload omits MCP servers.

Use the slash skill picker for `omni-game-studio`. Bundled specialists use the `omni-game-studio:<agent-name>` namespace. Untrusted plugin agents can be listed by metadata while their prompts are withheld. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/09-plugins.md>
- <https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/16-subagents.md>
- <https://docs.grok.com/build/features/skills-plugins-marketplaces>
- <https://docs.grok.com/build/whats-new>

# Omni Game Studio for Kimi Code

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

## Discovery and permissions

- **Skills**. Qualified `/skill:omni-game-studio:<skill>` with plugin enabled.
- **Roles**. Enabled plugin agents/*.md. Experimental swarm workflows are outside this package.
- **Hooks**. Optional lifecycle hooks (beta) run only while enabled. Payload omits them.
- **MCP**. Optional mcpServers in kimi.plugin.json, managed from /plugins. Payload omits MCP servers.

Try `/skill:omni-game-studio:omni-game-studio`. For specialist work, ask the main agent explicitly to delegate to the appropriate bundled agent. Kimi’s session-start skill is a separate optional manifest feature. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/customization/plugins.md>
- <https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/customization/agents.md>
- <https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/customization/hooks.md>
- <https://github.com/MoonshotAI/kimi-cli/blob/main/docs/en/customization/hooks.md>
- <https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/reference/tools.md>
- <https://github.com/MoonshotAI/kimi-code/blob/main/docs/en/release-notes/changelog.md>

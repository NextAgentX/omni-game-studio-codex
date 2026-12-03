# Omni Game Studio for Gemini CLI

## Build and install

For the authoritative build, install, update, and removal steps, use the repository-level [installation guide](../../INSTALL.md).

## Discovery and permissions

- **Skills**. Extension `skills/<name>/SKILL.md` with activation consent.
- **Roles**. Extension agents/*.md are a preview feature.
- **Hooks**. Optional extension hooks in hooks/hooks.json. Workspace trust restricts extension management. Payload omits hooks.
- **MCP**. Optional mcpServers in gemini-extension.json under host security settings. Payload omits MCP servers.

Inspect `/skills list`, ask for a task that matches `omni-game-studio`, and approve activation if prompted. Preview extension agents need a Gemini CLI build with subagents enabled. Current documented settings use `experimental.enableAgents`. When a role is unavailable, continue inline and disclose that fallback. Resolve shared scripts, templates, and references from the installed plugin root.

Package status is `packaged`. Host installation and clean-session behavior are unverified.

## Official sources

- <https://geminicli.com/docs/extensions/reference/>
- <https://geminicli.com/docs/cli/skills/>
- <https://geminicli.com/docs/core/subagents/>
- <https://geminicli.com/docs/hooks/>
- <https://geminicli.com/docs/cli/trusted-folders/>

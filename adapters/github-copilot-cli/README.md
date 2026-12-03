# Omni Game Studio for GitHub Copilot CLI

## Build and install

Build from the repository root into a fresh output directory.

```text
python tools/build_agent_packages.py --target github-copilot-cli --out build/agent-packages-github-copilot-cli
```

Use a Copilot CLI build that supports Agent Plugins 1.0. Run `copilot plugin marketplace add ./build/agent-packages-github-copilot-cli/github-copilot-cli/omni-game-studio-marketplace`, then `copilot plugin install omni-game-studio@omni-game-studio-marketplace`. Organization or MDM settings can require or block plugins. The source entry in this directory-backed catalog loads live from the referenced plugin folder. After replacing the local build, use `/restart` or start a new session. For cached sources, use `copilot plugin update omni-game-studio`.

The plugin root is `./build/agent-packages-github-copilot-cli/github-copilot-cli/omni-game-studio-marketplace/omni-game-studio`. It contains `plugin.json`, the shared `skills/`, `scripts/`, `templates/`, and `references/` directories, and native role profiles.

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

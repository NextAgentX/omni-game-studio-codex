# Omni Game Studio for Kimi Code

## Build and install

Build from the repository root into a fresh output directory.

```text
python tools/build_agent_packages.py --target kimi-code --out build/agent-packages-kimi-code
```

Kimi Code CLI introduced plugin-provided agents in 0.31.0. In a build with that support, run `/plugins install ./build/agent-packages-kimi-code/kimi-code/omni-game-studio`. Inspect it in `/plugins`, enable it if needed, then run `/reload` or start a new session. Local installs are copied to Kimi’s managed directory. To update the local copy, reinstall from the fresh build and reload. Organization-managed policy can limit which plugins can be installed or enabled.

The plugin root is `./build/agent-packages-kimi-code/kimi-code/omni-game-studio`. It contains `kimi.plugin.json`, the shared `skills/`, `scripts/`, `templates/`, and `references/` directories, and native role profiles.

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

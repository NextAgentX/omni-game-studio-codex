# Omni Game Studio for Antigravity

## Build and install

Build from the repository root into a fresh output directory.

```text
python tools/build_agent_packages.py --target antigravity --out build/agent-packages-antigravity
```

From the repository root, run `agy plugin install ./build/agent-packages-antigravity/antigravity/omni-game-studio`. Use `agy plugin list` or the interactive `/plugin` manager to inspect the installation. To refresh a CLI-installed copy, rebuild, run `agy plugin uninstall omni-game-studio`, and install the fresh build. For the App or standalone IDE, copy the plugin folder into the workspace `.agents/plugins/` or the global `~/.gemini/config/plugins/`, then inspect the loaded components in Customizations.

The plugin root is `./build/agent-packages-antigravity/antigravity/omni-game-studio`. It contains `plugin.json`, the shared `skills/`, `scripts/`, `templates/`, and `references/` directories, and native role profiles.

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

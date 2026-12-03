# Omni Game Studio for Grok Build CLI

## Build and install

Build from the repository root into a fresh output directory.

```text
python tools/build_agent_packages.py --target grok-build-cli --out build/agent-packages-grok-build-cli
```

Run `grok plugin marketplace add ./build/agent-packages-grok-build-cli/grok-build-cli/omni-game-studio-marketplace`. Review the package and, if you trust it, run `grok plugin install omni-game-studio --trust`. Installation, enabled state, and trust are distinct. Check them in `/plugins` or with `grok plugin list`. If the plugin is disabled, use `grok plugin enable omni-game-studio` after reviewing it. To refresh, update the registered catalog with `grok plugin marketplace update` and then run `grok plugin update omni-game-studio`. Start a new session or refresh the Plugins tab to inspect the result. This layout targets the Terminal UI.

The plugin root is `./build/agent-packages-grok-build-cli/grok-build-cli/omni-game-studio-marketplace/omni-game-studio`. It contains `plugin.json`, the shared `skills/`, `scripts/`, `templates/`, and `references/` directories, and native role profiles.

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

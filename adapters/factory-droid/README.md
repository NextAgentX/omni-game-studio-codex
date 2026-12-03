# Omni Game Studio for Factory Droid

## Build and install

Build from the repository root into a fresh output directory.

```text
python tools/build_agent_packages.py --target factory-droid --out build/agent-packages-factory-droid
```

Run `droid plugin marketplace add ./build/agent-packages-factory-droid/factory-droid/omni-game-studio-marketplace`, then `droid plugin install omni-game-studio@omni-game-studio-marketplace --scope user`. Keep the marketplace folder name `omni-game-studio-marketplace` so it registers under that name. Use `/plugins` to inspect activation. To update, refresh the catalog with `droid plugin marketplace update omni-game-studio-marketplace` and run `droid plugin update omni-game-studio@omni-game-studio-marketplace --scope user`. Organization-managed settings take precedence.

The plugin root is `./build/agent-packages-factory-droid/factory-droid/omni-game-studio-marketplace/omni-game-studio`. It contains `.factory-plugin/plugin.json`, the shared `skills/`, `scripts/`, `templates/`, and `references/` directories, and native role profiles.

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

# Omni Game Studio for OpenCode

## Build and install

```text
python tools/build_agent_packages.py --target opencode --out build/agent-packages-opencode
```

The output package contains canonical skills under `.opencode/skills` and shared scripts, templates, and references. Copy the contents into the project, then merge the matching version config fragment into the project's `opencode.jsonc`. The fragment leaves plugins empty; no plugin is installed or enabled by this package.

Select `opencode-v1.jsonc` only for OpenCode V1 and `opencode-v2.jsonc` only for V2. The CLI name and default install locations overlap. OpenCode V2 uses a different plugin API; V1 plugin implementations do not run on V2. This package does not include a plugin implementation, so it avoids claiming cross-version plugin behavior.

Native `SKILL.md` files are discovered under `.opencode/skills/<name>/SKILL.md`. The tool maps are documentation of the version-specific configuration key and native resource locations; they do not register executable tools. Native agent and MCP configuration remains user-managed. Review and merge files before installing; no hook or MCP server is configured.

Package status is `packaged`; host installation and clean-session behavior are unverified.

## Official sources (accessed 2026-12-03)

- <https://opencode.ai/docs/plugins>
- <https://opencode.ai/docs/skills>
- <https://opencode.ai/docs/agents>
- <https://opencode.ai/docs/mcp-servers>
- <https://opencode.ai/docs/migrate-v1>

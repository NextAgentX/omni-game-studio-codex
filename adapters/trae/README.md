# Omni Game Studio for TRAE IDE

This package contains the shared `SKILL.md` skills and 25 generated Markdown subagent roles. Skill sources remain in the canonical shared skill tree; role prompts are generated from `subagents/*.toml`.

## Build

From the repository root, regenerate the role definitions and build into a new, empty output directory:

```sh
python tools/generate_agent_adapter_roles.py --host trae --out-dir adapters/trae/agents
python tools/build_agent_packages.py --target trae --out build/agent-packages-trae
```

The package installs skills to the project path `.trae/skills/`. For user-level skills, TRAE documents `~/.trae/skills/`; install the contents of the package's `.trae/skills/` there manually when needed.

Subagents install at `.trae/agents/`. Enable the **Subagents Directory** beta setting in TRAE IDE to discover them. The official guide lists `.trae-cn/agents/` for its user-level directory; confirm which client edition you use before copying these roles globally. Project-level `.trae/agents/` is the package target.

## Optional MCP configuration

MCP is independent of this skills and roles package. TRAE's project configuration belongs at `.trae/mcp.json`; select the runtime that matches your TRAE window. Example stdio server configuration (replace the command and arguments with an installed MCP server):

```json
{
  "mcpServers": {
    "example": {
      "command": "node",
      "args": ["/absolute/path/to/server.js"],
      "env": {}
    }
  }
}
```

This adapter does not configure or require an MCP server. Keep credentials and machine-specific values local.

## Hooks and verification limits

No `hooks.json` is included. TRAE documents `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PostToolUse`, `Stop`, and `Notification`, but this adapter has no hook event with an explicitly validated mapping and configured handler. TRAE warns that imported Claude hook payloads and responses differ, so Codex or Claude hook JSON must not be copied unchanged. Hook behavior is unassessed here.

The files have been generated and packaged, but TRAE runtime verification (discovery and delegation in a clean TRAE session) has not been performed.

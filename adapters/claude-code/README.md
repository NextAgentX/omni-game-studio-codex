# Omni Game Studio for Claude Code

This adapter packages the canonical Omni Game Studio skills and specialist roles for Claude Code. The local package build is for development and review; it does not publish or install the plugin in a marketplace.

## Build and try locally

From the repository root, regenerate role definitions and build the package:

```powershell
python tools/generate_agent_adapter_roles.py
python tools/build_agent_packages.py --target claude-code --out build/agent-packages
claude --plugin-dir build/agent-packages/claude-code/omni-game-studio
```

Use `claude --plugin-dir <path>` to load the local directory for development. This does not register a marketplace source or install a marketplace release.

## Marketplace distribution

Marketplace installation requires a marketplace repository/source and a published plugin entry. This repository package alone does not provide that publication step. Follow Claude Code's plugin marketplace workflow when publishing; do not treat a local `--plugin-dir` session as a marketplace install.

After a marketplace has been published and added to Claude Code, the install command follows this form:

```text
/plugin install omni-game-studio --marketplace <owner>/<repo>
```

Replace `<owner>/<repo>` with the actual marketplace repository; this adapter does not define or publish one.

## Included resources

The package contains the shared `skills/`, `scripts/`, `templates/`, and `references/` trees, plus generated Markdown agents under `agents/`. Each agent is rendered from `subagents/*.toml`; regenerate instead of editing generated prompts. See [`references/host-tool-map.md`](references/host-tool-map.md) for host-specific tool availability and resource lookup guidance.

No Claude hooks or MCP server configuration is included because this adapter has no supported Claude-specific hook integration or configured MCP server to package. Codex plugin metadata and hooks are not part of this Claude payload.

## Verification status

The package has been validated by repository and adapter tests and built locally. Claude Code runtime behavior, marketplace installation, and end-to-end delegation have **not been verified**. If the `claude` CLI is available, the build workflow may additionally run `claude plugin validate` against the built plugin directory; validator availability and version are environment-dependent.

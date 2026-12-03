# Omni Game Studio Skills for WorkBuddy

This adapter builds WorkBuddy Skill bundles from the canonical skill bodies in
`marketplace/plugins/omni-game-studio/skills`. Each bundle has the ZIP-ready
layout `skills/<skill-name>/SKILL.md` and includes a referenced shared resource
only when that skill links to it. The generator preserves the body after
canonical frontmatter exactly.

## Build

From the repository root, generate the WorkBuddy Skill tree and package it:

```sh
python tools/generate_workbuddy_packages.py
python tools/build_agent_packages.py --target workbuddy --out build/agent-packages-workbuddy
```

The output root must be new and empty for the package build. The result under
`workbuddy/omni-game-studio-skills/skills/` is ready to zip or import as Skill
content. Local generation prepares the files; marketplace upload and review
remain a separate user-controlled step.

## Scope

This package contains Skills only. WorkBuddy Experts and Expert Teams, including
role prompts and `AgentTool` orchestration, are deferred and are not included.
No Connector, MCP server, or external service is required. Generic lifecycle
hook support remains unknown in the reviewed public documentation.

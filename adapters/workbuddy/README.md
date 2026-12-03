# Omni Game Studio Skills for WorkBuddy

This adapter builds WorkBuddy Skill bundles from the canonical skill bodies in
`marketplace/plugins/omni-game-studio/skills`. Each bundle has the ZIP-ready
layout `skills/<skill-name>/SKILL.md` and includes a referenced shared resource
only when that skill links to it. The generator preserves the body after
canonical frontmatter exactly and writes the canonical English `description`
plus WorkBuddy's localized description fields.

## Build

From the repository root, generate the WorkBuddy Skill tree and package it:

```sh
python tools/generate_workbuddy_packages.py
python tools/build_agent_packages.py --target workbuddy --out build/agent-packages-workbuddy
```

The output root must be new and empty for the package build. Each child folder
under `workbuddy/omni-game-studio-skills/skills/` is one ZIP-ready WorkBuddy
Skill. Zip or import one `<skill-name>/` folder at a time so the archive root
contains `<skill-name>/SKILL.md`; do not upload the entire `skills/` directory
as one Skill. Local generation prepares the files; marketplace upload and
review remain a separate user-controlled step.

The generator owns only direct bundle directories in
`adapters/workbuddy/generated/skills/`. On rerun it replaces those bundles,
removing obsolete skills and resources. It refuses an unmarked non-empty output
directory and never removes paths outside the configured output directory.

## Scope

This package contains Skills only. WorkBuddy Experts and Expert Teams, including
role prompts and `AgentTool` orchestration, are deferred and are not included.
No Connector, MCP server, or external service is required. Generic lifecycle
hook support remains unknown in the reviewed public documentation.

## Reference

- [Official WorkBuddy Skill format](https://open.workbuddy.cn/en/docs/skill)

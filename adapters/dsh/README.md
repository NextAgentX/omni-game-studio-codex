# Omni Game Studio for DeepSeek Harness

This package distributes the shared `SKILL.md` tree through DSH's native
filesystem skill discovery. DSH scans project `.dsh/skills/` and
`.agents/skills/` roots; this package uses the latter. The same roots are
available in user scope beneath the configured DSH and agents home directories.

## Install

Build the package from the repository root:

```sh
python tools/build_agent_packages.py --target dsh --out build/agent-packages
```

Copy the generated `build/agent-packages/dsh/omni-game-studio/.agents/skills/omni-game-studio`
directory into the target project's `.agents/skills/` directory. The final
layout is `.agents/skills/omni-game-studio/<skill-name>/SKILL.md`. For a
user-wide installation, copy that same `omni-game-studio` directory beneath
the DSH user `.agents/skills/` root. DSH's filesystem skill provider discovers
the installed skills; no plugin registration file is required.

## Update

Rebuild with the same command and replace the existing
`.agents/skills/omni-game-studio` directory with the generated directory.
Replacing the directory removes skills that were deleted from the shared
package. Keep local customizations outside this generated directory.

## Delegation and limits

Skills are available to DSH's model-facing skill tool when its filesystem
provider and skill consumer are enabled. Delegation is separate: DSH composes a
provider on `ctx.subagents` and exposes it through the model-facing
`@deepseek-ai/dsh-tool-subagent` package. Provider options include
`@deepseek-ai/dsh-subagent-spawn-in-process`, ACP, Codex, Claude Code, and the
DSH SDK (`@deepseek-ai/dsh-subagent-dsh-sdk`). Each external provider needs its
own runtime, credentials, and configuration. The selected provider determines
child isolation, available tools, and persistence. This skills-only package
does not configure a provider, install the delegation tool, or define portable
role files. Configure provider-specific roles and prompts in the DSH host.

This adapter does not install hooks or assert hook compatibility. DSH has typed
plugin events and hook bridges, but those require host-side configuration and
event-specific decisions; no hook event is mapped by this package. MCP servers
also require separate DSH host configuration.

## References

- [DSH skills subsystem](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/subsystems/skills.md)
- [DSH subagent packages](https://github.com/deepseek-ai/deepseek-harness/blob/master/packages/subagent/README.md)
- [DSH tool catalog](https://github.com/deepseek-ai/deepseek-harness/blob/master/docs/tool-catalog.md)

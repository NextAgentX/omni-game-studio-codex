# Omni Game Studio for Pi

## Build and install

```text
python tools/build_agent_packages.py --target pi --out build/agent-packages-pi
pi install ./build/agent-packages-pi/pi/omni-game-studio-pi
```

The Pi package includes the canonical skills and a small startup extension. Review package code before installing. Project-local packages require project trust; personal installation is available with Pi's package manager. Remove with `pi remove` using the configured source.

Pi discovers skills from the package and supports extension lifecycle events `session_before_compact`, `session_compact`, and `session_compact_failed`. The extension registers those events without changing compaction. Subagent and task-list tools are optional companion packages and are not included or required; without them, handle specialist work inline and state that delegation is unavailable.

Package status is `packaged`; host installation and clean-session behavior are unverified.

## Official sources (accessed 2026-12-03)

- <https://docs.pi.dev/latest/packages>
- <https://docs.pi.dev/latest/skills>
- <https://docs.pi.dev/latest/extensions>
- <https://docs.pi.dev/latest/compaction>
- <https://docs.pi.dev/latest/mcp>

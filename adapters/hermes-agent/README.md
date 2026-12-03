# Omni Game Studio for Hermes Agent

## Build and install

```text
python tools/build_agent_packages.py --target hermes-agent --out build/agent-packages-hermes-agent
hermes plugins install ./build/agent-packages-hermes-agent/hermes-agent/omni-game-studio --no-enable
hermes plugins enable omni-game-studio
```

Hermes plugins are opt-in. Inspect the native plugin code and use the explicit enable command only when you choose to activate it. Remove with `hermes plugins remove omni-game-studio`.

The plugin registers each shared skill as a namespaced, read-only skill. It registers `post_compaction` as a passive observer. Hermes fires this event after a committed compaction, and its return value is ignored; the event alone cannot inject skill content into the rebuilt context. Any startup or continuation guidance must come from ordinary skill loading, not from this observer. The package does not claim a missing Hermes event or alter compaction.

Package status is `packaged`; host installation and clean-session behavior are unverified. This Python plugin uses documented public registration calls; validate it against the installed Hermes release before enabling it.

## Official sources (accessed 2026-12-03)

- <https://hermes-agent.nousresearch.com/docs/developer-guide/plugins>
- <https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks>
- <https://hermes-agent.nousresearch.com/docs/developer-guide/observer-hooks>
- <https://github.com/NousResearch/hermes-agent/blob/main/skills/autonomous-ai-agents/hermes-agent/references/native-mcp.md>

# Omni Game Studio for Muse Code

## Build and install

```text
python tools/build_agent_packages.py --target muse --out build/agent-packages-muse
```

Review the plugin and hook files before use. Install the plugin with `/plugins install ./build/agent-packages-muse/muse/omni-game-studio` (or `muse plugins install`), then inspect the installed plugin and explicitly approve it with `muse plugins approve omni-game-studio` when review is pending. Copy the packaged `.muse/hooks.json` and `hooks/session_start.py` into the project root at those paths, trust the workspace, and approve the hook when prompted. Package construction does not grant approval or enable the hook. Project hooks load only after workspace trust and are discovered at session startup.

The SessionStart hook adds a concise skill discovery hint. Skills and hook availability can vary by platform/build rollout. Muse Code runs on macOS, Linux, and Windows; PowerShell replaces Bash on Windows, and session messaging is unavailable there. Workflows and some agent capabilities are build/rollout dependent. The hook uses `python`, so ensure it resolves in the host environment before approval. No MCP server is included.

Package status is `packaged`; host installation and clean-session behavior are unverified.

## Official sources (accessed 2026-12-03)

- <https://dev.meta.ai/docs/muse-code>
- <https://dev.meta.ai/docs/muse-code/extending>
- <https://dev.meta.ai/docs/muse-code/agents>
- <https://dev.meta.ai/docs/muse-code/settings>
- <https://dev.meta.ai/docs/muse-code/changelog>

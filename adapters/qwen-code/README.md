# Omni Game Studio for Qwen Code

## Build and install

```text
python tools/build_agent_packages.py --target qwen-code --out build/agent-packages-qwen-code
qwen extensions install ./build/agent-packages-qwen-code/qwen-code/omni-game-studio
```

This package uses the native Qwen extension route (`qwen-extension.json`) and provides native skills and Markdown agent profiles. Inspect the files and the installer's consent prompt before enabling the extension. Update with `qwen extensions update omni-game-studio`; remove with `qwen extensions uninstall omni-game-studio`.

Do not treat this as an Agent Plugins v1 package. Qwen's portable Agent Plugins v1 route activates Agent Skills and supported MCP entries, while commands, agents, hooks, client namespaces, and legacy SSE MCP are not activated. This native extension does not include lifecycle hook configuration; native hook settings remain a separate user decision. Extension workflows and MCP servers are not included.

Package status is `packaged`; host installation and clean-session behavior are unverified.

## Official sources (accessed 2026-12-03)

- <https://qwenlm.github.io/qwen-code-docs/en/users/extension/introduction/>
- <https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/>
- <https://github.com/QwenLM/qwen-code/blob/main/docs/users/features/sub-agents.md>
- <https://qwenlm.github.io/qwen-code-docs/en/users/features/hooks/>
- <https://qwenlm.github.io/qwen-code-docs/en/users/extension/mods/>

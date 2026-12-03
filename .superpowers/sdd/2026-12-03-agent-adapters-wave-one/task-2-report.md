# Wave One Task 2: DeepSeek Harness adapter

## Changes

- Added `adapters/dsh/adapter.json` mapping the README and shared skill tree into an installable package at `.agents/skills/omni-game-studio`.
- Added `adapters/dsh/README.md` with build, install, replacement/update instructions and the DSH skill/provider limitations.
- Updated the DSH registry row to point to `adapters/dsh/adapter.json`; clarified provider delegation and unknown/not-assessed hook coverage.
- Added `DSHAdapterTests` package-contract assertions in `tools/tests/test_agent_adapter_manifests.py`.
- No DSH registration artifact was needed: filesystem discovery is documented for `.agents/skills`.

## Verification

Commands and outcomes:

```text
python -m unittest tools.tests.test_agent_adapter_manifests.DSHAdapterTests -v
test_package_contract_exposes_shared_skills_and_provider_routing (tools.tests.test_agent_adapter_manifests.DSHAdapterTests.test_package_contract_exposes_shared_skills_and_provider_routing) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.001s

OK
```

```text
python tools/build_agent_packages.py --target dsh --out C:\Users\Jackey\AppData\Local\Temp\dsh-task2-package-20261203
C:\Users\Jackey\AppData\Local\Temp\dsh-task2-package-20261203\dsh\omni-game-studio
```

```text
python tools/validate_repo.py
254 checks passed, 0 warnings, 0 errors
```

```text
git diff --check
[no output; exit code 0]
```

## Known limitations

- Package install/update is a documented filesystem copy procedure; installation was not verified in a running DSH host.
- The package only provides skills. It does not configure `ctx.subagents`, install `@deepseek-ai/dsh-tool-subagent`, select a provider, or define portable role files. External providers have provider-specific runtime, credential, and configuration requirements.
- Hooks and MCP are not installed or mapped by this package. DSH hook bridges and typed plugin events require host-side configuration; no event return contract is claimed here.

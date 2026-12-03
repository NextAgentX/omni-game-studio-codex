# Expanded Agent Harness Adapters Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add adapters for the 13 additional harnesses in the current Superpowers README while maintaining the already supported Codex App/CLI package.

**Architecture:** Store one target manifest and concise host-specific bootstrap/tool map per harness. Build each native payload from the canonical Omni Game Studio plugin. Group implementation by package family while preserving per-host version, trust, and runtime caveats.

**Tech Stack:** Host-native plugin/extension formats, Python package builder, JSON/TOML/Markdown, existing CI validator.

**Spec:** `docs/superpowers/specs/2026-12-03-multi-agent-adapter-design.md`

## Global Constraints

- Targets in this plan: Antigravity, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, and Muse.
- Codex App and Codex CLI remain separate install surfaces in the registry; preserve their existing package.
- Use current official vendor docs to pin each package format and supported components.
- Keep skills/scripts/templates in one canonical source; no hand-maintained full skill copies.
- Trust/approval is user-controlled; package creation must not enable plugins or hooks automatically.
- Hosts without a behavior transcript remain `packaged` or `install-verified`, never `behavior-verified`.

## Review Focus

- A marketplace command from the Superpowers README must not be presented as a vendor-native behavior guarantee.
- OpenCode V1/V2 plugin configuration and tool names must be represented as versioned variants.
- Pi subagent/task-list tools must remain optional companion integrations.
- Gemini extension subagents and Kimi hooks must be labeled preview/beta where the vendor docs do so.
- Hermes' `post_compaction` observer and its ignored return value must be documented accurately; do not describe the platform as lacking the event or promise that it reinjects context. Muse approval/platform limitations must appear in the per-host guide and compatibility matrix.
- Pi's `session_before_compact`, `session_compact`, and `session_compact_failed` extension events must be distinguished from optional subagent/task-list companion packages.

---

### Task 1: Add marketplace/extension adapter family

**Files:**
- Create: `adapters/antigravity/adapter.json`, `adapters/antigravity/README.md`, native manifest files
- Create: `adapters/cursor/adapter.json`, `adapters/cursor/README.md`, native manifest files
- Create: `adapters/devin-cli/adapter.json`, `adapters/devin-cli/README.md`, native manifest files
- Create: `adapters/factory-droid/adapter.json`, `adapters/factory-droid/README.md`, native manifest files
- Create: `adapters/gemini-cli/adapter.json`, `adapters/gemini-cli/README.md`, native extension files
- Create: `adapters/github-copilot-cli/adapter.json`, `adapters/github-copilot-cli/README.md`, marketplace files
- Create: `adapters/grok-build-cli/adapter.json`, `adapters/grok-build-cli/README.md`, marketplace files
- Create: `adapters/kimi-code/adapter.json`, `adapters/kimi-code/README.md`, plugin files
- Modify: `adapters/targets.json`
- Test: `tools/tests/test_agent_adapter_manifests.py`

**Interfaces:**
- Every adapter declares the host's skill entry, role support, hooks, MCP, install/update route, and source URLs.
- Package components map to the canonical `skills/`, `scripts/`, and `templates/` directories.
- Shell-specific hook commands include host-supported POSIX/PowerShell forms only when required by official docs.

- [x] **Step 1: Add one package-contract test per target**

Assert the native manifest exists, skill references resolve, role files are included only when supported, and optional capabilities carry their documented trust/preview/beta status.

- [x] **Step 2: Run the package-contract tests and verify they fail for missing adapters**

Run: `python -m unittest tools.tests.test_agent_adapter_manifests.MarketplaceAdapterTests -v`
Expected: FAIL for the eight missing adapter manifests.

- [x] **Step 3: Add native marketplace/extension packages**

Implement adapters for Antigravity, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, and Kimi Code. Preserve each host's plugin discovery and trust model.

- [x] **Step 4: Build all eight packages**

Run: `python tools/build_agent_packages.py --target all --out build/agent-packages-expanded-1`
Expected: each of the eight package directories contains its native manifest and shared skills; no package claims unsupported hooks/agents.

- [x] **Step 5: Run focused adapter tests**

Run: `python -m unittest tools.tests.test_agent_adapter_manifests.MarketplaceAdapterTests -v`
Expected: PASS.

---

### Task 2: Add versioned plugin and native-package adapters

**Files:**
- Create: `adapters/opencode/adapter.json`, `README.md`, V1/V2 manifests and tool maps
- Create: `adapters/pi/adapter.json`, `README.md`, package and startup extension
- Create: `adapters/qwen-code/adapter.json`, `README.md`, extension files
- Create: `adapters/hermes-agent/adapter.json`, `README.md`, plugin files
- Create: `adapters/muse/adapter.json`, `README.md`, plugin and approved hook files
- Modify: `adapters/targets.json`
- Test: `tools/tests/test_agent_adapter_manifests.py`

**Interfaces:**
- OpenCode exposes separate V1 and V2 install config/tool maps.
- Pi installs the shared skills package; subagent/task-list support is optional.
- Qwen uses its documented extension path and records component limitations by package format.
- Hermes documents a `post_compaction` observer event, but the observer return value is ignored; document that the event alone cannot inject skill content and avoid copying Superpowers' integration limitation as a platform gap.
- Pi's compaction lifecycle hooks are available through extensions; subagent/task-list behavior remains optional companion integration.
- Muse requires explicit plugin approval and records platform-specific availability.

- [x] **Step 1: Add package-contract tests for the five targets**

Cover both OpenCode API variants, Pi compaction lifecycle events and optional companions, Qwen package route, Hermes observer return semantics, and Muse approval requirements.

- [x] **Step 2: Run the tests and verify they fail for missing adapters**

Run: `python -m unittest tools.tests.test_agent_adapter_manifests.NativePackageAdapterTests -v`
Expected: FAIL for the five missing adapters.

- [x] **Step 3: Add the native package files and install guides**

Use the versions and feature boundaries in `docs/research/agent-platform-compatibility.md`. Do not translate a hook or subagent behavior unless the target host exposes a documented equivalent.

- [x] **Step 4: Build and test all five packages**

Run: `python tools/build_agent_packages.py --target all --out build/agent-packages-expanded-2`
Expected: all 13 expanded adapter packages build with version-specific metadata where required.

Run: `python -m unittest tools.tests.test_agent_adapter_manifests.NativePackageAdapterTests -v`
Expected: PASS.

---

### Task 3: Publish the full installation and compatibility guide

**Files:**
- Modify: `INSTALL.md`
- Modify: `README.md`
- Modify: `README.zh-CN.md`
- Modify: `adapters/README.md`
- Modify: `docs/research/agent-platform-compatibility.md`

- [x] **Step 1: Add install/update/uninstall instructions for the 13 expanded harnesses**

Each entry states the exact package route, native skill path, role/hook/MCP support, trust or approval step, and version caveat.

- [x] **Step 2: Add the per-host support status table**

Keep Codex App and Codex CLI separate. Mark all entries according to registry status; do not claim runtime behavior for a host lacking a transcript.

- [x] **Step 3: Run repository validation and link checks**

Run: `python tools/validate_repo.py`
Expected: all 19 targets resolve. Also resolve every repository-relative Markdown link added to the installation guides and compatibility matrix to an existing path; the repository validator does not currently parse Markdown links.

---

### Task 4: Record runtime evidence by harness

**Files:**
- Create: `docs/agent-compatibility/evidence/<target-id>.md` for each tested target
- Modify: `adapters/targets.json`
- Modify: `docs/expert-adoption/skill-behavior-eval.md` only if scenario wording must be made host-neutral

- [x] **Step 1: Attempt and record a clean-session bootstrap smoke on each available target**

Use the same game-production request on each host. Record harness/version, plugin revision, model, full input/output transcript, loaded skill, delegated role or inline fallback, and package paths resolved. Record unavailable runtimes as `NOT RUN`; Codex App was not launched as a separate clean session, and Codex CLI is evaluated independently.

- [x] **Step 2: Attempt and record the existing eight synthetic scenarios for each available integration family**

Keep exact prompts, score against existing pass/fail criteria, and preserve full transcripts. A host without an available runtime remains `NOT RUN`.

Task 4 outcome: OpenCode received attempts for all eight cases. EV-04, EV-05, and EV-07 passed; EV-01 passed content checks; EV-02 failed expected-skill routing; EV-03 was interrupted; EV-06 and EV-08 ended without a final answer and remain `NOT RUN`. Other installed CLI hosts failed before the scenario suite could start. See `docs/agent-compatibility/evidence/` for exact prompts, available full answers, and errors. No target meets `behavior-verified`.

- [x] **Step 3: Update registry status from evidence**

Set `install-verified` only when the clean session exposes the installed skills. Set `behavior-verified` only when bootstrap/routing and the relevant scenario suite pass. Leave partial or unavailable results at `packaged` or `NOT RUN`.

---

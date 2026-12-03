# Multi-Agent Adapter Foundation Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a validated target registry and deterministic package builder for the existing canonical Codex plugin content.

**Architecture:** Keep `marketplace/plugins/omni-game-studio/` as the shared source. Define target metadata and per-host file maps under `adapters/`; use a Python stdlib builder to stage host-native packages without hand-maintained skill copies. Extend repository validation and CI to catch missing manifests, bad paths, and package drift.

**Tech Stack:** Python 3.9+, JSON, existing `unittest` and GitHub Actions.

**Spec:** `docs/superpowers/specs/2026-12-03-multi-agent-adapter-design.md`

## Global Constraints

- Keep `marketplace/plugins/omni-game-studio/` as the canonical skills/scripts/templates source.
- Keep the current Codex marketplace package and its install paths working.
- Include 19 install surfaces: Claude Code, Antigravity, Codex App, Codex CLI, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, Muse, DSH, WorkBuddy, and TRAE.
- Track each target as `planned`, `packaged`, `install-verified`, or `behavior-verified`.
- Treat hooks, agents, MCP, trust, and startup behavior as host-specific.
- Assume DSH means DeepSeek Harness unless the user corrects it.
- Do not report a host as behavior-verified without a clean-session transcript.

## Review Focus

- A package source path that escapes the repository or names a missing file must fail before copying.
- A destination path containing `..` or colliding with another mapped file must fail rather than overwrite arbitrary output.
- A non-empty target output directory must be rejected rather than recursively deleted or silently overwritten.
- Windows and Unix builds must produce the same relative package paths and preserve text files as UTF-8.
- A source skill or template added after a package was built must appear in the next build without an additional manual copy.
- An adapter with no documented hook or subagent support must not receive a fabricated configuration claiming that feature.

---

### Task 1: Add the target registry and capability schema

**Files:**
- Create: `adapters/targets.json`
- Create: `adapters/README.md`
- Create: `tools/tests/test_adapter_registry.py`
- Modify: `docs/research/agent-platform-compatibility.md`

**Interfaces:**
- Registry root object: `schema_version: 1`, `targets: [...]`.
- Each target record: `id`, `display_name`, `install_surface`, `distribution`, `skill_mode`, `role_mode`, `hook_mode`, `mcp_mode`, `adapter_manifest`, `status`, `source_urls`.
- `status` is one of `planned`, `packaged`, `install-verified`, `behavior-verified`.
- Add all 19 targets listed in Global Constraints; represent Codex App and Codex CLI as separate records.

- [x] **Step 1: Write registry tests**

Add tests that assert the exact target ID set, unique IDs, required fields, valid status values, and an existing `adapter_manifest` path for every non-planned record.

- [x] **Step 2: Run the registry tests and verify the expected failure**

Run: `python -m unittest tools.tests.test_adapter_registry -v`
Expected: FAIL because the registry does not exist yet.

- [x] **Step 3: Add the registry and adapter authoring guide**

Record confirmed features and unknowns from `docs/research/agent-platform-compatibility.md`; mark every new host `planned` until its package is built. Keep Codex's current state at `packaged` until a runtime transcript supports a stronger status.

- [x] **Step 4: Run the registry tests**

Run: `python -m unittest tools.tests.test_adapter_registry -v`
Expected: PASS; exactly 19 unique IDs are present.

---

### Task 2: Build host packages from the canonical plugin

**Files:**
- Create: `tools/build_agent_packages.py`
- Create: `tools/tests/test_agent_package_builder.py`
- Create: `adapters/<target-id>/adapter.json` as each adapter is added in later plans

**Interfaces:**
- CLI: `python tools/build_agent_packages.py --target <id> --out <directory>`.
- `--target all` builds each target with an adapter manifest.
- Adapter manifest fields: `target_id`, `packages`; each package has `name` and `files`, and each file entry has `source` and `destination` relative paths.
- Output: `<directory>/<target-id>/<package-name>/` containing one host payload. A target may produce multiple payloads, such as WorkBuddy skill-only and skill-plus-expert packages.
- Builder function: `build_packages(repo_root: Path, target_id: str, output_root: Path) -> list[Path]`.

- [x] **Step 1: Write builder tests**

Cover normal file and directory copies, multiple payloads, missing sources, source traversal, destination traversal, duplicate destinations, non-empty output rejection, unknown target IDs, and `--target all` skipping targets without an adapter manifest.

- [x] **Step 2: Run the builder tests and verify the expected failure**

Run: `python -m unittest tools.tests.test_agent_package_builder -v`
Expected: FAIL because the builder module does not exist yet.

- [x] **Step 3: Implement the manifest-driven package builder**

Resolve every source against the repository root and reject paths outside it. Reject absolute destinations, `..`, duplicate normalized destinations, and pre-existing non-empty package outputs. Copy files/directories with `shutil`; do not execute adapter scripts or network requests.

- [x] **Step 4: Run the builder tests**

Run: `python -m unittest tools.tests.test_agent_package_builder -v`
Expected: PASS, including all path safety cases.

---

### Task 3: Validate adapter packages in repository checks and CI

**Files:**
- Modify: `tools/validate_repo.py`
- Modify: `.github/workflows/ci.yml`
- Modify: `tools/tests/test_adapter_registry.py`

**Interfaces:**
- Add `check_adapters(root: Path, rep: Reporter) -> None` and invoke it from `main()`.
- Validate the registry, each adapter JSON file, mapped source existence, package destination safety, declared documentation, and host source URLs.
- Keep validation dependency-free and read-only.

- [x] **Step 1: Add validator tests**

Test the valid repository registry and malformed fixture cases for unknown target, invalid status, missing adapter manifest, and unsafe mapped path.

- [x] **Step 2: Run validator tests and verify the expected failure**

Run: `python -m unittest tools.tests.test_adapter_registry -v`
Expected: FAIL on the new validator-specific assertions.

- [x] **Step 3: Extend `tools/validate_repo.py` and CI**

Run the adapter checker from the existing repo validation command. Add `python -m unittest discover -s tools/tests -v` to the CI tests job while retaining the plugin's current test command.

- [x] **Step 4: Run the focused and repository checks**

Run: `python -m unittest discover -s tools/tests -v`
Expected: PASS.

Run: `python tools/validate_repo.py`
Expected: zero errors; all registered adapter manifests resolve.

---

### Task 4: Remove hard-coded Codex assumptions from shared workflows

**Files:**
- Modify: `marketplace/plugins/omni-game-studio/skills/game-production-pipeline/SKILL.md`
- Modify: `marketplace/plugins/omni-game-studio/skills/threejs-engineering/SKILL.md`
- Modify: `marketplace/plugins/omni-game-studio/skills/game-art-production/SKILL.md`
- Modify: `marketplace/plugins/omni-game-studio/skills/game-animation-production/SKILL.md`
- Modify: `marketplace/plugins/omni-game-studio/skills/copyright-filing/SKILL.md`
- Create: `marketplace/plugins/omni-game-studio/references/host-tool-map.md`

**Interfaces:**
- Shared instructions refer to installed plugin resources and available host tools by capability.
- `host-tool-map.md` documents only material host differences for resource lookup, role delegation, shell/file operations, image/audio generation, and lifecycle checks.

- [x] **Step 1: Capture current Codex-only references in a checklist**

Use `rg -n -i "codex plugin list|image_gen|Codex 没有|Codex 会话" marketplace/plugins/omni-game-studio/skills` and record every remaining occurrence in the focused change.

- [x] **Step 2: Rewrite the affected skill instructions**

Use a capability-first instruction with a host-specific mapping reference only where names or install paths differ. Preserve the current Codex commands in the Codex mapping.

- [x] **Step 3: Check remaining host-specific references**

Run: `rg -n -i "codex plugin list|image_gen|Codex 没有|Codex 会话" marketplace/plugins/omni-game-studio/skills`
Expected: remaining matches are explicitly scoped to a Codex-only behavior or linked mapping.

- [x] **Step 4: Run the existing skill structure lint**

Run: `python marketplace/plugins/omni-game-studio/scripts/skill_lint.py --strict`
Expected: PASS for all skills.

---


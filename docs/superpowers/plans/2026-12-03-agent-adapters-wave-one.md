# Named Agent Adapters Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add native integration packages for Claude Code, DSH, WorkBuddy, and TRAE while retaining Codex App/CLI as the reference.

**Architecture:** Each target gets a small native manifest, install guide, capability declaration, and host tool map. The package builder copies shared skills/scripts/templates from the canonical Codex plugin. A deterministic renderer derives host-native role definitions from `subagents/*.toml`; WorkBuddy's skill metadata is generated from canonical `SKILL.md` bodies. Unsupported role or hook semantics use inline execution or advisory checks. Generated host payloads must be reproducible and tests must detect stale role bodies.

**Tech Stack:** Host-native JSON/TOML/Markdown, Python package builder from the foundation plan, existing scripts and templates.

**Spec:** `docs/superpowers/specs/2026-12-03-multi-agent-adapter-design.md`

## Global Constraints

- Keep the canonical content under `marketplace/plugins/omni-game-studio/`.
- Keep existing Codex marketplace manifests, plugin manifest, role TOML files, and assessment hook behavior intact.
- Use the target capability details in `docs/research/agent-platform-compatibility.md`; mark undocumented behavior unknown.
- DSH means DeepSeek Harness for this plan unless corrected.
- Do not require a user to install one host to use another host's adapter.
- Mark a host `behavior-verified` only after a clean-session transcript shows skill discovery and task routing.

## Review Focus

- A Claude or TRAE agent file must point to the same role instructions as its Codex TOML source.
- DSH role delegation must use its provider-backed mechanism and must not assume Codex TOML is loadable.
- WorkBuddy Expert/Expert Team packages must remain optional; skill-only installation must still work.
- TRAE hook imports must preserve its own payload/return contract rather than copying Claude hook JSON unchanged.
- Users must see `NOT RUN`/`NOT ASSESSED` for hooks or runtime features not exercised in that host.

---

### Task 1: Add Claude Code plugin adapter

**Files:**
- Create: `adapters/claude-code/adapter.json`
- Create: `adapters/claude-code/.claude-plugin/plugin.json`
- Create: `adapters/claude-code/agents/` role definitions generated from `subagents/*.toml`
- Create: `tools/generate_agent_adapter_roles.py`
- Create: `tools/tests/test_agent_adapter_generation.py`
- Create: `adapters/claude-code/README.md`
- Modify: `adapters/targets.json`
- Test: `tools/tests/test_agent_adapter_manifests.py`

**Interfaces:**
- Adapter package exposes shared `skills/`, 25 Markdown subagent definitions, and host tool map. The renderer writes role files from the canonical TOML prompts; do not hand-maintain prompt copies.
- Claude hook and MCP files are included only when backed by the shared checker or a real MCP server configuration.

- [ ] **Step 1: Add manifest tests**

Assert the Claude plugin manifest resolves the shared skills, all 25 agent definitions parse their required frontmatter, and every generated role name maps to one `subagents/*.toml` source.

- [ ] **Step 2: Run focused manifest tests**

Run: `python -m unittest tools.tests.test_agent_adapter_manifests.ClaudeAdapterTests -v`
Expected: FAIL because the adapter does not exist yet.

- [ ] **Step 3: Add the Claude plugin and role adapter**

Write native plugin metadata and install/update instructions. Extend the deterministic renderer to emit Claude Code agent frontmatter while preserving each TOML `developer_instructions` body exactly; tests must compare every generated prompt body to its source.

- [ ] **Step 4: Build and validate the Claude package**

Run: `python tools/build_agent_packages.py --target claude-code --out build/agent-packages`
Expected: `build/agent-packages/claude-code/` contains `.claude-plugin/plugin.json`, `skills/`, and all role definitions.

---

### Task 2: Add DeepSeek Harness adapter

**Files:**
- Create: `adapters/dsh/adapter.json`
- Create: `adapters/dsh/README.md`
- Create: `adapters/dsh/files/` DSH plugin or skill registration metadata supported by the current DSH contract
- Modify: `adapters/targets.json`
- Test: `tools/tests/test_agent_adapter_manifests.py`

**Interfaces:**
- Expose the shared skill tree through DSH's native provider or `.agents/skills` discovery.
- Describe delegation through the DSH subagent provider/tool contract; do not emit Codex TOML as a DSH role config.
- Map hook semantics only where the selected DSH version documents the event and return contract.

- [ ] **Step 1: Add DSH package-contract tests**

Assert the adapter declares a native skill source, a documented install command, provider-based role routing, and no undeclared hook event.

- [ ] **Step 2: Run the DSH adapter tests**

Run: `python -m unittest tools.tests.test_agent_adapter_manifests.DSHAdapterTests -v`
Expected: FAIL until the DSH adapter metadata exists.

- [ ] **Step 3: Add the DSH package and instructions**

Use the DSH plugin manager or native skill roots according to the current official DSH docs. Document any version floor and limitations.

- [ ] **Step 4: Build and validate the DSH package**

Run: `python tools/build_agent_packages.py --target dsh --out build/agent-packages`
Expected: package contains shared skills and valid DSH metadata without Codex-only role files.

---

### Task 3: Add WorkBuddy Skill-only adapter

**Scope update (2026-12-03):** implement WorkBuddy Skill bundles only. Experts, Expert Teams, role prompts, `AgentTool`, team author/email configuration, avatars, and Connector/MCP packaging are deferred and excluded from this task. The Skill package uses author name `AgentX`.

**Files:**
- Create: `adapters/workbuddy/adapter.json`
- Create: `adapters/workbuddy/skill-metadata.json` (localized fields for canonical skills)
- Create: `tools/generate_workbuddy_packages.py` (generates WorkBuddy Skill source trees)
- Create: `tools/tests/test_workbuddy_package_generation.py`
- Create: `adapters/workbuddy/README.md`
- Modify: `adapters/targets.json`
- Test: `tools/tests/test_agent_adapter_manifests.py`

**Contract:** Render required bilingual WorkBuddy Skill frontmatter from localized metadata while preserving each canonical skill body exactly. Package ZIP-ready `skills/<skill-name>/SKILL.md` roots and only the shared resources each skill references. Expert Team is marked deferred and is not generated. No Connector/MCP dependency is required. Generic lifecycle hook status remains unknown.

- [x] Add WorkBuddy Skill manifest and generation tests.
- [x] Generate Skill payloads with required localized metadata and preserved canonical bodies.
- [x] Document ZIP-ready local generation and separate marketplace upload/review.
- [x] Run focused WorkBuddy tests, package build, repository validator, and diff check.
- [x] Commit scoped changes; report commit SHA and any validation limits.

**Execution report (2026-12-03):** SDD fix round 1 adds canonical `description` and tests exact semantic equality for every generated skill. Reruns clean only direct bundle directories inside the marked output root; the ownership marker is stored beside (not inside) `generated/skills`, uniquely named from each output directory; marker symlinks and non-files are rejected, and unmarked non-empty roots are refused. Regression tests cover sibling-output isolation, changed sources and metadata, removed skills/resources, retained canonical bodies, outside-path preservation, and equality between the committed output tree and a fresh render. Focused WorkBuddy tests passed (9 tests); fresh package build passed; repository validator passed (257 checks, 0 warnings, 0 errors); `git diff --check` passed. Marketplace upload/review was not performed. Expert Team remains deferred. Root `AGENTS.md` is absent in this worktree.

**SDD fix round 2 report:** Resource paths resolve first relative to the source skill directory, then the canonical plugin root. Referenced directories, including canonical glob-directory links, are copied to the matching bundle-relative location. Missing references fail explicitly. Path parsing rejects absolute paths, backslashes, empty segments, and traversal; source and destination resolution are checked against the permitted canonical and bundle roots. Tests enumerate references from all 33 canonical skill bodies and confirm each exists in the generated bundle, cover both local and plugin-root resources, and reject traversal inputs. Final checks: 11 focused WorkBuddy tests passed; fresh package build succeeded with 33 skill directories; validator passed (257 checks, 0 warnings, 0 errors); `git diff --check` passed.

Run: `python tools/generate_workbuddy_packages.py`
Run: `python tools/build_agent_packages.py --target workbuddy --out build/agent-packages-workbuddy`

### Task 4: Add TRAE adapter

**Files:**
- Create: `adapters/trae/adapter.json`
- Create: `adapters/trae/agents/` role definitions in TRAE Markdown format
- Modify: `tools/generate_agent_adapter_roles.py` to emit TRAE role definitions
- Create: `adapters/trae/hooks.json` only for events with an explicit TRAE mapping
- Create: `adapters/trae/README.md`
- Modify: `adapters/targets.json`
- Test: `tools/tests/test_agent_adapter_manifests.py`

**Interfaces:**
- Include project and global skill install paths and the `.trae/mcp.json` example separately from the skill package. Generate all 25 TRAE agent Markdown files from canonical TOML prompts with the shared renderer.
- Any imported Claude hook must be transformed to TRAE's documented payload and response shape.
- Role descriptions keep the existing specialist name and task scope.

- [ ] **Step 1: Add TRAE manifest tests**

Assert skill/agent roots match the documented TRAE paths, every generated role prompt matches its TOML source, and any hook declarations use supported event names and required fields.

- [ ] **Step 2: Run focused TRAE tests**

Run: `python -m unittest tools.tests.test_agent_adapter_manifests.TRAEAdapterTests -v`
Expected: FAIL until the TRAE package files exist.

- [ ] **Step 3: Add skills, agents, and scoped hook configuration**

Do not copy Codex hook JSON directly. Keep MCP optional and specify which TRAE window/runtime the instructions target.

- [ ] **Step 4: Build and validate the TRAE package**

Run: `python tools/build_agent_packages.py --target trae --out build/agent-packages`
Expected: package contains valid skill and role paths; hook configuration is omitted when no supported mapping exists.

---

### Task 5: Update Wave One install and compatibility documentation

**Files:**
- Modify: `INSTALL.md`
- Modify: `README.md`
- Modify: `README.zh-CN.md`
- Modify: `adapters/README.md`

- [ ] **Step 1: Add install/update instructions for Claude Code, DSH, WorkBuddy, and TRAE**

Include package route, supported features, prerequisites, update path, and runtime verification status for each.

- [ ] **Step 2: Verify references and status wording**

Run: `python tools/validate_repo.py`
Expected: all four adapter entries resolve; docs do not say behavior-verified before transcripts exist.

---


**SDD fix round 3 report:** Added Windows-aware symlink test helper matching package-builder tests; only link-creation `OSError`/`NotImplementedError` triggers a precise skip. Added three isolated fixtures for an escaping skill-local source symlink, an escaping symlink inside a recursively copied resource directory, and a managed generated bundle directory replaced by an outside symlink. Each asserts `WorkBuddyGenerationError` and that outside files remain unchanged. All three ran (no skips). Final checks: 14 focused WorkBuddy tests passed; fresh package build succeeded; repo validator passed (257 checks, 0 warnings, 0 errors); `git diff --check` passed. Canonical package resources were not modified.
# Expert Adoption Validation Follow-Up Implementation Plan

> **For agentic workers:** Execute each task in order. Preserve the existing worktree changes; do not commit or publish.

**Goal:** Correct stale documentation and prepare an evidence-led manual evaluation suite for expert-adoption workflows.

**Architecture:** Documentation-only. A focused scenario guide contains synthetic prompts, observable acceptance criteria, failure conditions, and a run record template. The implementation plan and capability metadata link to the guide and distinguish repository checks from real-project validation.

**Tech Stack:** Markdown, JSON, existing Python repository checks.

**Spec:** docs/superpowers/specs/2026-12-03-expert-adoption-validation-design.md

## Global Constraints

- No production code or dependency changes.
- Do not assert results for unrun scenarios, real projects, players, devices, services, or platforms.
- Preserve existing user modifications and do not commit.
- Current plugin metadata is 3.7.1; historical release notes remain historical.

## Review Focus

- Both installation cache examples match 3.7.1.
- The starting baseline is distinct from the implementation snapshot and local edits.
- New scenarios start as NOT RUN; update each case only after an actual isolated run.
- The manifest does not imply its five entries enumerate every plugin capability.
- Repository checks are not described as gameplay, browser, platform, or service verification.

### Task 1: Correct metadata and scope

**Files:**
- Modify INSTALL.md
- Modify docs/expert-adoption/implementation-plan.md
- Modify docs/expert-adoption/capability-matrix.md
- Modify marketplace/plugins/omni-game-studio/capabilities/capabilities.json
- Modify README.md and README.zh-CN.md

- [x] Change both installation cache examples to 3.7.1.
- [x] Label 04a5bb6 as the pre-implementation baseline; record e6c9465 as the implementation snapshot and current local edits separately.
- [x] Clarify that optional_capabilities lists five v3.7.0 additions while manifest counts cover the whole repository.
- [x] Preserve historical validation results and add a dated current-worktree result after rerunning checks.

### Task 2: Add scenario evaluation guide

**Files:**
- Create docs/expert-adoption/skill-behavior-eval.md
- Modify docs/expert-adoption/implementation-plan.md
- Modify docs/expert-adoption/capability-matrix.md

- [x] Add synthetic cases for G1/G2 evidence boundaries, DDA exposure bias, economy unknowns, asset/performance evidence, telemetry/backend delivery, localization/accessibility evidence, UA/ASO denominators, and Three.js browser claims.
- [x] Give every case observable pass criteria and explicit failure conditions.
- [x] Initially mark every case NOT RUN; include a record template and execution rules.

### Task 3: Verify documentation snapshot

- [x] Run python tools/validate_repo.py.
- [x] Run python scripts/skill_lint.py from the plugin root.
- [x] Run python -m unittest discover -s tests -v from the plugin root.
- [x] Run git diff --check.
- [x] Reconcile the recorded check count and confirm the original four user-modified files remain represented in the worktree.

No commit is requested.

### Follow-up: Run the behavior suite

- [x] Run all eight synthetic scenarios against the current 3.7.1 skill snapshot in isolated sessions.
- [x] Save the full prompts and model outputs with per-case scores.
- [x] Patch the observed economy, playability, localization/accessibility, and Three.js guidance, then rerun.
- [x] Add an output checker for status fields, validation steps, and evidence references; cover the three actual failed outputs in tests.
- [x] Connect the checker to scoped Codex `UserPromptSubmit` and `Stop` lifecycle hooks; limit automatic revisions to two and surface a warning if the response still fails.

Current recorded outcome: 5 PASS / 3 FAIL, from runs made before lifecycle hooks were added. The plugin now injects targeted assessment guidance and checks final answers in Codex desktop after the hook definition is reviewed and trusted. The three behavior cases remain FAIL until rerun in that trusted runtime. The hook is a bounded repair loop, not a hard refusal after its retry limit. See `docs/expert-adoption/skill-behavior-eval.md` and its linked evidence record.

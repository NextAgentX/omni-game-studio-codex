# Expert Adoption Validation Follow-Up Design

## Intent

Make repository status accurate and turn the audit's highest-priority gap—no skill behavior scenario evaluation—into a small, reusable evaluation protocol. Distinguish repository artifacts from evidence that workflows work in real projects.

## Goals

- Align installation examples with current 3.7.1 plugin metadata.
- Clarify the pre-implementation baseline, current worktree state, and narrow scope of optional_capabilities.
- Add ready-to-run synthetic scenarios and a pass/fail rubric for evidence boundaries and core expert-adoption methods.
- Keep real project, player, device, service, platform, and legal verification unassessed until evidence exists.

## Non-goals

- Do not claim the new scenarios have run.
- Do not invent a target game, real player data, platform approval, backend, or device result.
- Do not review or license-clear all 208 source packages, copy their prompts, or add a test runtime.
- Do not add a browser automation stack or change game behavior.

## Approaches

1. Metadata-only cleanup fixes stale version/snapshot details, but leaves the largest evaluation gap without a concrete next step.
2. Metadata plus a manual scenario suite (chosen) adds reproducible prompts, observable acceptance criteria, failure conditions, and an evidence record template. It is executable without external services; actual runs remain unclaimed.
3. An automated model/browser evaluation harness could scale later, but needs a chosen model/runtime, stable target project fixtures, and a calibrated rubric that this repository does not yet have.

## Constraints and builder decisions

- Preserve the user's existing uncommitted changes and work only in the named repository.
- Keep 04a5bb6 as the pre-implementation baseline; record e6c9465 as the implementation snapshot and identify current uncommitted changes as such.
- Keep the scenario suite synthetic and manual; all scenario statuses start at NOT RUN.
- Treat research sources as references. Pin commits and review exact licenses before any source reuse.
- The capability manifest's five optional_capabilities entries are a focused list of the five v3.7.0 additions, not a complete catalog of every skill or workstream.

## Implementation status addendum (2026-12-03)

The initial documentation snapshot prepared the suite with all cases marked NOT RUN. A follow-up ran all eight cases against the current 3.7.1 skill snapshot in isolated sessions and archived the full prompts and outputs. The latest recorded result remains **5 PASS / 3 FAIL** after output-format revisions. A structural checker was added to `omni_state.py assessment check`, then wired to scoped Codex `UserPromptSubmit` and `Stop` lifecycle hooks. The Stop hook requests at most two revisions and warns when a response still fails. The recorded behavior run predates the hook; install and trust the hook in Codex desktop, then rerun the three failures before changing their scores. See `docs/expert-adoption/skill-behavior-eval.md` and `docs/expert-adoption/evidence/skill-behavior-eval-2026-12-03.md`.

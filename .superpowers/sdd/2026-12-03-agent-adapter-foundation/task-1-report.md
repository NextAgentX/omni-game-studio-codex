# Task 1 implementation report

## Status

Implemented the adapter target registry and authoring contract on branch `codex/multi-agent-adapters`.

## Changes

- Added `adapters/targets.json` with schema version 1 and 19 separate install surfaces.
- Added `adapters/README.md` documenting each field, status evidence, authoring expectations, and preservation of the existing Codex package path.
- Added focused registry tests for exact IDs, uniqueness, required fields, status values, and manifest existence for all non-planned entries.
- Linked the registry and guide from the compatibility research document.
- Kept Codex App and Codex CLI as separate `packaged` records referencing `marketplace/plugins/omni-game-studio/.codex-plugin/plugin.json`. All 17 other records remain `planned`.

## Verification

The required initial check failed because `adapters/targets.json` did not exist, as expected. After implementation:

```text
python -m unittest tools.tests.test_adapter_registry -v
Ran 3 tests
OK
```

`git diff --check` reported no whitespace errors. Registry JSON parsing confirmed 19 entries and exactly the two Codex records are non-planned.

## Self-review and scope

The test checks paths after resolution and ensures every non-planned manifest remains inside the repository. Capability descriptions preserve documented caveats and the reviewed unknowns; status describes packaging only, not runtime verification. No package builder work or host package was added. Existing Codex marketplace/install locations were not moved.

The worktree also contains unrelated untracked design and planning documents. They were excluded from the task commit. `docs/research/agent-platform-compatibility.md` was part of this task and is included with its registry link.

## Concerns

Host capability modes summarize the cited research and are not runtime verification. Newly planned adapter manifest paths are intentionally future paths and are not expected to exist yet. The Codex manifest path exists and is covered by the focused test.

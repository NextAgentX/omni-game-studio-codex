# Task 3 Report: Adapter Repository Validation

## Implementation

- Added dependency-free `check_adapters(root, rep)` and invoked it from `tools/validate_repo.py`'s `main()`.
- Validates registry schema version, target record shape and unique lower-kebab IDs, status values, safe unique reserved manifest paths, and non-empty HTTPS source URLs without fetching them.
- Planned entries reserve safe manifest paths. Non-planned entries require a JSON manifest with matching `target_id`, non-empty packages and file mappings, existing contained sources, safe destinations, and no duplicate destination within a package.
- Added repository-tool unittest discovery to CI while retaining the plugin test command.
- Added fixture coverage for the valid repository, manifest target mismatch, invalid status, missing packaged manifest, and unsafe destination.

## Commands and outcomes

- `python -m unittest tools.tests.test_adapter_registry -v` — PASS; 8 tests.
- `python -m unittest discover -s tools/tests -v` — PASS; 23 tests.
- `python tools/validate_repo.py` — PASS; 241 checks passed, 0 warnings, 0 errors. All 19 registry entries passed; both packaged manifests and mapped sources resolved, and 17 planned manifest paths were accepted as reservations.
- `git diff --check` — PASS; no whitespace errors.

## Round 2 review fix

- Scoped destination overlap tracking to each package payload, matching the builder's independent package roots.
- Added a regression fixture proving that two packages may both map `bundle`; existing tests continue to reject equal and parent/child destinations within one package.

### Commands and exact outcomes

- `python -m unittest tools.tests.test_adapter_registry -v` — PASS; 11 tests.
- `python -m unittest discover -s tools/tests -v` — PASS; 26 tests.
- `python tools/validate_repo.py` — PASS; 241 checks passed, 0 warnings, 0 errors.
- `git diff --check` — PASS; no whitespace errors.

## Changed files

- `tools/validate_repo.py`
- `.github/workflows/ci.yml`
- `tools/tests/test_adapter_registry.py`
- `.superpowers/sdd/2026-12-03-agent-adapter-foundation/task-3-report.md`

## Concerns

- No network requests or filesystem writes are performed by the adapter checker. The repository already had unrelated untracked planning/specification files; they were left untouched and excluded from the commit.
- The brief's pre-implementation expected-failure command was not rerun after implementation; all focused and repository checks above were run against the finished change.

## Round 1 review fix

- Mirrored `tools/build_agent_packages.py::_safe_destination`: the validator now rejects Windows absolute/drive paths, reserved device names (including numbered COM/LPT forms), trailing dots or spaces, ADS colons, invalid Windows punctuation, and control characters. It retains slash-separated relative normalization and rejects traversal.
- Mirrored `_prevalidate_package` overlap handling: equal destinations and either parent/child ordering are rejected after case-insensitive normalized component comparison.
- Added fixtures for representative invalid Windows components and both parent/child destination orderings.

### Commands and exact outcomes

- `python -m unittest tools.tests.test_adapter_registry -v` — PASS; 10 tests.
- `python -m unittest discover -s tools/tests -v` — PASS; 25 tests.
- `python tools/validate_repo.py` — PASS; 241 checks passed, 0 warnings, 0 errors.
- `git diff --check` — PASS; no whitespace errors.

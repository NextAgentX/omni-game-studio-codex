# Task 2 report: deterministic source-driven packager

## Outcome

Implemented `tools/build_agent_packages.py` with the requested `build_packages(repo_root, target_id, output_root)` API and CLI. Packages are assembled only from manifest-listed files and directories using `shutil`; no adapter scripts are invoked and no network access is used. `--target all` discovers adapter manifests and skips registry targets without one.

Added Codex App and Codex CLI adapter manifests, each copying the canonical `marketplace/plugins/omni-game-studio/` directory to the package root, and updated the corresponding registry entries. Existing marketplace files and paths remain in place.

The builder validates all sources and destinations for each package before creating its package output. It rejects absolute or escaping sources, missing sources, absolute/traversing/drive-qualified destinations, normalized duplicates (case-insensitively), overlapping destinations, duplicate package names, unknown target IDs, and non-empty package outputs. Shared output roots can contain outputs for other targets.

## Verification

- `python -m unittest tools.tests.test_agent_package_builder -v`: PASS, 9 tests.
- Existing plugin suite, `python -m unittest discover -s marketplace/plugins/omni-game-studio/tests -v`: PASS, 61 tests.
- Registry suite, `python -m unittest tools.tests.test_adapter_registry -v`: PASS, 3 tests.
- `python tools/build_agent_packages.py --target all --out <temporary output>`: PASS; generated Codex App and Codex CLI packages.
- `git diff --check`: PASS.

The unqualified `python -m unittest discover -v` found no tests because this repository keeps suites in separate directories; the explicit existing-suite discovery command above ran all 61 pre-existing plugin tests.

## Review notes

The task diff is limited to the builder, focused tests, the two Codex adapter manifests, registry manifest-path updates, and this report. Other untracked planning/spec files present before this task were not included.

No outstanding implementation concerns identified.

## Round 1 review fixes

Implemented the four requested security/path fixes:

- Destination components now follow portable Windows naming rules. Drive/ADS characters, trailing dots or spaces, reserved device names, and control characters are rejected component by component before path joining. Resolved destination paths are also checked to remain under the resolved output root and are checked for collisions before any output directory is created.
- Every mapped source directory is recursively inspected before copying. Descendant links that escape the repository, dangling links, unsupported entries, and cyclic directory links are rejected before writes.
- Resolved target, package, and destination output paths are checked against the resolved `--out` root before creating directories. This rejects target and package symlinks or junctions that would redirect writes outside the output root.
- The builder rejects an output root nested inside any mapped source directory before creating output, preventing recursive self-copy.

The reviewer’s Minor suggestion for an explicit parent-child destination overlap regression test remains deferred as recorded in the SDD ledger; this fix stays scoped to the four open findings.

### Fix verification

- `python -m unittest tools.tests.test_agent_package_builder -v` — PASS; `Ran 13 tests`, `OK`. Added coverage for drive-qualified mid-path components, trailing dots/spaces and reserved names, escaping/dangling recursive links, output nested in a mapped source, and external target/package output links.
- `python -m unittest tools.tests.test_adapter_registry -v` — PASS; `Ran 3 tests`, `OK`.
- `python tools/build_agent_packages.py --target all --out "$env:TEMP/task2-fix-round1-packages"` — PASS; output:
  - `.../task2-fix-round1-packages/codex-app/omni-game-studio`
  - `.../task2-fix-round1-packages/codex-cli/omni-game-studio`
- `python -m py_compile tools/build_agent_packages.py` — PASS.
- `git diff --check` — PASS.

## Round 2 review fixes

Fixed the two open findings and the requested test fixture/skip handling:

- Source prevalidation now compares the resolved output root against every directory reached while recursively walking the mapped source, including directories reached through allowed in-repository links. This blocks output nested under a linked descendant before any output directory is created.
- Destination parsing again normalizes empty and `.` path segments before portable component validation and duplicate detection. Relative destinations such as `./assets`, `assets/`, and `a//b` are accepted and map to their normalized paths; absolute and `..` paths remain rejected.
- The recursive-link tests now include a dangling link targeting an absent path inside the repository. Symlink skips are handled only by a helper wrapping `symlink_to`; builder calls and assertions are outside the skip-catching scope.

### Round 2 verification

Command: `python -m unittest tools.tests.test_agent_package_builder -v`

Exact output:

```text
test_all_skips_targets_without_manifest_and_preserves_other_output (tools.tests.test_agent_package_builder.PackageBuilderTests.test_all_skips_targets_without_manifest_and_preserves_other_output) ... ok
test_copies_file_and_directory_and_builds_multiple_payloads (tools.tests.test_agent_package_builder.PackageBuilderTests.test_copies_file_and_directory_and_builds_multiple_payloads) ... ok
test_normalizes_relative_destination_separators_and_dot_segments (tools.tests.test_agent_package_builder.PackageBuilderTests.test_normalizes_relative_destination_separators_and_dot_segments) ... ok
test_prevalidates_all_sources_before_copying (tools.tests.test_agent_package_builder.PackageBuilderTests.test_prevalidates_all_sources_before_copying) ... ok
test_prevalidates_recursive_directory_links (tools.tests.test_agent_package_builder.PackageBuilderTests.test_prevalidates_recursive_directory_links) ... ok
test_rejects_absolute_source (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_absolute_source) ... ok
test_rejects_destination_traversal_and_duplicate_normalized_paths (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_destination_traversal_and_duplicate_normalized_paths) ... ok
test_rejects_missing_and_traversing_sources (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_missing_and_traversing_sources) ... ok
test_rejects_output_if_nonempty (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_output_if_nonempty) ... ok
test_rejects_output_inside_directory_reached_by_source_link (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_output_inside_directory_reached_by_source_link) ... ok
test_rejects_output_nested_in_mapped_source (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_output_nested_in_mapped_source) ... ok
test_rejects_target_and_package_output_links_outside_output_root (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_target_and_package_output_links_outside_output_root) ... ok
test_rejects_windows_absolute_destination_and_casefold_duplicate (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_windows_absolute_destination_and_casefold_duplicate) ... ok
test_rejects_windows_ambiguous_destination_components (tools.tests.test_agent_package_builder.PackageBuilderTests.test_rejects_windows_ambiguous_destination_components) ... ok
test_unknown_target_rejected (tools.tests.test_agent_package_builder.PackageBuilderTests.test_unknown_target_rejected) ... ok

----------------------------------------------------------------------
Ran 15 tests in 0.226s

OK
```

Skipped: 0 (symlink creation succeeded; unittest emitted no skipped tests).

Additional commands and output:

- `python -m unittest tools.tests.test_adapter_registry -v` — `Ran 3 tests ... OK`.
- `python -m py_compile tools/build_agent_packages.py tools/tests/test_agent_package_builder.py` — exit 0, no output.
- `python tools/build_agent_packages.py --target all --out "$env:TEMP/task2-fix-round2-packages"` — exit 0; printed `C:\Users\Jackey\AppData\Local\Temp\task2-fix-round2-packages\codex-app\omni-game-studio` and `C:\Users\Jackey\AppData\Local\Temp\task2-fix-round2-packages\codex-cli\omni-game-studio`.
- `git diff --check` — exit 0, no whitespace errors.

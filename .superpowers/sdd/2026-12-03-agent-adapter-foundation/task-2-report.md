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

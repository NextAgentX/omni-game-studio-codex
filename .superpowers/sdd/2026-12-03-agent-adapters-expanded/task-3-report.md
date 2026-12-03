# Task 3 Report: Installation and Compatibility Guide

## Status

Completed Task 3 documentation for the 13 expanded harnesses. Detailed installation, update, removal, native paths, capabilities, trust/approval actions, and version caveats are centralized in `INSTALL.md`. The English and Chinese READMEs now point to the guide, the 19-target registry matrix, and compatibility research. Codex App and Codex CLI remain separate entries. WorkBuddy remains Skills-only; Expert Team is deferred.

The matrix and guide state that all targets are `packaged`. This indicates buildable payloads only. No host installation or runtime behavior is claimed as verified without transcript evidence. The compatibility research retains official vendor source URLs and explicitly distinguishes Superpowers' packaging choices from vendor capability claims.

## Files changed

- `INSTALL.md` — replaced the older four-host adapter section with detailed steps for Antigravity, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, and Muse Code.
- `README.md` and `README.zh-CN.md` — concise discovery/status pointers.
- `adapters/README.md` — complete 19-target matrix with package, skill, role, hook, MCP, status, and caveat summaries.
- `docs/research/agent-platform-compatibility.md` — clarifies packaged status and evidence thresholds; updates the packaging conclusion while preserving vendor references and separating Superpowers distribution from vendor support.

## Validation

- `python tools/validate_repo.py`: **462 checks passed, 0 warnings, 0 errors** (exit code 0).
- Repository-relative Markdown links: **all resolved** across the five changed Markdown files.
- `git diff --check`: passed.

## Concerns and limits

Host install/runtime behavior remains unverified across all 19 targets because no host transcripts were supplied. Some host uninstall/update interfaces vary by version; the guide directs readers to host help/UI where the adapter source does not define a stable command. No host software was installed, no user-profile package was registered, and no marketplace was published.

Pre-existing worktree changes in `docs/superpowers/plans/2026-12-03-agent-adapters-expanded.md` and untracked `build/` outputs were left untouched and excluded from the Task 3 commit.


## Review repair and final approval

The initial independent review found duplicate installation procedures, missing explicit version boundaries for Antigravity/Devin/Grok, and missing skill-file paths for Devin/Factory/Grok/Pi/Hermes/Muse. Commits `93c797e` and `271a2db` moved all 13 adapter README install sections to a pointer to `INSTALL.md`, documented the three version boundaries and vendor help paths, and added all remaining native skill paths.

Independent re-review at `271a2db0df15ca187c6ed313f58416fdf9130ccd` returned **Approved** with no residual findings. Final `python tools/validate_repo.py`: **462 checks passed, 0 warnings, 0 errors**. Repository-relative Markdown links: **0 missing across 16 files**. `git diff --check`: passed.

Task 3 is complete. Task 4 runtime verification remains pending and is handled separately.

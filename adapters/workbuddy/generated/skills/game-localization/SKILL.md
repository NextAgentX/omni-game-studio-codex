---
name: "game-localization"
display_name: "游戏本地化"
display_name_en: "Game Localization"
description: "Prepare a game for localization and run localization QA across languages, UI, narrative, store materials, and target builds. Use when planning new locales, handing off strings, adapting player-facing content, or diagnosing localization defects; human linguistic and in-build review remain required."
description_zh: "游戏本地化相关的游戏开发与制作指导。"
description_en: "Prepare a game for localization and run localization QA across languages, UI, narrative, store materials, and target builds. Use when planning new locales, handing off strings, adapting player-facing content, or diagnosing localization defects; human linguistic and in-build review remain required."
version: "1.0.0"
author: "AgentX"
---

# Game Localization and LQA

Make localized builds understandable, functional, and consistent for each target locale. Treat localization as a product workflow spanning text, images, audio, UI, platform metadata, and a built game. A translated string file alone is not localization sign-off.

## Inputs

Confirm the source language, target locales, target platforms and build, release scope, content owners, string format, available translators/reviewers, and any locale-specific product constraints. If market priority or audience evidence is missing, list it as an open decision instead of inferring demand from language population or generic market claims.

## Workflow

1. **Set scope and ownership.** List locales, platforms, release dates, included content, exclusions, decision owner, and review owners. Track the source build and string export so changes can be reconciled.
2. **Inventory player-facing content.** Include UI, tutorials, dialogue, subtitles, accessibility text, store pages, notifications, images containing text, voice lines, and externally hosted content. Give each item a stable ID, context, screenshot or scene reference, character limits, and source owner.
3. **Protect structure and meaning.** Mark variables, format tokens, markup, plural/select rules, gender or speaker context, line breaks, and dynamic text constraints. Keep placeholders machine-checkable and flag strings that cannot be translated independently.
4. **Prepare a language kit.** Record glossary, style and tone, character names, mechanics terminology, prohibited variants, locale conventions, and unresolved questions. Separate literal interface copy from narrative adaptation, store marketing, and legal text.
5. **Translate and review.** Use qualified locale reviewers for player-facing content. Resolve queries with the product owner and record decisions in the glossary. Automated translation can prepare a draft but does not establish linguistic or cultural quality.
6. **Integrate and check layout.** On each target build, inspect text expansion/contraction, truncation, wrapping, font glyph coverage, fallback fonts, right-to-left layout where applicable, input and focus order, subtitles, audio/text synchronization, and images with embedded text. Verify dates, number formats, sorting, and locale switching where the product exposes them.
7. **Run linguistic QA and regression.** Test representative flows and all high-risk or changed strings in context. Record locale, build, device/platform, stable string ID, expected/actual result, screenshot or recording, severity, owner, and retest status. Recheck fixes and source-string changes before sign-off.
8. **Report readiness honestly.** Separate completed review from blocked, sampled, and untested content. A locale is not ready solely because translation files exist; require agreed coverage and target-build evidence from the project owners.

## Deliverables

Use `templates/docs/14-localization.md` when the project needs a reusable localization plan or handoff. Keep the string inventory and defect log in the team's existing format when one exists. Provide a locale-by-locale scope, language kit, integration risks, LQA evidence, open decisions, and readiness status.

## Boundaries

- This skill can translate or adapt provided text when asked, but it cannot certify native fluency, cultural suitability, voice performance, or legal meaning. Use qualified human review for release content.
- It does not establish market size, revenue potential, or launch priority without current, locale-specific evidence.
- It does not claim a build was checked unless the target build was actually run and the evidence is available. Without a build, mark layout and in-context LQA `NOT ASSESSED`.
- Do not hard-code universal character expansion percentages, font sizes, or locale priority rankings; measure the project's actual strings and target UI.
- Route visual-system decisions to `game-art-direction`, implementation and platform behavior to the relevant engine skill, and store/platform rules to `game-release-liveops` with current official sources.

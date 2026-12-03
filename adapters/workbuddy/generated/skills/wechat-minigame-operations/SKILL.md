---
name: "wechat-minigame-operations"
display_name: "微信小游戏运营"
display_name_en: "Wechat Minigame Operations"
description: "Plan and review WeChat mini-game platform operations covering discovery, sharing entry paths, review readiness, staged releases, and version analytics. Use for a WeChat mini-game launch, rejected submission, sharing-loop diagnosis, release planning, or post-release operations using authorized console data."
description_zh: "微信小游戏运营相关的游戏开发与制作指导。"
description_en: "Plan and review WeChat mini-game platform operations covering discovery, sharing entry paths, review readiness, staged releases, and version analytics. Use for a WeChat mini-game launch, rejected submission, sharing-loop diagnosis, release planning, or post-release operations using authorized console data."
version: "1.0.0"
author: "AgentX"
---

# WeChat Mini-Game Operations

Use this skill for the WeChat-specific operational layer. Generic LiveOps, growth measurement, privacy review, and engineering remain with `game-release-liveops`, `game-growth-marketing`, `game-data-analysis`, and engine skills.

## Lock the operating context

Record the mini-game app/build, current platform console version, target region, account/entity, release channel, source of platform rules, and observation dates. Confirm which console exports or analytics are actually available. Never present a remembered package limit, qualification, discoverability rule, review duration, or revenue term as current fact.

## Discovery and sharing pathways

Map every intended entry point separately: search, existing users, group/social sharing, content/media links, QR or scene entries, and any platform campaign or traffic surface. For each record eligibility, implementation owner, landing route, content promise, consent/privacy behavior, measurement event, and fallback.

- Review title/icon/category/screenshots and first-session experience for the actual stored listing.
- Check share text, media, invitation copy, reward mechanics, and loop limits against current platform rules and game/payment policies.
- Keep referral, invitation, and reward claims server-verifiable and abuse-resistant; route account/security controls to `game-account-security`.
- Distinguish an entry path from its conversion. Define exposure, entry, game start, tutorial completion, and activation denominators before diagnosing a funnel.

## Review readiness and release

1. Build an evidence-backed submission checklist: entity/material permissions, local/age/privacy declarations, required game qualifications, package/profile targets, review accounts and demo instructions, and all console fields.
2. Classify rejected feedback by direct rule, incomplete material, unclear product demonstration, policy/privacy issue, technical failure, or unknown. Assign an owner and evidence path; do not guess at policy interpretations.
3. Define staging, gray release, rollback, remote-config kill switch, and compatibility checks. Test the exact candidate package and configuration before asking for review.
4. Prepare incident and version operations: hotfix criteria, user communication, compensation/rewards checks, crash/latency monitoring, data-migration safety, and a post-release review.

## Measure and iterate

Use authorized exports only. Follow `game-telemetry-engineering` to validate event delivery and `game-data-analysis` to calculate metrics. Separate observed changes, plausible explanations, and causal claims. Experiments need assignment evidence and guardrails; a before/after release comparison can describe movement only. If no export exists, produce a measurement request and mark results `NOT ASSESSED`.

## Deliverable and boundaries

Use `templates/docs/22-wechat-minigame-operations.md`. Deliver a platform evidence card, entry/share map, review checklist, release/rollback plan, measurement plan, and explicit missing inputs.

- This skill cannot log into or operate the WeChat console, approve a submission, or promise review success.
- Do not provide account credentials, payment credentials, or personal data; use isolated test accounts and authorized project material.
- Verify every rule, entitlement, and API for the project's current platform/account/region from official sources at execution time.

## Repository and evidence state

This skill is part of the optional capability line for v3.7.0. The repository provides the method, role and template; it does not provide a live service, representative test data or platform access. Record repository implementation and target-project execution as separate states.

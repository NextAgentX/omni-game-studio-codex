---
name: "game-account-security"
display_name: "游戏账号安全"
display_name_en: "Game Account Security"
description: "Threat-model and verify game account protection, server-authoritative integrity, anti-abuse controls, evidence handling, and appeals. Use for login/session risk, save or currency tampering, replay and automation abuse, reward fraud, moderation escalation, or designing prevention, detection, and response."
description_zh: "游戏账号安全相关的游戏开发与制作指导。"
description_en: "Threat-model and verify game account protection, server-authoritative integrity, anti-abuse controls, evidence handling, and appeals. Use for login/session risk, save or currency tampering, replay and automation abuse, reward fraud, moderation escalation, or designing prevention, detection, and response."
version: "1.0.0"
author: "AgentX"
---

# Game Account Security and Fair Play

Use this skill when accounts, valuable state, ranking, trades, purchases, or multiplayer competition create a meaningful abuse incentive. It covers threat modeling and verified controls around account and game state. Do not promise a specific anti-cheat product, detection rate, or impenetrable client.

## Model assets, adversaries, and trust

1. Identify protected assets: accounts, identities, entitlements, currency, inventory, saves, rankings, rewards, match outcomes, creator content, and support privileges.
2. List realistic actors and motivations, including accidental edge cases, credential abuse, duplicated callbacks, replay, client modification, automation, multi-accounting, boosting, collusion, and social engineering.
3. Map entry points and trust boundaries across client, auth provider, backend, store, support tools, config, and operations. Record which component can be replaced or modified by the player.
4. Rank risks by plausible impact, preconditions, detectability, reversibility, and cost to users. Avoid copied universals such as fixed ban thresholds or "cheat rates".

## Design prevention, detection, and response separately

- **Prevention:** server authority for sensitive transitions, strong session handling, least privilege, idempotency, rate/velocity limits, input and state validation, integrity of config and callbacks, and secure support workflows.
- **Detection:** versioned signals with owner, expected baseline, response, false-positive analysis, and privacy limits. Treat a signal as an investigation input, not guilt.
- **Response:** proportionate actions such as challenge, cooldown, reward hold, rollback, review, suspension, or ban. Define evidence retention, reviewer authority, audit trail, notice, appeal, reversal, and user-data deletion.
- Handle account recovery, shared devices, family/aged-up accounts, region requirements, and accessibility needs without creating lockout traps. Verify policy and legal operations with the project owner.

## Verify controls

1. Build abuse cases with preconditions and expected rejections: forged identity, expired/replayed token, IDOR, request replay, duplicate purchase/reward, impossible movement, invalid score, rapid automation, support escalation, and restored backup.
2. Exercise test environments and observe both intended rejection and collateral effects. Validate that logs are sufficient for review, contain no secrets/unneeded personal data, and can be audited.
3. Test moderation and appeal workflows, including wrong-account actions, false positives, and rollback. Preserve user-visible explanations consistent with policy.
4. Measure prevention/detection where defensible, with denominators, collection coverage, and false-positive limits. Without a real environment and representative data, record `not_run` and leave security efficacy `NOT ASSESSED`.

## Deliverables and boundaries

Use `templates/docs/20-security-anticheat.md`. Deliver the asset map, threat and abuse cases, control matrix, evidence/review workflow, appeal path, and test evidence. Coordinate API/SDK implementation with the backend and engine skill; coordinate multiplayer rules with `game-networking-design`.

Do not use this skill to attack third-party systems, retrieve another player's data, or supply detection-evasion instructions. Do not expose account identifiers, credentials, raw telemetry, or unredacted evidence in shared reports. Security target, legal obligations, and sanctions require project owners and qualified review.

## Repository and evidence state

This skill is part of the optional capability line for v3.7.0. The repository provides the method, role and template; it does not provide a live service, representative test data or platform access. Record repository implementation and target-project execution as separate states.

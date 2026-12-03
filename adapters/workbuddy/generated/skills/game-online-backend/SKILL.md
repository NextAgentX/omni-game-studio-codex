---
name: "game-online-backend"
display_name: "游戏在线后端"
display_name_en: "Game Online Backend"
description: "Design and verify trusted online game services for accounts, saves, inventories, purchases, leaderboards, configuration, and operations. Use when a game needs a backend, server-authoritative state, durable transactions, recovery, or version-compatible online services."
description_zh: "游戏在线后端相关的游戏开发与制作指导。"
description_en: "Design and verify trusted online game services for accounts, saves, inventories, purchases, leaderboards, configuration, and operations. Use when a game needs a backend, server-authoritative state, durable transactions, recovery, or version-compatible online services."
version: "1.0.0"
author: "AgentX"
---

# Game Online Backend

Use this skill for persistent services behind a game. `game-networking-design` owns multiplayer topology and real-time state exchange; this skill owns service boundaries, durable data, transactions, identity, configuration, operations, and recovery. Select only services the product needs.

## Establish service and trust boundaries

1. Confirm game modes, platforms, regions, concurrency assumptions, availability target, data residency, identity provider, purchase paths, account deletion, and operational owner. Record unknowns rather than filling in industry averages.
2. Draw a service/data ownership map. Name the authoritative writer for player profile, saves, currencies, inventory, progression, match results, entitlements, purchases, configuration, and moderation state.
3. Treat every client request as untrusted. Authenticate the caller, authorize the action on the server, validate state transitions and limits, and make sensitive balances/results server-authoritative.
4. Distinguish durable source-of-truth data from caches, event streams, and client projections. Define identifiers, time source, schema ownership, and migration policy for each store.

## Design durable operations

- Model player saves and economy changes as transactions with idempotency keys, optimistic/version checks, audit records, and explicit retry semantics.
- For purchases and ads/reward grants, validate server callbacks against the target platform, handle duplicates and out-of-order delivery, and separate verification, fulfillment, and refund/revocation. Never trust a client receipt or reward claim alone.
- Define read/write contracts, quotas, pagination, conflict resolution, offline behavior, and compatibility with old clients. Use schema versions and staged migrations rather than unversioned payload changes.
- For leaderboards and matchmaking, specify score eligibility, anti-manipulation rules, seasonal reset, tie behavior, eventual consistency, and display behavior.
- Keep remote configuration typed, versioned, auditable, scoped, and defaulted safely when unavailable. Separate config publication from immediate state effects and include rollback.

## Operations and recovery

- Define backup cadence, retention, encryption, access control, restore objectives, and tested restore procedures for durable stores.
- Add service health, latency, error-rate, queue, and reconciliation observations. Distinguish missing data from real zero.
- Plan deploys, migrations, partial failures, dependency outages, rate limits, capacity saturation, abuse controls, and graceful degradation.
- Define deletion/export flows, log redaction, least privilege, secret handling, and audit access. Record the project's privacy/legal owner when data categories require review.
- Verify exact engine/client SDK, cloud service, database, and platform APIs against locked versions and current official documentation; do not copy API examples from a source package.

## Deliverables and verification

Use `templates/docs/19-online-backend.md`. Deliver the service map, trust model, API/data schemas, transaction rules, fail/degrade/recover behaviors, observability plan, and a target-environment test matrix. Execute tests only when a real test endpoint exists; cover happy paths, duplicate retries, stale versions, auth failure, dependency outage, migration rollback, and restore. Without that environment, mark execution `not_run` and conclusions `NOT ASSESSED`.

## Repository and evidence state

This skill is part of the optional capability line for v3.7.0. The repository provides the method, role and template; it does not provide a live service, representative test data or platform access. Record repository implementation and target-project execution as separate states.

## Boundaries

- Do not operate production data, credentials, balances, purchases, or live configuration without explicit authorization and a tested rollback.
- Do not call a design or a local mock a deployed backend.
- Do not make legal conclusions about accounts, payments, data retention, or minors; route those to the project's compliance owner.

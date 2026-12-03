---
name: "game-telemetry-engineering"
display_name: "游戏数据遥测"
display_name_en: "Game Telemetry Engineering"
description: "Design, instrument, verify, and monitor game telemetry from client events through delivery and aggregation. Use when adding analytics events, checking event schemas, fixing missing or duplicated events, planning offline retries, or validating a telemetry pipeline before analysis."
description_zh: "游戏数据遥测相关的游戏开发与制作指导。"
description_en: "Design, instrument, verify, and monitor game telemetry from client events through delivery and aggregation. Use when adding analytics events, checking event schemas, fixing missing or duplicated events, planning offline retries, or validating a telemetry pipeline before analysis."
version: "1.0.0"
author: "AgentX"
---

# Game Telemetry Engineering

Treat telemetry as an observable client-to-analysis contract. `game-data-analysis` starts after data exists; this skill owns how events are named, produced, transported, accepted, monitored, and reconciled. A clean schema does not prove an event fires, reaches the collector, or means what the team thinks it means.

## Decide the measurement request

1. Name the product decision, owner, audience, platform, build, and observation window. Turn each requested metric into required events, entities, properties, denominators, and quality checks.
2. Keep an event dictionary with stable `event_id`, semantic version, trigger condition, entity key, deduplication key, allowed properties, origin, consent gate, retention rule, consumer, and owner. Separate schema changes from value changes.
3. Use the target analytics/backend SDK only after checking its locked version and current official documentation. Record SDK initialization order, environment, app/platform identifiers, consent state, and release/debug switches.
4. Classify events that drive decisions separately from diagnostic events and low-value breadcrumbs. Define sampling only when losses are measurable and explain how it affects denominators.

## Build the delivery contract

- Validate event names and property types before transmission; reject invalid payloads at build time where the toolchain supports it.
- Define idempotency and deduplication for retries, repeated payment/ads callbacks, reconnects, background/foreground transitions, and process restarts.
- Define local buffering, size limits, backoff, retry budget, batching, ordering, clock source, offline behavior, consent withdrawal, and deletion. Never silently drop a failed batch; expose acceptance, rejection, and retry metrics.
- Keep sensitive data out of event names and free text. Prune identifiers and high-cardinality values unless the decision and privacy review require them.
- Document environment isolation so debug/test traffic cannot enter production cohorts, and mark every deliberate exclusion.

## Verify the complete chain

1. Author expected event sequences for a complete core-path scenario, including error branches and app lifecycle changes.
2. Exercise the actual build against the test collector. Compare trigger order, required properties, schema version, duplicate behavior, offline replay, and opt-out behavior against the contract.
3. Check collector-side acceptance and storage. Reconcile expected event counts with received records, then verify the first downstream table/view and metric denominator. A client log without collector evidence is partial.
4. Run negative tests for malformed payloads, oversized queues, clock skew, retries, duplicate callbacks, schema mismatch, missing consent, and incompatible old clients.
5. Monitor volume, acceptance/rejection, schema errors, duplicates, late arrivals, gaps by release/platform, and funnel-step coverage. Alert on changes that can alter decisions; record alert responses and rollback thresholds.

## Deliverables

Use `templates/docs/18-telemetry.md` when a project artifact is useful. Return a reviewable event contract, implementation map, scenario test matrix, accepted/rejected counts, unresolved gaps, and handoff to `game-data-analysis` for metric interpretation. Mark untested implementation or unavailable collector evidence `NOT ASSESSED`.

## Repository and evidence state

This skill is part of the optional capability line for v3.7.0. The repository provides the method, role and template; it does not provide a live service, representative test data or platform access. Record repository implementation and target-project execution as separate states.

## Boundaries

- Do not claim that event collection, SDK integration, a live pipeline, or production monitoring has run when only a plan or source change exists.
- Do not invent vendor APIs, quotas, defaults, identifiers, or retention periods; verify them for the exact platform, region, and SDK version.
- Do not use telemetry to surveil users or collect unnecessary personal data. Privacy, consent, and deletion behavior require project and legal review.
- Mathematical analysis, cohort interpretation, and causal claims remain in `game-data-analysis`.

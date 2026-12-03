# Telemetry Engineering and Verification

> Owned by the telemetry engineer. Separate the event contract, client implementation, collector acceptance, monitoring, and later data analysis.

## Measurement decisions

| Decision | Owner | Audience | Platform/build | Window | Required metric |
|---|---|---|---|---|---|
| [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |

## Event contract

| event_id | Schema version | Trigger | Entity/dedup key | Required properties | Consent gate | Consumer | Owner |
|---|---|---|---|---|---|---|---|
| [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |

- SDK/collector/version:
- Initialization order and environment switch:
- Clock source and timezone:
- Sampling/batching/queue/backoff/retry limits:
- Opt-out, deletion, redaction, and allowed data categories:
- Stable vs. changed values:

## Client-to-analysis path

| Stage | Component/version | Action | Success evidence | Failure/retry behavior |
|---|---|---|---|---|
| Event validation | [TODO] | [TODO] | [TODO] | [TODO] |
| Local buffer | [TODO] | [TODO] | [TODO] | [TODO] |
| Network transport | [TODO] | [TODO] | [TODO] | [TODO] |
| Collector acceptance | [TODO] | [TODO] | [TODO] | [TODO] |
| First downstream table/view | [TODO] | [TODO] | [TODO] | [TODO] |

## Scenario verification

| Scenario | Build/device | Expected events/order | Actual client evidence | Collector/table evidence | Duplicate/retry result | Status |
|---|---|---|---|---|---|---|
| Complete core path | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| App lifecycle/offline/reconnect | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Consent/opt-out | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Invalid schema | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Duplicate purchase/reward callback | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Old-client compatibility | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | not_run |

## Monitoring and reconciliation

| Signal | Expected baseline/source | Alert/action | Owner | Evidence and response |
|---|---|---|---|---|
| Rejected/invalid payloads | [TODO] | [TODO] | [TODO] | [TODO] |
| Duplicate/late events | [TODO] | [TODO] | [TODO] | [TODO] |
| Missing events by release/platform | [TODO] | [TODO] | [TODO] | [TODO] |
| Queue/retry saturation | [TODO] | [TODO] | [TODO] | [TODO] |

## Limits and handoff

- Implemented but unexecuted checks:
- Missing collector/production evidence:
- Privacy/legal review owner:
- Handoff to `game-data-analysis`: contract version, accepted data window, known gaps, and denominator caveats.
- Overall status: `PASS` / `PARTIAL` / `NOT ASSESSED`

# Online Backend Architecture and Recovery

> Owned by the backend architect. This is a game-service design, not a multiplayer real-time topology or anti-cheat efficacy claim.

## Service context

| Game/build | Platforms/regions | Expected concurrency | Availability target | Identity provider | Owner |
|---|---|---|---|---|---|
| [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |

Data residency, account deletion/export, purchase paths, compatibility, and cost constraints: [TODO]

## Service and data ownership

| Service/API | Source of truth | Writer/authority | Readers | Cache/projection | Schema owner |
|---|---|---|---|---|---|
| [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |

## Trust and authorization

- Client untrusted inputs:
- Authentication/session validation:
- Authorization and ownership checks:
- Sensitive balance/result writers:
- Rate/velocity and payload limits:
- Secrets/logging/audit rules:

## Durable operations

| Operation | State transition | Idempotency/version check | Audit record | Retry/duplicate behavior | Failure/rollback |
|---|---|---|---|---|---|
| Save read/write | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |
| Currency/inventory grant | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |
| Purchase fulfillment/revocation | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |
| Leaderboard score | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |
| Remote config publish | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |

## API and schema compatibility

| Contract | Current version | Old-client support | Migration step | Rollback | Owner |
|---|---|---|---|---|---|
| [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |

## Operations and recovery

| Concern | Plan | Evidence/test | Status |
|---|---|---|---|
| Backup and retention | [TODO] | [TODO] | not_run |
| Restore objective and drill | [TODO] | [TODO] | not_run |
| Deploy/migration/schema rollback | [TODO] | [TODO] | not_run |
| Dependency/region outage | [TODO] | [TODO] | not_run |
| Capacity/rate limits | [TODO] | [TODO] | not_run |
| Account deletion/export | [TODO] | [TODO] | not_run |

## Environment verification

| Scenario | Environment/build | Expected | Observed evidence | Status |
|---|---|---|---|---|
| Save write/read | [TODO] | [TODO] | [TODO] | not_run |
| Duplicate/stale request | [TODO] | [TODO] | [TODO] | not_run |
| Unauthorized/ownership mismatch | [TODO] | [TODO] | [TODO] | not_run |
| Dependency outage/degraded behavior | [TODO] | [TODO] | [TODO] | not_run |
| Migration rollback/restore | [TODO] | [TODO] | [TODO] | not_run |

## Version evidence and unresolved risks

| Engine/client SDK/service/database | Exact version | Official source checked | Limitation |
|---|---|---|---|
| [TODO] | [TODO] | [TODO] | [TODO] |

- Deployed environment actually tested:
- Missing inputs:
- Overall status: `PASS` / `PARTIAL` / `NOT ASSESSED`

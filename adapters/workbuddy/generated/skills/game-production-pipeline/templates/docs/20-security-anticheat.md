# Account Security, Fair Play, and Abuse Response

> Owned by the security/anti-abuse engineer. Record threats and controls; detection signals are evidence for review, not automatic guilt. This template is not an audit result.

## Protected assets and context

| Asset | Value/loss | Platforms | Storage/authority | Owner |
|---|---|---|---|---|
| Account/session | [TODO] | [TODO] | [TODO] | [TODO] |
| Currency/inventory/entitlement | [TODO] | [TODO] | [TODO] | [TODO] |
| Save/progression | [TODO] | [TODO] | [TODO] | [TODO] |
| Ranking/match result | [TODO] | [TODO] | [TODO] | [TODO] |

## Threat and abuse cases

| Actor/motivation | Entry point/trust boundary | Abuse case | Preconditions | Impact | Risk |
|---|---|---|---|---|---|
| [TODO] | [TODO] | Credential abuse, replay, tamper, automation, multi-account, collusion, support abuse | [TODO] | [TODO] | [TODO] |

## Controls

| Risk | Prevention | Detection signal and baseline | Response | False-positive/appeal | Owner | Evidence |
|---|---|---|---|---|---|---|
| [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] | [TODO] |

Prevention must include server authority for sensitive transitions, authentication/authorization, idempotency, limits, input/state validation, and trusted support operations. Detection signals need privacy limits, retention, and investigation rules. Response must distinguish challenge, hold, review, rollback, suspension, and ban.

## Verification matrix

| Abuse case | Environment/build | Expected rejection/detection | Observed evidence | Collateral impact | Status |
|---|---|---|---|---|---|
| Forged/expired identity | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Replay/duplicate request | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Ownership mismatch | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Invalid sensitive state | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Support action rollback | [TODO] | [TODO] | [TODO] | [TODO] | not_run |
| Appeal and evidence access | [TODO] | [TODO] | [TODO] | [TODO] | not_run |

## Evidence and fairness review

- Audit trail fields/access:
- Minimum evidence needed for reviewer:
- User notice/appeal/reversal path:
- Privacy and legal owner:
- Measured prevention/detection denominators:
- Known false positives / unresolved attacks:
- Overall security efficacy: `NOT ASSESSED` until verified in a representative environment.

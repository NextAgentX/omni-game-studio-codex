---
name: "game-community-operations"
display_name: "游戏社区运营"
display_name_en: "Game Community Operations"
description: "Use when a game team is establishing or improving a player community, creator program, UGC activity, moderation policy, crisis escalation, or a feedback loop from players to the product team."
description_zh: "游戏社区运营相关的游戏开发与制作指导。"
description_en: "Use when a game team is establishing or improving a player community, creator program, UGC activity, moderation policy, crisis escalation, or a feedback loop from players to the product team."
version: "1.0.0"
author: "AgentX"
---

# Game Community Operations

## Overview

Treat a game community as a player-support and feedback environment with explicit ownership, safety boundaries, and evidence. Community activity, creator reach, and UGC volume do not by themselves prove player satisfaction or product impact.

## When to use

- A game needs a community purpose, platform plan, moderation rules, or staffing responsibilities.
- The team is planning creator partnerships, UGC submissions, rewards, showcases, or community events.
- Player reports, moderation incidents, privacy issues, or public criticism need an escalation path.
- The product team wants to route community feedback into a traceable backlog and review loop.

Use `game-release-liveops` for release cadence, service operation, platform submission, and live metrics. Use `game-data-analysis` when the task requires calculating results from authorized data. Use this skill for community governance and creator/UGC operations.

## Required inputs

Confirm the game and version, operating stage, target players, region/language, community platform, objective, staffing and tools, data sources, known risks, decision owner, and escalation contacts. If an input is missing, state the assumption and its consequence. Do not invent player sentiment or community metrics.

## Workflow

1. **Set the purpose and boundary.** Define whom the community serves, the value it offers, supported topics, brand tone, platform rules to verify, and the boundary between community discussion, customer support, product feedback, and safety response.
2. **Plan creator participation.** Use explainable, project-defined qualitative criteria such as content fit, audience relevance, collaboration intent, delivery quality, and documented risks. State how each group is reviewed and supported. Do not use universal follower thresholds, payment ratios, ROI formulas, or private player profiles.
3. **Specify UGC activities.** Record the theme, eligibility, submission and review process, publication channels, attribution, permitted use and duration, withdrawal/takedown, appeal, rewards, schedule, owner, and fallback. Do not assume a submission grants perpetual or exclusive rights.
4. **Define community governance.** Make rules, reporting routes, evidence-handling limits, moderation options, and escalation owners easy to find. Separate ordinary disputes from credible safety threats, privacy exposure, account issues, and broad service incidents.
5. **Route feedback with evidence.** Preserve an authorized source link or de-identified excerpt. Keep observed behavior, player quotations, interpretation, and proposed action separate. Record coverage, selection bias, counterexamples, confidence, product owner, response, and status.
6. **Define measures before reading results.** For each measure, state the event/object, numerator, denominator, time window, segment, source, coverage, and privacy limits. Without usable data, mark `NOT ASSESSED`; do not treat correlation as causation or participation as satisfaction.
7. **Assign people and review gates.** Name the daily operator, creator/UGC owner, safety/privacy escalation contact, product feedback owner, public-statement approver, and backup. Record approvals and unresolved risks.
8. **Review and adapt.** Compare the original objective with execution, observed outcome, unexpected effects, evidence limits, and next owner. Update the plan only from traceable evidence and current platform guidance.

## Output

Use `templates/docs/16-community-operations.md` when available. Deliver a scoped plan with:

- community purpose, player/platform scope, assumptions, and success signals;
- creator criteria and review process, UGC rules and rights, moderation and escalation paths;
- feedback evidence and limitations, metric definitions, named owners, approval gates, and next actions.

For a narrow request, provide only the relevant section and its necessary dependencies. Do not force a full community plan onto an unrelated game task.

## Safety and decision boundaries

- Do not publish messages, contact players or creators, issue rewards, enforce bans, or make crisis decisions on the project's behalf.
- Public statements, crisis responses, creator rewards, contracts, and external commitments require approval by an authorized human before release or execution.
- Legal, minors, privacy, intellectual property, contests/raffles, and platform-policy questions require review by the project's qualified owner. Verify current platform rules for the target region and date; do not present this workflow as legal advice.
- Collect only the information needed for the stated operation. Do not create unauthorized player profiles, cross-service identity records, or sensitive-personal-data lists.
- Never turn a small, self-selected set of community comments into a claim about all players. State who is missing from the evidence and what separate research would answer the broader question.
- Do not copy host-specific user-tiering, profile-writeback, fixed SLA, budget, or ROI mechanics into a project plan.

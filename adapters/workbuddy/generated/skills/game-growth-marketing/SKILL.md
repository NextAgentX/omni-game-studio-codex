---
name: "game-growth-marketing"
display_name: "游戏增长营销"
display_name_en: "Game Growth Marketing"
description: "Diagnose game user acquisition funnels and improve app-store listing discoverability and conversion through evidence-led hypotheses and experiments. Use for UA creative/channel diagnosis, store metadata, keyword research, product-page experiments, or localized store assets; actual console data and platform access must be supplied by the project."
description_zh: "游戏增长营销相关的游戏开发与制作指导。"
description_en: "Diagnose game user acquisition funnels and improve app-store listing discoverability and conversion through evidence-led hypotheses and experiments. Use for UA creative/channel diagnosis, store metadata, keyword research, product-page experiments, or localized store assets; actual console data and platform access must be supplied by the project."
version: "1.0.0"
author: "AgentX"
---

# Game UA and Store Growth

Help a game team turn acquisition and store-page questions into measurable, reviewable work. Separate user acquisition (UA) diagnosis from app-store optimization (ASO), and use only the evidence available for the chosen platform, region, campaign, build, and period.

## Choose a work mode

- **UA diagnosis:** assess campaign, creative, audience, channel, landing/store page, install, and first-session fit. Identify which observed funnel step is weak before proposing a change.
- **ASO and store page:** review locale-specific title/subtitle/description/keywords where the platform exposes them, screenshots, icon, video, ratings/reviews, and product-page conversion. Separate search visibility from page conversion.
- **Idea-only planning:** when no console or campaign data is available, produce hypotheses, an instrumentation request, and an experiment plan. Mark all performance conclusions `NOT ASSESSED`.

## Inputs and workflow

1. Confirm the game/build, target audience, platform/store, locale, campaign/channel, dates, attribution window, and decision to be made. Record which console exports or analytics are actually available.
2. Define funnel entities and denominators before comparing results: eligible impressions, clicks or store-page visits, first installs, attributed installs, first launches, and a project-defined activation event. Note attribution model, consent constraints, missing coverage, and any privacy-safe aggregation limits.
3. Segment only where the data supports a meaningful comparison, such as campaign/creative, locale, platform, placement, or build. Check date alignment, spend coverage, duplicate events, cohort maturity, and store-page exposure before interpreting changes.
4. Diagnose the earliest supported gap. Low click-through can motivate a creative/audience hypothesis; store visits without installs can motivate a page/message hypothesis; installs without first-session activation can motivate an expectation-to-product or onboarding hypothesis. These are hypotheses until tested, not automatic causal explanations.
5. Propose one primary change at a time where feasible. State target segment, hypothesis, primary metric and exact denominator, guardrails (such as activation, retention, crash rate, or review quality), observation window, data source, decision rule, and rollback owner before results are viewed.
6. For ASO, keep a dated record of locale, current metadata/assets, keyword evidence source, ranking or impression coverage if available, product-page conversion, experiment variant, and platform constraints. Distinguish search visibility from conversion; do not infer keyword demand from a rank snapshot alone.
7. Review experiment assignment, sample coverage, concurrent campaigns/releases, seasonality, and attribution changes. Report descriptive movement separately from causal evidence. Route raw cohort/funnel calculations to `game-data-analysis` when the work requires data processing or statistical analysis.
8. Deliver prioritized actions with evidence, uncertainty, dependencies, and an explicit `NOT ASSESSED` list. Do not promise CPI, ranking, installs, revenue, or uplift.

## Deliverable

Use `templates/docs/15-growth-marketing.md` for a reusable brief, funnel diagnosis, or ASO experiment. If data is absent, fill the data request and hypothesis sections and leave result fields unassessed; do not fill them with illustrative numbers that could be mistaken for outcomes.

## Boundaries

- This skill does not operate ad accounts, spend budgets, publish store metadata, or change live campaigns. It can prepare recommendations; external actions require explicit user instruction and appropriate account access.
- Do not assume access to store consoles, attribution providers, paid ASO tools, or campaign exports. Name each required export and the responsible project owner.
- Do not reuse fixed performance targets, ranking promises, CPI/ROAS thresholds, budgets, or uplift percentages from examples or source materials. Set decision rules from the project's baseline and business constraints before reading experiment results.
- Follow the target platform's current advertising, attribution, privacy, and store policies. Verify policy details against current official documentation for the specific platform and region.
- Correlation, a before/after comparison, or an attributed install count alone does not prove that a creative, keyword, or store change caused the outcome.

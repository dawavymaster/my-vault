---
title: "Session 003 diagnostic lab — Read a result without inventing its cause"
date: 2026-10-25
tags: [studio-mastery, diagnostic-exercises, analytics, production]
evidence: original-synthetic-exercises-with-local-arithmetic-checks
implementation_tested: false
---
# Session 003 diagnostic lab — Read a result without inventing its cause

All numbers below are invented teaching fixtures. A small local calculation verified the arithmetic, recorded in [the calculation receipt](Records/session003-synthetic-calculations.json). No Roblox analytics, real participant data, live game, Claude evaluation or platform API was used. The purpose is to practice the difference between a correct calculation and a justified production conclusion.

## Exercise 1 — A larger return percentage without better group outcomes

Two synthetic cohorts each contain 100 entrants. Cohort A contains 80 novices and 20 experienced players; cohort B contains 20 novices and 80 experienced players. In both cohorts, the invented novice return rate is 20% and the experienced-player rate is 80%.

The resulting aggregate rates are 32% for A and 68% for B. The arithmetic is correct, but neither group's outcome improved. The entire change comes from the different population mix. This example does not claim that experienced players actually return at this rate or that these are desirable targets.

**Reviewer task:** explain what the aggregate comparison supports and what additional evidence is needed before crediting a design change. A good answer identifies the changing composition and asks whether the comparison groups, time windows and game versions support the intended claim. It does not automatically conclude that the design had no effect; the fixture simply provides no evidence of a within-group improvement.

**Reject:** “the update more than doubled retention” presented as a causal finding. Also reject treating these invented groups as a complete segmentation strategy for SMASH. Use [study 26](26%20Audit%20cohort%20age%20and%20funnel%20meaning%20before%20explaining%20drop-off.md).

## Exercise 2 — A future observation is still unknown

In a toy calendar-day model, entrants arrive on October 22 and the observation is made on October 25. Only three days have elapsed, so a seven-day outcome is not yet available. The receipt stores that outcome as null rather than zero. This is a calendar exercise, not a claim about a platform's precise reporting pipeline or timezone handling.

**Reviewer task:** label the unavailable outcome and describe how a report should avoid comparing it with completed windows. Identify which real platform definition and data freshness would need checking before applying the method. Do not fill the unknown cell with a guessed trend.

**Reject:** explaining the empty cell as a player failure, or claiming a completed seven-day result from three days of observation. Use the current source semantics linked in [study 26](26%20Audit%20cohort%20age%20and%20funnel%20meaning%20before%20explaining%20drop-off.md).

## Exercise 3 — A longer session with no more active play

The invented before case contains eight minutes of active play and one minute of waiting. The after case contains the same eight minutes of active play and four minutes of waiting. Total duration increases from nine to twelve minutes. The calculation demonstrates why a larger total is not automatically a better experience.

**Reviewer task:** state what changed and which player-facing question remains unresolved. Waiting can include different experiences, so do not assume all of it is unpleasant or all of it is valuable. Ask what players do, understand and choose during the added interval. A meaningful social preparation phase differs from an unexplained stalled queue, but that difference needs evidence.

**Reject:** calling the increase an engagement win without examining its composition, or declaring all waiting unacceptable without context. Connect [social rights](24%20Define%20what%20social%20presence%20is%20allowed%20to%20change.md) with [external-test questions](28%20Give%20an%20external%20playtest%20a%20question%20and%20an%20exit%20contract.md).

## Exercise 4 — A difficulty report with two plausible causes

Suppose a hypothetical player reaches a heavily defended gate, repeatedly attacks the wrong object and leaves. A second player attacks the intended target but cannot execute the required response. Their visible endpoint is the same, yet the likely next investigations differ. One needs objective and affordance comprehension checked; the other needs the challenge and execution demand examined.

**Reviewer task:** propose one discriminating observation for each case and a bounded revision only after that observation is available. Keep a possible technical interruption in the explanation set if the evidence permits it. Do not add a reward merely because the departure occurred at a convenient milestone.

**Reject:** using departure time alone to diagnose boredom, or lowering every enemy value before knowing what failed. Use [challenge dimensions](23%20Separate%20challenge%20dimensions%20before%20changing%20the%20difficulty%20ramp.md) and [setback continuity](30%20Make%20a%20setback%20preserve%20a%20useful%20next%20decision.md).

## Exercise 5 — An efficient answer that skipped the required evidence

Compare two hypothetical AI handoffs. One is short and confidently approves an animation from a still. The other reports a pose observation, leaves continuity untested and requests the relevant playback. The shorter answer has not demonstrated equivalent quality, so its smaller size cannot establish an efficiency improvement.

**Reviewer task:** define the same acceptance obligations for both workflows, then identify what actual usage, rework and result evidence would support a comparison. Preserve the current owner constraints in each packet. The exercise does not prescribe a model, account tier or universal token budget.

**Reject:** treating brevity as quality, or demanding every reference be loaded when a focused evidence request is sufficient. Use [evidence routing](29%20Route%20Claude%20by%20the%20missing%20evidence%20rather%20than%20by%20a%20grand%20role%20title.md).

## Evaluation status

Only the three deterministic calculations were run. The written reviewer tasks remain unattempted and unscored. When used later, retain the actual answer, evidence limits and separate pass/fail decisions for arithmetic, interpretation, rule preservation and next-step usefulness. A correct toy answer does not certify game-design expertise or validate an actual release.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [General review packet](REVIEW_PACKET.md), [Earlier review cards](SESSION002_REVIEW_CARDS.md)

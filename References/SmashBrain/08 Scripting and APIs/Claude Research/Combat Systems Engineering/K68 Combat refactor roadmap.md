---
title: K68 Combat refactor roadmap
tags: [research, combat, roadmap, planning]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K68 Combat refactor roadmap

**Purpose:** an ordered, low-risk sequence for applying this track to the live game, smallest and most measurable steps first, each preserving the approved feel. Nothing here is authorized until the owner asks.

## Mechanism: principles
- Measure the current behavior first (baseline), change one thing, measure again.
- Prefer shared-function fixes over per-hero patches (300 heroes).
- Never change approved feel numbers without the owner; engineering changes should make the same numbers hold under latency.
- Each step ends with vault records and open issues.

## Application: steps

| # | Step | Notes | Risk | Evidence to collect |
|---|---|---|---|---|
| 0 | Diff live combat against the export; refresh K02 findings | Read-only | None | List of fixed/unfixed findings |
| 1 | Baseline: K62 matrix S1, S2, S4 on live behavior in a copy | Studio, copy only | None | Numbers per preset |
| 2 | Per-action token buckets with release passthrough | One function in SpiderCombatServer | Low | Spam test S6 |
| 3 | Validate `value` per action branch | Shared admission | Low | Malicious payload asserts |
| 4 | Extract pure `resolveHit` and `actionState` with asserts | No behavior change | Low | Asserts identical outcomes on replayed logs |
| 5 | Victim-side control budget (alternation lock) | Owner-approved rule already | Medium | Two-bot alternation scenario |
| 6 | Seq numbers and Result replies for M1 | Removes phantom swings | Medium | Phantom count at 3G |
| 7 | Server input buffer (0.1 s) for M1 | Keeps string speed | Medium | Dropped M1 count at 4G |
| 8 | Ping-aware capped rewind in `MeleeTargets` | Replace fixed ages | Medium | Hit rate per preset, defender complaints |
| 9 | Finisher push via short LinearVelocity, client push cue | Distance consistency | Medium | Distance spread, victim stutter |
| 10 | Move data module for default M1 + one hero, with lint | Start of data-driven migration | Medium | Lint output, unchanged behavior |
| 11 | Cue timestamps and stale-drop in CombatFX090 | Presentation only | Low | Stale drops at 3G |
| 12 | Hurtbox parts and collision groups | Touches every character | Higher | Hittability parity screenshots, fling test |
| 13 | Harness automation with StudioTestService | Tooling | Low | Scenario pass report |
| Later | Server authority spike in a separate place | Beta feature | High | Visualizer numbers |

## Failure checklist
- Skipping the baseline.
- Bundling several steps into one change.
- Editing the live place without the owner's request.
- Declaring success from harness passes without a feel review.

## Sources
- This track's notes; [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md); project `CLAUDE.md` workflow rules.

## Evidence limits
Ordering is judgment; effort estimates omitted on purpose.

## Next exercise
Do step 0 and step 1 and record the results in this note's next revision.

Related: [K Combat Systems Engineering](INDEX.md) · [K02 Audit of the exported M1 path](K02%20Audit%20of%20the%20exported%20M1%20path.md) · [K62 Network condition test matrix](K62%20Network%20condition%20test%20matrix.md)

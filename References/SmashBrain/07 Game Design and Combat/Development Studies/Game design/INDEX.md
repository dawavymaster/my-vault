---
title: "Game design development index"
tags: [development, product, index]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Game design

Production questions for SMASH Universe. These are researched proposals, not evidence of current live behavior. Owner-approved locomotion, G-only stun/knockdown and Theme089/Inked Steel remain constraints. Source pages were read on 2026-10-15; older creator articles are version-scoped design explanations. Tests below are proposed investigations, not completed runs.

- [The repeatable fight decision loop](The%20repeatable%20fight%20decision%20loop.md) — A superhero arena needs a repeatable decision worth returning to after the cinematic surprise has worn off.
- [Roster slices for useful playtests](Roster%20slices%20for%20useful%20playtests.md) — A large roster makes exhaustive first-pass comparison expensive and can hide shared-system defects behind character variety.
- [Mode populations and queue fragmentation](Mode%20populations%20and%20queue%20fragmentation.md) — Additional modes can reduce the number of suitable opponents available in each existing mode.
- [Round phases as player promises](Round%20phases%20as%20player%20promises.md) — Round phases are player-facing promises about what actions are meaningful now.
- [Late join expectations and fair starts](Late%20join%20expectations%20and%20fair%20starts.md) — Joining an active arena asks a newcomer to understand a fight already in progress.
- [Spawn placement as reengagement design](Spawn%20placement%20as%20reengagement%20design.md) — Respawning should return a player to a legible choice, not simply to an empty coordinate.
- [Participation and contribution rewards](Participation%20and%20contribution%20rewards.md) — An arena can reward useful participation without making the last damaging hit the only meaningful act.
- [Ties and results that explain themselves](Ties%20and%20results%20that%20explain%20themselves.md) — A result screen should settle the round's story.
- [Bot participation as a player contract](Bot%20participation%20as%20a%20player%20contract.md) — Bots can maintain an active arena, but their presence changes what a match result means.
- [Skill depth without control denial](Skill%20depth%20without%20control%20denial.md) — SMASH's G-only stun and knockdown rule is a productive design boundary.
- [Spectator information and combat boundaries](Spectator%20information%20and%20combat%20boundaries.md) — Spectating can help players learn, but a spectator interface can expose information unavailable to active fighters.
- [Mastery goals beyond ownership](Mastery%20goals%20beyond%20ownership.md) — Owning a hero and mastering a hero are different achievements.
- [Map and mode compatibility questions](Map%20and%20mode%20compatibility%20questions.md) — A map that supports an exciting duel may perform poorly in free-for-all combat.
- [Player choice and avoidable friction](Player%20choice%20and%20avoidable%20friction.md) — Friction is useful only when it supports a meaningful decision.
- [Prototype questions before feature scope](Prototype%20questions%20before%20feature%20scope.md) — A prototype should answer a risky question before the team pays for a complete feature.
- [Party skill gaps and shared fun](Party%20skill%20gaps%20and%20shared%20fun.md) — Friends with different skill levels can want the same session for different reasons.
- [Novelty versus learned combat language](Novelty%20versus%20learned%20combat%20language.md) — A new hero should feel distinctive without forcing players to relearn every basic combat signal.
- [Ending a session without punishment](Ending%20a%20session%20without%20punishment.md) — A satisfying session needs a clean stopping point.
- [Design change records that preserve intent](Design%20change%20records%20that%20preserve%20intent.md) — A design proposal should preserve the reason for a change, not just its newest numbers.

Related: [Development home](../../../14%20Studio%20Production/Knowledge/Development/INDEX.md), [Knowledge home](../../../14%20Studio%20Production/Knowledge/INDEX.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)

Project context: [Round-flow history](../../SMASH%20Systems/Match%20flow.md), [Game systems](../../SMASH%20Systems/INDEX.md). Historical notes locate decisions and systems; they are not current-code verification.

<!-- development:specialist -->
## Specialist and cross-discipline work

[Game Design Specialist](../../../14%20Studio%20Production/Agents/Game%20Design%20Specialist.md) applies this research with focused retrieval, deliverables and a competency challenge. Use [Production routes](../../../14%20Studio%20Production/Knowledge/Development/Production%20routes.md) when a problem spans multiple disciplines.
<!-- /development:specialist -->

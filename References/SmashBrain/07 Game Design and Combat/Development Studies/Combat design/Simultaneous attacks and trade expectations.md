---
title: "Simultaneous attacks and trade expectations"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Simultaneous attacks and trade expectations

Two attacks can appear simultaneous while arriving at the authoritative system in different orders. Design needs an explicit outcome rule for trades, interruption and defeat, then presentation needs to make that rule understandable. A local recording alone cannot establish that the server processed both contacts at the same instant.

For SMASH, investigate whether a committed regular attack remains valid after its attacker is defeated and how G initiation competes with other events. Preserve G-only stun and knockdown. Do not assume that a dramatic hit reaction means an opposing action was canceled; that is a separate gameplay decision.

Failure cases include one participant seeing a confirmed hit that never affects health, two clients disagreeing about who was defeated first, or a round result omitting a late accepted action. A corrective animation that visually rewinds a fighter can make a consistent rule feel inconsistent if it has no understandable feedback.

Validate mirrored attack sequences under controlled network variation. Keep input intention, request time, acceptance order and result presentation separate. Repeat with equal health, different remaining health and a round cutoff. Explain observed differences as hypotheses until logs support them. The design output should identify acceptable outcomes and presentation requirements; it should not promise a particular networking architecture or universal fairness across every connection.

Research basis: [Riot — VALORANT Gameplay Consistency Update](https://playvalorant.com/en-us/news/game-updates/valorant-gameplay-consistency-update/) — felt combat inconsistency can have several competing explanations; [Roblox — Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) — device and network simulation support controlled testing. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Attack timelines as an evidence table](Attack%20timelines%20as%20an%20evidence%20table.md), [G initiation and victim participation](G%20initiation%20and%20victim%20participation.md), [Damage-over-time attribution and interruption](Damage-over-time%20attribution%20and%20interruption.md)

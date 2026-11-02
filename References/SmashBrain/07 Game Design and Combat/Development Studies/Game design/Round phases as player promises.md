---
title: "Round phases as player promises"
tags: [development, product, game-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Round phases as player promises

Round phases are player-facing promises about what actions are meaningful now. The owner’s October 12 notes describe an automatic waiting countdown, map vote, loading, round and results cycle, with PLAY marking readiness. Those notes are a historical design baseline; implementation verification must inspect the current round controller before any change.

Create a phase matrix with entry condition, permitted player actions, visible explanation, exit condition and interruption behavior. Distinguish ready, voting and admitted to the arena. A selected hero should not look committed if admission failed. A timer reaching zero should lead to a named next state rather than an unexplained frozen screen.

The dangerous failure is two interfaces telling different stories: PLAY says ready while the vote assumes participation, or results arrive while a delayed client still sees combat controls. Another failure is allowing the M menu during a match because a reusable lobby overlay forgot the owner restriction.

Validate a paper walkthrough first, then propose a future multi-client session covering join, leave, character death and delayed loading at every phase boundary. For each case, ask what the player believes happened and what the server would accept. Prefer an explicit pending or unavailable state over an optimistic interface that must later revoke a promise.

Research basis: [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled; [Roblox — Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) — device and network simulation support controlled testing. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Match flow](../../SMASH%20Systems/Match%20flow.md) — locates the documented phase model without claiming fresh runtime verification.

Related: [Game design index](INDEX.md), [Late join expectations and fair starts](Late%20join%20expectations%20and%20fair%20starts.md), [Ties and results that explain themselves](Ties%20and%20results%20that%20explain%20themselves.md), [Ending a session without punishment](Ending%20a%20session%20without%20punishment.md)

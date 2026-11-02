---
title: "Teaching regular attacks and confirmed outcomes"
tags: [development, product, player-onboarding ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Teaching regular attacks and confirmed outcomes

A newcomer needs to distinguish attempting an attack from landing it. Teaching only the input can leave them confused by misses, blocks and protected targets. A useful lesson presents an action, a visible result and a reason the next attempt might differ.

For SMASH, use a verified ordinary attack and preserve the G-only stun/knockdown rule. The lesson should explain confirmed damage through the game's existing feedback vocabulary, not invent a tutorial-only hit reaction. If a historical marker or damage number is referenced, verify that the current attack path actually produces it.

Failure cases include a tutorial advancing when the player swings out of range, celebrating a hit rejected by the server, or displaying the same cue for a blocked and unblocked attack. Players may then learn to trust spectacle rather than the outcome that matters for their next decision.

Validate with a clean hit, clear miss and defensive response. Ask the player to identify what happened before revealing any instructional text. Then move the target or change spacing so they must apply the idea again. Include delayed confirmation in a future authorized network test. A good lesson teaches an observable combat distinction while remaining short; it should not turn into an exhaustive explanation of damage formulas or implementation internals.

Research basis: [Roblox — Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) — contextual instruction and timed hints are onboarding techniques; [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Confirmed outcomes and visual feedback](../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md) — turns confirmed feedback into a learning objective.

Related: [Player onboarding index](INDEX.md), [Learning defense through readable outcomes](Learning%20defense%20through%20readable%20outcomes.md), [Cooldown hints and failed attempts](Cooldown%20hints%20and%20failed%20attempts.md), [The first defeat as a learning opportunity](The%20first%20defeat%20as%20a%20learning%20opportunity.md)

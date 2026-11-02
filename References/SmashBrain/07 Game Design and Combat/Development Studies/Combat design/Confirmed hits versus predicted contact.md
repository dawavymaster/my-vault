---
title: "Confirmed hits versus predicted contact"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Confirmed hits versus predicted contact

Fast feedback and trustworthy feedback are different requirements. A local swing may animate immediately, while damage remains subject to authoritative validation. Design the feedback vocabulary so the player can distinguish attempting an action from actually damaging an opponent, especially when protection, range or timing invalidates the contact.

SMASH's historical hit-confirmation note describes server-confirmed crosshair feedback. Treat that as a useful baseline to verify, not proof that every present attack path follows it. A proposed audit should compare ordinary melee, ranged basics, damage over time and G sequences for consistent confirmation meaning.

Failure occurs when a local spark, sound and damage number celebrate a hit the server later rejects. Another occurs when damage succeeds but a delayed confirmation looks like a second hit. Reusing one dramatic effect for block, miss and accepted damage also prevents the player from learning why an exchange failed.

Validate a result matrix containing accepted damage, block mitigation, invulnerability, out-of-range rejection and target disappearance. Include repeated rapid hits so feedback reuse cannot duplicate or erase outcomes. Review at normal latency and degraded conditions using future authorized tests. Ask players what each signal means before showing the state log. A reliable feedback system lets them make a correct next decision without needing to know the networking details.

Research basis: [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests; [Riot — VALORANT Gameplay Consistency Update](https://playvalorant.com/en-us/news/game-updates/valorant-gameplay-consistency-update/) — felt combat inconsistency can have several competing explanations. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Confirmed outcomes and visual feedback](../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md) — adds a concrete result matrix to the existing authority principle.

Related: [Combat design index](INDEX.md), [Attack timelines as an evidence table](Attack%20timelines%20as%20an%20evidence%20table.md), [Block and parry outcome vocabulary](Block%20and%20parry%20outcome%20vocabulary.md), [Damage-over-time attribution and interruption](Damage-over-time%20attribution%20and%20interruption.md)

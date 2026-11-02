---
title: "Non-damaging mobility and combat value"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Non-damaging mobility and combat value

A movement action can have substantial combat value without dealing damage. It changes approach distance, escape options, facing and the ability to choose an engagement. SMASH's approved Q movement rules therefore deserve a tactical review even though they are not an additional attack slot.

Use the current hero-specific implementation as the baseline. Preserve approved locomotion, dash appearance and grapple exceptions; historical cooldown notes are not enough to establish present values. Evaluate what position Q creates and what commitment remains afterward. A movement-only action should not acquire incidental damage or regular stun through a reused effect helper.

Failure cases include crossing a threat without a readable path, arriving behind an opponent with no opportunity for either player to understand facing, or escaping every missed attack with no meaningful cost. Another is giving a cosmetic trail a collision side effect that silently turns mobility into an attack.

Validate approach, retreat, sideways repositioning and movement near boundaries. Compare the action from the user's and opponent's normal cameras. Include obstructed destinations, slopes and another fighter occupying the endpoint. Record whether the final position matches the visible travel and whether the next available action is predictable. Any tuning proposal should identify a tactical problem while keeping the owner's existing movement identity as a protected constraint.

Research basis: [Roblox — Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — narrow prototypes investigate rules and edge cases; [Roblox — Raycasting](https://create.roblox.com/docs/workspace/raycasting) — raycasts query geometry along a defined direction and length. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) — preserves Q movement and existing hero exceptions.

Related: [Combat design index](INDEX.md), [Recovery windows that remain actionable](Recovery%20windows%20that%20remain%20actionable.md), [Grapple eligibility as a readable contract](Grapple%20eligibility%20as%20a%20readable%20contract.md), [Hit geometry and visible attack promises](Hit%20geometry%20and%20visible%20attack%20promises.md)

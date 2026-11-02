---
title: "Bot damage attribution and reward eligibility"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bot damage attribution and reward eligibility

## SMASH production guidance

Combat attribution and reward eligibility are related but separate. A bot can damage a human and appear on a scoreboard without owning a player economy profile. A human can defeat a bot, but the reward still depends on current mode, participation policy, pair limits and an authoritative death outcome. Keep actor identity explicit instead of overloading a Player field with a fabricated object.

Record the last relevant damage source and actual damage contribution through the shared combat path. Clear incompatible stale attribution when another source becomes responsible. Mark a death outcome processed before callbacks that may yield, then let reward policy decide whether it grants anything. Retirement, despawn and map cleanup must not masquerade as earned kills.

A failure occurs when an old attacker tag survives respawn and awards the next death to the wrong person. Another is a cinematic remnant generating a second death callback after its roster actor has already settled. Bind attribution and settlement to the actor generation and unique outcome identifier.

Validate human-versus-bot, bot-versus-human, bot-versus-bot, environmental death, replacement and a late cinematic completion. Compare damage records, scoreboard totals and durable rewards independently. Preserve the existing approved reward policy rather than treating historical amounts or pair windows as new targets. No real player progression was accessed or awarded during this research.

Basis: Idempotent persisted updates can protect reward settlement. [GlobalDataStore reference](https://create.roblox.com/docs/reference/engine/classes/GlobalDataStore). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Result events after authoritative mutation](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Result%20events%20after%20authoritative%20mutation.md), [Population replacement without identity inheritance](Population%20replacement%20without%20identity%20inheritance.md), [Idempotent transactions under ambiguous retries](../../../09%20Physics%20and%20Networking/Development%20Studies/Data%20and%20services/Idempotent%20transactions%20under%20ambiguous%20retries.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)

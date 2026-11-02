---
title: "Bots use the same combat policy through an adapter"
tags: [development, engineering, npc-ai ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Bots use the same combat policy through an adapter

## SMASH production guidance

A bot should express intent through a server-side adapter to the normal combat policy, rather than maintain a second implementation of damage and cooldowns. The adapter translates AI decisions into the same conceptual commands a player can perform while supplying a legitimate actor record instead of fabricating a Player object. Shared policy keeps future balance corrections from diverging between humans and bots.

Keep unsupported actions explicit. The historical SMASH note excludes bot initiation of some cinematic ultimates and sustained flight, and skips grapples without a validated ledge. Those limitations should remain visible until separately authorized and tested. A generic bot action loop must not force every hero through an unsafe fallback merely to claim complete roster support.

A failure occurs when a bot bypasses cooldown checks because its caller is trusted server code. Trusted origin does not make an action legal in the current state. Another is a bot-only hit helper adding knockdown to a non-G move. Source-slot classification and control-effect permission belong in the shared resolver.

Validate equivalent human and bot commands against the same policy fixtures: cooldown rejection, protected target, held release, cancelled action and illegal control effect. Then inspect selected engine scenarios through the actual adapter. Compare outcomes rather than demanding identical personalities or aim. No adapter changes or live bot actions were executed during this research.

Basis: Modules support a shared policy with separate callers. [ModuleScript reference](https://create.roblox.com/docs/reference/engine/classes/ModuleScript). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [NPC AI](INDEX.md), [Typed records for actors moves and outcomes](../../../08%20Scripting%20and%20APIs/Development%20Studies/Luau%20architecture/Typed%20records%20for%20actors%20moves%20and%20outcomes.md), [Timed parries from visible cues and imperfect reactions](Timed%20parries%20from%20visible%20cues%20and%20imperfect%20reactions.md), [Bot damage attribution and reward eligibility](Bot%20damage%20attribution%20and%20reward%20eligibility.md), [Arena AI](../../SMASH%20Systems/Arena%20AI.md)

<!-- development:bridge -->
## Cross-discipline consequence

[Control denial audit for regular attacks](../Combat%20design/Control%20denial%20audit%20for%20regular%20attacks.md) — Bots must obey the same control-effect policy as human actors.
<!-- /development:bridge -->

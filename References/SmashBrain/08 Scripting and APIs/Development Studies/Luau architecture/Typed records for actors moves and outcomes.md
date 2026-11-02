---
title: "Typed records for actors moves and outcomes"
tags: [development, engineering, luau-architecture ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Typed records for actors moves and outcomes

## SMASH production guidance

A roster with players, filler bots and cinematic victims cannot safely treat every participant as a Player. Define actor records around stable identity, current rig generation, team context and combat permissions. Keep the optional account identity explicit so reward code cannot accidentally give a bot an economy profile or treat a retired cinematic rig as a roster member.

Use distinct records for requested intent, validated command and resolved outcome. An input may carry an aim direction; a validated command carries the server's chosen move definition; an outcome carries the damage actually applied. The shapes communicate trust transitions and stop an innocent helper from accepting a raw remote table where a validated command was expected. Type annotations should expose missing cases, especially death, cancellation and actors without Humanoids.

A dangerous workaround is spreading `any` across the boundary after one awkward hero breaks the shared type. Instead, identify the real variant: held release, grapple, projectile or cinematic command, and make its required fields explicit. Keep version-specific hero adapters separate from the common record.

Validation should construct representative records for a human, bot, replaced bot and missing rig, then deliberately omit or mistype fields. Run static checking and exercise the runtime guards separately: a type checker cannot make a hostile network payload trustworthy. The useful success condition is a clear rejection at the boundary, not a later nil error in a hit effect.

Basis: Luau supports refinements through control-flow checks. [Luau type refinements](https://luau.org/types/type-refinements/). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Luau architecture](INDEX.md), [Module contracts that isolate combat policy](Module%20contracts%20that%20isolate%20combat%20policy.md), [State machines for legal combat transitions](State%20machines%20for%20legal%20combat%20transitions.md), [Versioned schemas for shared payloads](Versioned%20schemas%20for%20shared%20payloads.md), [Arena AI](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Arena%20AI.md)

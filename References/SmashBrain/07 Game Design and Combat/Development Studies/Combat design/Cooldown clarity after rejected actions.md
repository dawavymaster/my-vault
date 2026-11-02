---
title: "Cooldown clarity after rejected actions"
tags: [development, product, combat-design ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cooldown clarity after rejected actions

A cooldown communicates both availability and the cost of a previous action. Decide what happens when activation is requested but rejected because the target vanished, the player entered another state, or the move was unavailable. The answer must come from current game rules, not from whichever client animation happened to start first.

For SMASH, inspect the current cooldown source before quoting historical duration increases. In a proposed audit, separate requested activation, accepted activation and completed effect. The HUD should reflect the same decision the authoritative system uses. A grayed card should explain whether the action is cooling down, lacks a valid target or is blocked by the current phase.

Failure cases include losing a cooldown without any understandable action, seeing a card become ready before the server accepts it, or resetting a G meter merely because its cinematic failed to start. Repeated button presses can make inconsistent states much easier to reproduce.

Validate interruptions before acceptance, immediately afterward and during effect playback. Include death, disconnect, map transition and a target moving behind cover. Record whether resources were consumed and whether that result matches the intended commitment rule. Present any discrepancy as a concrete state problem. Avoid repairing it by shortening cooldowns globally, which would change pacing without resolving the trust issue.

Research basis: [Roblox — Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) — server validation is required for consequential client requests; [Roblox — UI and UX design](https://create.roblox.com/docs/production/game-design/ui-ux-design) — information hierarchy should support the current player decision. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Related: [Combat design index](INDEX.md), [Input buffering and unintended commitments](Input%20buffering%20and%20unintended%20commitments.md), [G initiation and victim participation](G%20initiation%20and%20victim%20participation.md), [Confirmed hits versus predicted contact](Confirmed%20hits%20versus%20predicted%20contact.md)

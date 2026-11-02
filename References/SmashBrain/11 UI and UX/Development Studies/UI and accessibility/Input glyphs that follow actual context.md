---
title: "Input glyphs that follow actual context"
tags: [development, product, ui-and-accessibility ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Input glyphs that follow actual context

A control hint is useful only if it describes the input the player can use now. Hardware presence, preferred input and current gameplay context are related but different. A laptop may have touch, keyboard and controller available together; a menu or cinematic may temporarily change which actions are meaningful.

For SMASH, use action names as the stable concept and show the appropriate binding beside them. Preserve approved controls, including Q movement and the absence of RMB abilities. A research specification should identify hints that belong to the lobby, combat, spectating or a temporary interaction, then state when each is hidden or updated.

Failure cases include keyboard letters persisting after a controller takes over, a touch prompt remaining after its button disappears, or an old hero's move label surviving a selection change. A hint can also be technically correct but dangerous if it encourages an action while a blocking overlay owns the input.

Validate a context sequence rather than isolated screenshots: join, select a hero, ready, enter combat, trigger G, return and switch devices. Ask a reviewer to name the available action from each hint. Compare the displayed binding with the actual accepted action in a future runtime test. Do not adopt a newly documented beta control-label feature automatically; capability availability and migration suitability require separate verification.

Research basis: [Roblox — Input Action System](https://create.roblox.com/docs/input/input-action-system) — input contexts can be prioritized, enabled and disabled; [Roblox — Gamepad input](https://create.roblox.com/docs/input/gamepad) — gamepad support includes input detection and controller emulation. Source scope is the stated principle or capability; SMASH decisions and test scenarios above are original proposals, not tested implementation.

Local foundation: [Responsive HUD and input continuity](../../../14%20Studio%20Production/Knowledge/Concepts/Responsive%20HUD%20and%20input%20continuity.md) — connects displayed controls to active context.

Related: [UI and accessibility index](INDEX.md), [Touch intent and simultaneous actions](Touch%20intent%20and%20simultaneous%20actions.md), [Gamepad focus across nested panels](Gamepad%20focus%20across%20nested%20panels.md), [Loading and stale data as explicit states](Loading%20and%20stale%20data%20as%20explicit%20states.md)

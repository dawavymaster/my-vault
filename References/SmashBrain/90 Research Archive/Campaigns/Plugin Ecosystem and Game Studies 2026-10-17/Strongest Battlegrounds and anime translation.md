---
title: "Strongest Battlegrounds and anime translation"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Strongest Battlegrounds and anime translation

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Historical reference

[Cat Spot — All Garou's moves in The Strongest Battlegrounds VS Anime](https://www.youtube.com/watch?v=h82b_Y5NOsw), uploaded 2023-06-07, metadata duration 157 seconds. Twelve overview frames and 18 samples at 0.4-second intervals from 5.0–11.8 seconds were inspected. The edit alternates Roblox demonstrations, title cards and anime excerpts. It is useful for adaptation study, but it is neither current-version documentation nor a developer breakdown.

![Overview](Media/tsb-garou-sheet.jpg)
![Flowing-water interval](Media/tsb-water-sheet.jpg)

## Observations

At 5.0–5.8 seconds, a cyan trail and pale impact accents connect a close attack with forward travel. By 6.2–7.0 the target is separated from the attacker, and much of the bright effect is gone. A camera cut occurs between the elevated perspective and the later side-facing demonstration around 7.8 seconds; these samples must not be treated as a continuous measured path.

At 8.6 seconds the attacker is low beside the target. Through 9.0–10.6 cyan-white accents remain concentrated near the combatants while small ground fragments trace a direction across the tiled floor. At 11.0–11.8 the target is displaced to the left and the scene becomes clearer. In the overview, large dust/debris treatments appear in later attacks. The anime samples emphasize broad cyan arcs and changes of shot scale, but the footage does not establish a one-to-one frame match with the game.

## Original R6 translation lesson

Transfer the action's identifying relationship: where force starts, where the attacker commits, what direction the defender's silhouette implies and what shape the energy follows. Do not transfer every realistic joint angle into a rigid block rig. A block arm can convey a sweeping martial action through coordinated shoulder rotation, torso counter-rotation, root orientation and staggered timing. Adding rapid random rotations to compensate for missing elbow motion usually destroys the readable line of action.

Make a three-view pose test for a new strike: side, front-oblique and gameplay camera. A pose that looks powerful in profile can collapse into overlapping blocks from the actual play view. Preserve negative space where it communicates the striking limb, and use intentional overlap only where the owner standard calls for it. Establish the support foot first; then place the root and torso so the strike looks supported rather than suspended above the floor.

A proposed Forge adaptation of the cyan accent uses a thin directional core and a softer secondary envelope. The core communicates the path; the envelope communicates energy and speed. Both should originate from a meaningful attachment or contact point. Small textured dust particles can express travel without copying every physical ground fragment. This is an approved non-mesh reconstruction idea, not an assertion about the reference's implementation.

The reference's knockdowns and displacements are visual observations, not recommendations to change SMASH's ordinary move rules. Preserve the G-only control-denial constraint and existing locomotion. For a cinematic-only sequence, explicitly define who owns presentation motion and how it returns to gameplay; do not let a stylized root translation silently become combat movement.

Related: [JJS comparison](Jujutsu%20Shenanigans%20punch%20and%20camera%20study.md) · [Eclipse diagnostic workflow](Eclipse%20community%20troubleshooting.md).

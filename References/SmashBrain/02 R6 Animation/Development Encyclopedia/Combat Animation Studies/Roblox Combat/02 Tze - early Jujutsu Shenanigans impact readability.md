---
title: "Tze: early Jujutsu Shenanigans impact readability"
date: 2026-10-17
tags: [animation, r6, combat, visual-study, sampled-reference]
status: sampled-visual-study
implementation: false
---

# Tze: early Jujutsu Shenanigans impact readability

## Source and evidence boundary

[Tze — jujutsu shenanigan clips](https://www.youtube.com/watch?v=TTN-C_7ErSY), published 2024-01-19, describes an unreleased game: early footage, not current Jujutsu Shenanigans. The existing 720p60 vault video was reused. Review: overview and 200 ms samples at 0.2–3.0 and 26.6–29.4 seconds, including non-combat frames before the latter exchange. No continuous playback or audio review.

[Existing local reference](../../../../90%20Research%20Archive/Campaigns/Deep%20Archive/Media/Tutorials/TTN-C_7ErSY.mp4)

[Opening samples](Frames/TTN-C_7ErSY/opening-exchange.jpg) · [Close exchange samples](Frames/TTN-C_7ErSY/close-exchange.jpg)

## Observed contrast between body staging and effects

In the opening room, two dark-clothed figures face each other. The near figure changes torso direction, arm height, and lean across 0.2–1.6 seconds. A black-and-white slash appears near the lower body at 1.8. The view changes by 2.0, so a complete recovery cannot be inferred.

In the later overhead room view, cyan light appears around the near actor's arm region at 28.2–28.4. A bright white/cyan square-like impact obscures much of the body at 28.6. Floor fragments and displaced character parts occupy later samples. By 29.4, two figures are again visible amid the damaged environment. The preceding green minigame screen is unrelated to these combat observations.

![Opening exchange sampled every 200 ms](Frames/TTN-C_7ErSY/opening-exchange.jpg)

These samples do not establish the number of punches, contact accuracy, input timing, collision behavior, or a continuous support-foot path.

## Production inference: distinguish preparation from confirmation

The new production lesson is to assign different jobs to body motion and impact graphics. A player should receive an attack direction before the strongest flash. Otherwise the visual system asks the burst to communicate preparation, contact, power, and outcome at the same instant. That may produce a bright image while making the actual move difficult to read.

For an R6 punch, draft a preparation silhouette that exposes the attacking side. This can involve torso orientation, opposing arm placement, and unequal leg angles within the actual rig. The goal is a specific threat line, not generic busyness. A useful preparation can be short; length alone does not guarantee clarity. Check whether a player at the normal camera distance can distinguish it from the preceding recovery.

Treat impact as confirmation of a spatial event. Define a contact plane or region in the rehearsal, then make the visual accent describe that location. A burst centered on the root may be convenient but can imply a body collision when the motion is meant to be a hand strike. If the hand and target overlap badly, fix the pose or spacing before expanding the burst.

After the accent, leave enough visible body information to understand what happened. The proposed production check is to inspect the first unobscured frame after the burst and ask whether the actor has a coherent follow-through. A particle lifetime should not become the accidental duration of an unreadable pose. This is a design check, not a measured timing rule extracted from the clip.

## A three-pass R6 repair experiment

Pass one contains only the actor, neutral lighting, and a marked floor. Author the punch with a clear start, reach, and return. Record the intended torso turn and whether each leg is supporting, stepping, or merely changing pose. Do not let both legs shuffle because an AI generated independent alternating sine waves. If the actor is stationary, the root contract must explain any body translation that changes reach.

Pass two adds a simple target marker and a small contact accent. Render the exact same motion. The accent should make the event easier to locate without changing its apparent direction. Compare the silhouette before the accent and after it clears. If these do not belong to the same motion, the effect is masking a discontinuity.

Pass three introduces the intended cosmetic density. Perform an ablation comparison by switching off one layer at a time: contact flash, trail, debris, camera shake, then all VFX. Record which layer contributes useful information and which only increases screen coverage. A beautiful debris pattern is not evidence that the underlying footwork has improved.

This experiment is proposed. No animation asset, effect system, or live SMASH Universe implementation was changed during this study. The early source clip supplies visual questions; it does not supply engine parameters that can be copied into a production script.

## Ground destruction is a separate system

A cracked floor may communicate force, but it cannot establish how an attacker remained balanced. Debris can hide the exact area needed to judge the support foot. Keep animation review and environmental-effect review separate, then reunite them in the final shot.

For SMASH Universe, do not treat the source's displaced opponent or destruction as a permission to add ordinary-attack control denial. Only G may stun, knock down, anchor, drag, freeze input, or otherwise deny the opponent's control. A proposed environmental accent should also avoid silently changing navigation or collision unless that behavior is part of the authorized gameplay design.

The technical implementation of the source is unknown. Its bright accent does not prove whether it used a mesh, a particle, a beam, a GUI, or a combination. Recreating the visual purpose with non-mesh components is a separate design proposal and must be labeled that way.

## Claude production brief and acceptance

Read the reference-first workflow, this study, and the support/contact notes before generating motion. Return a short statement of what is visible, what is inferred, and what remains unknown. Build the effects-off action first. Request critique on the contact region, body direction, and return stance rather than asking whether the clip looks impressive.

Reject random root oscillation, automatic full-body resets at impact, and a trail that suggests a path the limb never follows. Reject a “perfect foot plant” claim based on a moving camera or an obscured sole. For each correction, identify whether it changed the authored pose, interpolation, exported representation, or runtime owner. A source reference becomes useful when it drives a falsifiable decision; saving it alone does not train a reliable animation process.

## Related

- [01 Janxt - staged counters and a rigid-limb kick.md](01%20Janxt%20-%20staged%20counters%20and%20a%20rigid-limb%20kick.md)
- [03 Heroes Battlegrounds - approach rotation and recovery.md](03%20Heroes%20Battlegrounds%20-%20approach%20rotation%20and%20recovery.md)
- [Per-joint combat blend matrix](../../Animation%20Research/04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Procedural motion ownership](../../Animation%20Research/02%20Compose%20procedural%20motion%20without%20accumulating%20stale%20poses.md)
- [Separate animation owners](../../../R6%20Production/Mechanics/03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md)
- [Rigid R6 silhouettes](../../../R6%20Production/Mechanics/01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md)
- [Reference-first acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

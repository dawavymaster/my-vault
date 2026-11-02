---
title: "05 Jin Mori - kick silhouettes and intentional exposure"
tags: [research, combat-animation, r6, visual-study]
date: 2026-10-17
evidence: sampled-frames-inspected
continuous_review: false
audio_review: false
implementation_tested: false
---

# 05 Jin Mori - kick silhouettes and intentional exposure

[Original source](https://www.youtube.com/watch?v=FSGa1pQWX44) · [Local reference video](../../../../90%20Research%20Archive/Campaigns/Roblox%20Development%20Encyclopedia%202026-10-17/Media/FSGa1pQWX44/reference.mp4) · [Combat study index](../INDEX.md)

## Observed evidence and bounded judgment

The targeted 149–154 s samples show raised, opposing leg lines, then cut to spectator reactions before returning to a sustained kick-contact composition. In the returned shot, the fighters' torsos lean away from the meeting feet, their arms spread into distinct silhouettes, and their leg lines lower across the later samples. The jacket tied around Mori's waist forms a broad trailing shape. Several sampled images remain similar for appreciable intervals; this is not a dense measurement of the original drawing exposures.

My judgment: the contact silhouette is unusually easy to recognize, but the reaction inserts interrupt motion analysis. It is useful for pose design and dramatic emphasis, less useful for extracting an uninterrupted playable kick. The knees, feet and fingers are articulated in the source and cannot be copied literally onto a standard R6 body.

Inspected: 16 overview samples and 32 targeted samples. Seek times are requested decoder positions, not certified engine frames. No continuous playback or audio review was performed. These observations concern the selected images; they do not rate every animation in the game or series. Source-specific description is kept brief; the following lab plan is original proposed SMASH/R6 guidance, not the source creator's workflow.

[Overview sheet](../Evidence/FSGa1pQWX44-overview-sheet-00.jpg) · [Targeted sheet A](../Evidence/FSGa1pQWX44-taekwondo-sheet-00.jpg) · [Targeted sheet B](../Evidence/FSGa1pQWX44-taekwondo-sheet-01.jpg) · [Sampling receipt](../Evidence/FSGa1pQWX44-taekwondo.json)

## Original R6 exercise: preserve the idea with fewer joints

Translate the image into three readable masses: torso, support leg and attack leg. Choose one strong diagonal for the strike and a counter-diagonal for the torso. Then separate the arms so that they frame the action instead of obscuring the leg. Test the result as a flat silhouette at gameplay size. If the kicking leg merges into the torso, adjust the pose or view rather than relying on a colored trail to explain which limb is moving.

On a standard R6 character, the leg is one rigid segment. A human-style chamber with a deeply bent knee cannot be reproduced by rotating that segment alone. Instead create preparation through body turn, a modest lift, a support shift and a deliberate change of leg direction. Decide whether the action is grounded or airborne. A ground kick needs credible support; an airborne kick needs a takeoff and landing. Mixing the two without a clear transition produces floating motion.

Make a separate silhouette board for the anticipation, extension, recoil and recovery. The boards should differ enough that an observer can order them without reading labels. If all four look like variations of the same straight pose, the action lacks contrast. Avoid making every joint extreme in the contact pose; one main line of action plus quieter supporting parts is usually easier to read.

## Intentional stylization versus accidental stutter

Create two experimental timing passes: one with a short purposeful hold at the strongest shape, another with continuous interpolation through that shape. Compare them at normal playback. The goal is not to maximize smoothness automatically. A clear hold may fit an anime-inspired cutscene; a continuous transition may better support a fast cancellable gameplay action. The decision should follow the intended experience rather than a rule that all anime must run on twos or all Roblox motion must be interpolated identically.

If the result jitters, inspect whether the pose alternates back and forth across nearly adjacent keys, whether rotations cross an unwanted path, or whether two layers fight. Do not relabel that defect as 'anime stepping.' Deliberate stepping has a repeatable rhythm and a readable pose hierarchy. An export regression often produces inconsistent jumps that contradict the intended direction.

## Cloth, effects and contact accents

A standard R6 body has limited articulation, so accessories can support the silhouette, but they must not become the only readable element. Build the core kick without cloth or VFX. If a waist accessory is present, check that it follows the intended motion and does not cover the support leg during the critical transfer. A physically simulated secondary object is not automatically better than an authored one; the important question is whether it remains stable and readable in the target conditions.

For a non-mesh accent, test a narrow Trail following the attacking limb or a small particle burst at the chosen contact point. The visual technique's implementation must be documented separately: a rendered arc in an anime clip does not prove any Roblox emitter architecture. Avoid attaching a world-space impact to a moving foot after contact unless that continued movement is intentional.

Accept the study only when a wide camera reveals a plausible support history, the strongest pose reads without color, and the return does not snap. Keep reaction inserts for cinematic pacing; do not use them to avoid authoring a valid landing. This practice does not change SMASH's approved locomotion or authorize ordinary-hit knockdown.

## Continue the comparison

[Related visual study](01%20Hwoarang%20-%20kick%20support%20and%20readable%20recovery.md) · [Animation mechanics](../../Animation%20Research/INDEX.md) · [Spatial non-mesh VFX](../../../../03%20VFX/Development%20Encyclopedia/Spatial%20Non-mesh%20VFX/INDEX.md) · [Production lab](../Production%20Lab/INDEX.md)

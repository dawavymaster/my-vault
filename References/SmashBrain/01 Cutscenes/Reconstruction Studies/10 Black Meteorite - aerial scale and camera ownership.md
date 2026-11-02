---
title: "Black Meteorite: aerial scale and camera ownership"
tags: [cutscenes, r6, reconstruction, study]
date: 2026-10-26
status: sampled-study-and-original-production-guidance
implementation_tested: false
---

# Black Meteorite: aerial scale and camera ownership

## What the samples establish

[Ultik, Black Meteorite](https://www.youtube.com/watch?v=6vlxNAIRVg4) presents an Anime Showdown ability and a later raw animation view. Creator credits identify animation by the uploader, models by Benere, VFX by Snaliel and SFX by ihop. [Overview](../Study%20Frames/Session015/6vlxNAIRVg4-overview.jpg), [targeted frames](../Study%20Frames/Session015/6vlxNAIRVg4-detail.jpg), [video](../Media/Creator%20Showcases%202026-10-26/6vlxNAIRVg4.mp4).

Decoded samples from 1.5015–2.3023 seconds show the paired figures rising against the checkerboard arena. They become large by 2.569233; red energy and dark wing/sword silhouettes overlap near 2.836167–3.1031. A low view makes the figures small against the sky at 3.636967–4.170833. At 4.437767 the attacker is large and close again, followed by a red/white debris event at 5.5055. The sequence uses large changes of apparent scale. Exact cut boundaries and motion between these samples remain unreviewed.

## Separate the three motions

For a reconstruction, keep three distinct curves: the shared aerial path of the encounter, the local performance of each actor around that path, and the camera. Do not animate every visible change by moving the camera. A camera orbit cannot replace a missing jump; a character spin cannot replace a missing camera cut. First draw the shared route in a side view and a top view. Mark takeoff, highest region, change of travel direction and destination. Then define the relative spacing of attacker and receiver along it.

The R6 root should follow the intended trajectory while the torso and limbs express preparation, extension and recovery. Rotating an entire character around its center can make a tumble, but the viewer still needs a clear attacking surface and an intended target. For a sword action, the blade path and the torso turn must agree. The wing shape can reinforce direction but cannot be allowed to hide every useful body landmark. The receiver's pose should change because of a contact or constraint that the scene explains, not because the animator ran out of room.

Gravity is a design decision that must be explicit. If the sequence is an ordinary ballistic leap, specify launch velocity and gravity in project units and evaluate the resulting curve. If supernatural control suspends or redirects the actor, identify the moment when that rule becomes visible. Do not call a hand-drawn trajectory physically accurate without a model and measurements. For an authored cinematic, consistency of cause and response may matter more than strict realism; for gameplay, the approved movement and combat rules still govern the outcome.

## Match scale before surface detail

Use the surrounding blocks and ground plane as reference landmarks. In the wide phase, record the combined actor bounding region as a proportion of the active image, excluding letterboxing. In the close phase, record which limb or prop becomes the foreground anchor. Match those ratios before tuning textures, particles or small facial details. A recreation can have elaborate effects yet fail immediately because the character never becomes small enough to sell height or large enough to sell the return.

Camera distance and field of view must be solved together. A wide camera nearby magnifies near/far differences; a distant narrower camera compresses them. Use several moments and background landmarks to reject candidates. Avoid pretending that one screenshot uniquely specifies lens, camera distance and character dimensions. Keep a small candidate table: assumed vertical field of view, distance, actor scale, landmark error and the frame used for comparison. Only change one family of variables at a time so the next comparison has a clear cause.

## Effect and prop ownership

An effect that belongs to the character should be attached to a meaningful body or prop frame. A world-space wake should remain behind when the actor moves away. A contact burst should be located at the actual cinematic contact, not at the current root position after the actor has traveled. These three ownership choices are different. Confusing them produces drifting impacts, ribbons that chase the hand incorrectly, and explosions that appear late at the wrong place.

The proposed SMASH translation uses physical meshes for the signature sword or other genuine prop where permitted, and nonmesh spatial layers for energy. Build a narrow directional layer, an expanding contact layer and a residual debris/dust layer with separate lifetimes. The source image does not prove its components were nonmesh. Do not rename a mesh an emitter or call a flat full-screen overlay a spatial effect. Validate the proposed effect from side, rear and wider camera views.

## A concrete reconstruction gate

Before any final polish, require a silent greybox preview with both actors, the ground and three camera states: grounded setup, distant aerial scale, and close return. A reviewer must be able to answer where the characters went and which actor controls the encounter. Next add the sword/prop and recheck silhouettes. Finally add effects, watching whether the scale transitions survive the brightness. Keep a diagnostic wide camera available even when the final edit uses close shots.

For Claude, request the route diagram, relative-actor table, camera candidates and explicit action markers alongside the preview. Ask it to name two mismatches and fix the largest one rather than asserting a perfect match. This note is a sampled study and an untested production plan. Related: [Sukuna scale study](02%20Sukuna%20raid%20intro%20-%20scale%20and%20reaction.md), [data and timestamps](14%20Decoded%20timestamps%20and%20reconstruction%20data.md), [nonmesh effect phases](03%20Frigid%20Rush%20-%20contact%20and%20effect%20phases.md).

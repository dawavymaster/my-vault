---
title: 120 Outlined fire sword - shape hierarchy before particle density
date: 2026-10-26
tags: [cutscenes, R6, VFX, nonmesh, anime, fire]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 120 Outlined fire sword - shape hierarchy before particle density

## Evidence and visible design

[Tze — Hinokami Kagura Showcase, Roblox Studio](https://www.youtube.com/watch?v=qbq0Iw76JhE) is a short creator showcase. The description says this project is now an animation and effect showcase rather than a developing game, and limits the forms to those introduced in the anime adaptation. This is not evidence of every manga form, nor permission to reuse source assets. The video was downloaded and inspected through 24 overview images, 24 detail images across 0–6.5 seconds and two strips of 30 consecutive decoded images. No audio, continuous playback, source scene or effect hierarchy was inspected.

The environment is deliberately plain: a green studded floor, blue sky, gray structural beams and a regular gameplay interface. Against that low-detail background, the effect has a clear hierarchy. A pale yellow core sits inside orange and red fire contours. Dark outlines separate the large curved silhouette from its bright interior. Smaller curved fragments persist after the main shape has passed. The fragments are not simply miniature copies of a circular glow: their irregular curled shapes retain the drawn-fire vocabulary.

The strip beginning at 0.7 seconds is already inside an upright crescent. Between the first and following samples, several nested arcs enclose the actor, then appear smaller as the actor and camera relationship changes. The actor rises above the floor and a visible shadow remains below. The later detail samples show another overhead arc around 3.11 seconds and then dispersed pale-yellow fragments around 3.4 seconds, followed by red residual fragments. Those samples identify shape phases; they do not establish the first attack frame or an exact physical jump trajectory.

The strip beginning at 5 seconds contains a broad, flatter crescent around the actor. A bright streak reaches rightward during its early images; by roughly 5.067 the large streak has receded while the outlined curved body of the effect remains. Pale fragments, small star-like points and the main crescent occupy different regions. Across 5.2–5.483, the crescent continues to change orientation and extent around the performer. A literal frame-by-frame accounting is available in [decoded samples](../Records/dense031.json). Sixty delivered images do not prove sixty authored poses, and the visible result does not reveal whether the creator used meshes, beams or another technique.

## Original nonmesh reconstruction plan

Begin with three grayscale drawings: the dominant crescent, its negative space around the fighter, and the fragment envelope. Each drawing should communicate sweep direction without bloom. Translate those drawings into an experiment using spatially arranged Beam or Trail elements and textured ParticleEmitters. This is a proposed implementation, not a reverse-engineered claim about Tze's scene. Choose the smallest number of independently moving layers that can preserve the silhouette from the intended camera.

Separate a weapon-following phase from a released residue phase. A leading arc may follow a declared weapon or root coordinate frame while fragments born along the path remain in world space. If every remnant remains attached to the actor, a completed slash can drag its smoke and sparks backward during recovery. If every element is released immediately, the main curve may lose its relationship to the weapon. Specify the handoff time and coordinate space for each layer before authoring curves. See [123 Effect motion ownership - attachment space and lifetime contracts](123%20Effect%20motion%20ownership%20-%20attachment%20space%20and%20lifetime%20contracts.md) for the relevant engine distinctions.

Use the twelve principles as effect decisions as well as body decisions. Anticipation establishes the blade route; staging preserves a hole around the face or torso; arcs organize the dominant curve. Timing separates the brief leading streak from the longer readable crescent and residue. Exaggeration changes silhouette and contrast before adding particle count. Follow-through belongs to trailing shapes. Slow-in and slow-out can describe expansion and dissipation without softening the strike. Secondary action belongs to small fragments. Squash and stretch becomes variation in the effect silhouette while the R6 body remains rigid. Pose-to-pose defines preparation, dominant slash and recovery; straight-ahead exploration can discover fragment patterns. Solid drawing becomes consistent spatial placement. Appeal comes from a coherent, recognizable fire language.

## Acceptance exercise and compact prompt

Deliver four views: neutral body-only action, the main arc alone, the complete effect without bloom, and the intended final camera. Also inspect the arc from a side witness camera. A thin sheet can be an intentional cinematic device, but it must not disappear unexpectedly in a camera that the scene actually uses. Record the weakest view instead of claiming universal three-dimensional volume.

For a rigid-R6 slash, preserve whole-arm construction and authored support. The camera must not conceal a sliding planted foot or an impossible root reversal. Compare a restrained and exaggerated version using the same event times; choose the stronger readable silhouette, not the larger emitter count. No gameplay timing, hit detection or damage is implied by this exercise.

Prompt: “Retrieve study120 and study123. Design an outlined fire slash with one dominant curve, explicit negative space and a separate residue phase. Declare attachment space and lifetime per layer. Prove the body-only rigid-R6 action first, then evaluate the arc without bloom and from two cameras. Do not claim the reference uses a particular effect class. Report actual tested results separately from proposals.”

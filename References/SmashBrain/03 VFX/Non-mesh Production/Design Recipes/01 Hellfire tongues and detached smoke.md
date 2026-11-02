---
title: Hellfire tongues and detached smoke
date: 2026-10-16
tags: [vfx, non-mesh, fire, smoke, ghost-rider, production-recipe]
status: original-prototype-specification
implementation: false
---

# Hellfire tongues and detached smoke

## Source boundary and intended result

Sheila Stipnieks' own fire breakdown identifies separate emitters, fire/smoke textures and alpha erosion. She also reports noticing an ember-texture problem in video. This supports reviewing moving components separately; it does not establish a Roblox implementation or a mesh-free whole scene. Only the page text was reviewed here. [Creator's breakdown](https://sheilastipnieks.artstation.com/projects/D5oPoA).

This original prototype develops Ghost Rider's documented warm hellfire identity into fire that remains attached at its source while smoke and embers leave it. It changes no move, damage or control behavior. The visible effect uses particles and optional beams, with no newly imported visible custom mesh. Transparent primitive carriers position the emitters; the existing character or chain is not replaced. The local hero note's color is an identity cue, not a requirement to make every layer the same orange. Older hook/knockdown prose does not override the current G-only rule.

## Layer plan

| Layer and job | Carrier and space | Orientation and phase |
| --- | --- | --- |
| Hot source seam: locate ignition | Several small attachments near the actual emitting surface; source-relative | Restrained camera-facing glow, active only while that source is burning. |
| Flame tongues: communicate rising energy | Small source-relative carriers arranged around the source | Authored upward texture motion; compare camera-facing and velocity-relative particles during the lift. |
| Detached flame fragments: connect source to aftermath | Birth at source, then world-space travel | Directional particles that depart along the established flow and fade before resembling solid debris. |
| Smoke: communicate cooling and mass | Separate births above or behind the flame; world-space | Soft puffs with modest variation, growing after emission rather than scaling the whole assembly. |
| Embers: reveal departure and scale | Sparse source births, world-space | Small velocity-oriented accents; survive beyond the brightest flame without becoming the main read. |

## Shape and phase construction

Begin with one original tongue texture whose base is broad enough to join its source and whose upper contour splits asymmetrically. Avoid evenly spaced triangular spikes. Design a short atlas in which the tongue rises, narrows, separates and disappears. Its silhouette must evolve coherently; a different random flame drawing in every cell will flicker. Keep the hot source compact, allowing darker or less luminous outer regions to explain shape against bright backgrounds.

Use a separate smoke atlas with a different motion story: a compact birth, a recognizable curl, expansion and broken disappearance. Do not recolor the flame atlas gray and assume it is smoke. Give smoke more rounded internal masses and slower apparent deformation. This is a proposed stylistic distinction to evaluate, not a physical combustion simulation. Start the smoke low enough to connect to the flame, but do not let its dense center conceal the face or the chain's action.

During ignition, expose the source before the full plume. During sustained burning, vary small departures while maintaining the dominant upward or trailing flow. During release or a dash, let the source move and leave selected fragments behind. During extinction, stop new hot births first, then allow existing smoke and embers to finish their intended paths. Roblox distinguishes source-locked particles from particles that inherit motion; choose this behavior explicitly instead of making every layer stick to the character. [ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter).

## How AI should author and compare it

Ask the authoring agent for an editable layer graph and named envelopes: source intensity, tongue birth rate, upward travel, smoke opacity and ember persistence. Texture generation must produce original assets or use separately verified licensed material; a reference page is not an asset license. An AI-generated atlas is a candidate, not evidence of temporal coherence. Inspect its cell order, empty edge padding, alpha and changing silhouette, then inspect the assembled moving effect at normal speed.

Make matched comparisons with smoke disabled, embers disabled and the source stationary. If the fire becomes convincing only under camera shake, the construction is unresolved. Move the source sideways and stop abruptly: smoke should not snap back to it. Turn the camera through the plume and check for obvious stacked cards, hard rectangular borders or a glowing orange blob.

## Failure, reduced tier and construction prompt

Reject a floating flame base, smoke that rotates conspicuously with the camera, repeated stamped tongues, or embers larger than the source. For a reduced tier, retain the ignition cue and main tongue motion, reduce smoke coverage and remove secondary ember families. Do not retain all the glitter while eliminating the fire's body. Performance remains unmeasured until tested in the target scene.

Claude prompt: “Build this hellfire as spatially placed non-mesh layers with separate source, flame and cooling behavior. Supply original editable texture/envelope sources. Show source-relative versus detached motion in a side-moving test, bright and dark backgrounds, and normal-speed ignition/extinction. Preserve Ghost Rider's identity and approved mechanics. Report exactly which layers fail and which runtime checks were not run.”

Related: [Recipe index](INDEX.md), [Aura charge](02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md), [Impact and dust](06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md), [Ghost Rider](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Ghost%20Rider.md).

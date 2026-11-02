---
title: Fire ice smoke and impacts as distinct materials
date: 2026-10-14
tags: [smash, research, vfx, fire, ice, impacts]
review_scope: Tutorial subjects and public durations verified. The effect designs below are original exercises, not observed results from unplayed videos.
---

Related: [VFX modeling and map curriculum](VFX%20modeling%20and%20map%20curriculum%20INDEX.md)

Changing an effect from orange to blue does not automatically turn fire into ice. Material identity comes from shape, motion and persistence. Fire can stretch, curl and shed rising fragments. Ice can grow along a structured direction, hold a hard boundary and break into discrete pieces. Dust can expand rapidly, lose contrast and settle. These are proposed visual vocabularies for SMASH; a stylized power can bend physical expectations while remaining internally consistent.

The archive includes focused viewing candidates for [fire breath](https://www.youtube.com/watch?v=cZRp8Jr1xx0), [stylized fire](https://www.youtube.com/watch?v=XQlFokCzU6M), [ice attacks](https://www.youtube.com/watch?v=gfOaGvNQ28U), [smoke](https://www.youtube.com/watch?v=dPJQuD93-Ks) and [cartoon explosions](https://www.youtube.com/watch?v=hlGZsUkAmsc). Their value is the opportunity to compare construction choices for different materials. Their actual motion still requires viewing; no ranking of their finished visual quality is asserted here.

## Give an impact a readable order

Design a proposed ground impact as contact, displacement and aftermath. Contact is the shortest and most concentrated event. Displacement communicates direction and force. Aftermath indicates what material was disturbed. If smoke begins before the contact cue, the strike can feel muffled. If debris travels in every direction with equal speed, the force loses direction. If all layers disappear together, the result feels switched off rather than exhausted.

For a gritty Kahndaq hit, the strongest readable layer could be a low expanding dust front with a few darker grains close to the impact. A small bright accent can mark the strike without making the ground look molten. Sand should not emit a permanent orange glow simply because a generic explosion preset contains one. Let the hero’s energy and the environment’s response remain visually separable.

A clean Metropolis pavement strike might show a more defined contact mark and fewer loose particles. A Gotham alley impact could catch moisture and backlight without turning every surface into a mirror. These are map-specific art proposals. They should be tested against the existing material palette rather than applied as universal presets.

## Build fire around flow

For sustained fire, establish the source direction and the larger stream before adding turbulent detail. The base should feel connected to the emitting hand, mouth or device. Variation should travel along the effect rather than flicker identically everywhere. A core, broken outer silhouette and sparse embers can carry different frequencies of motion. Too much independent random movement destroys the impression of a coherent stream.

The ending deserves its own design. When emission stops, previously emitted material can continue briefly while the source goes dark. That difference communicates flow and avoids the appearance of a rigid glowing object toggled off. The exact behavior depends on the chosen Roblox objects and their lifetime settings; it should be authored deliberately, not assumed from parenting.

## Build ice around structure

For ice, choose a growth direction and a limited family of facets. Large primary forms should establish the attack footprint. Small shards belong at breakage or at the leading edge, not uniformly across the entire volume. Surface highlights should reinforce angular form. An indiscriminate glow can flatten the geometry and make it look like a blue energy cloud.

A future implementation should distinguish decorative shards from collision-bearing ice. A single large solid visual may need a simple collision proxy, while scattered fragments can remain cosmetic. Do not let physics debris create unintended obstacles or damage merely because it is present in a cinematic. Persistent ice must also have a clear removal state so players understand when a route is open again.

## Control the aftermath

Smoke and dust should usually become less demanding as the action continues. Reduce contrast, size growth or visible density according to the intended material. Avoid keeping opaque particles at head height after a fast attack has already returned control. In multiplayer, several modest effects can overlap into a wall even when each looks restrained alone.

Test four views: one effect, two effects crossing, a close camera and the normal combat camera. Include the low-end graphics setting because particle appearance can differ by quality level. [Roblox particle guidance](https://create.roblox.com/docs/effects/particle-emitters)

For the study exercise, create three storyboard strips of the same punch hitting sand, stone and a shield. Keep the punch and camera identical. Change only the response material. If each strip remains recognizable in grayscale, the visual vocabulary is doing useful work. Then remove half the secondary detail. Retain only layers that improve the perception of contact, direction or material.

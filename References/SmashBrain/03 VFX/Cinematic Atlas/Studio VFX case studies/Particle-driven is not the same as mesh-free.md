---
title: "Particle-driven is not the same as mesh-free"
tags: [research, vfx, cinematography, ai, source-study]
date: 2026-10-16
evidence: source-text-and-original-guidance
implementation_tested: false
---

# Particle-driven is not the same as mesh-free

## Source-backed distinction

Housemarque's Returnal breakdown describes particle data driving tentacles that are rendered as cylindrical geometry. It also describes particle-oriented data used for volumetric effects and trails. The later Saros article combines authored data and runtime systems for surfaces, fog and sparks. These are examples of simulation data and visible representation being different decisions. The term particle therefore does not establish that an effect is mesh-free. The exact proprietary systems described by those studios are not established Roblox capabilities.

## An original classification for authoring briefs

Record four separate fields for each proposed effect: what data changes, what is drawn, where the motion is computed and what reaches the game. A curve may be the authoring data, an image sequence the export, a particle sprite the runtime representation and a normalized age value the playback driver. Calling the whole chain a Blender effect or an AI effect obscures the choices that determine editability and integration.

For the user's non-mesh research, define the intended boundary explicitly. A practical brief might exclude imported three-dimensional mesh assets while allowing image textures and the target engine's native visual primitives. Another brief might require a purely screen-space presentation. These are different constraints. Avoid promising literal absence of internal rendering geometry merely because the author did not model a mesh; that is not what the visible workflow demonstrates.

Choose a representation from the information the effect needs to convey. A moving endpoint relationship suggests a different prototype from a drifting cloud, an attached aura or a detailed creature silhouette. If the effect must remain recognizable from many angles, a flat image deserves an alternate-camera test early. If the effect exists only in one planned cinematic composition, a view-dependent approximation may be a deliberate option, but it must be labeled and checked at transitions.

## The AI handoff

Ask the model to output a representation manifest before it writes a large construction script. Include editable inputs, generated outputs, intended playback, unsupported assumptions and the smallest useful preview. Require a dependency list that distinguishes an installed tool from a hypothetical feature. A generated movie does not provide transparent textures, native attachments or a cleanup contract merely because it depicts a convincing spell.

A useful review catches category changes. If a mesh-free request produces imported ribbon geometry, the visual may be attractive but the implementation missed the constraint. If a sprite request produces an opaque background, the artifact is not yet a usable effect texture. If a source description says simulation but the delivered file is a still image, the output may remain useful as a concept while its evidence level changes.

## Verification and limits

The non-mesh lab in this campaign actually generates analytic RGBA frames and an atlas offline. Its alpha, frame layout and repeatability checks are evidence about those files. They do not establish correct playback, blending, memory use or visibility in Roblox. The earlier Blender ribbon lab is a contrasting geometry experiment. Keeping both is useful because they reveal different tradeoffs without pretending that one pipeline solves every effect.

Before choosing a final implementation, compare the same intended action in the smallest viable representations. Retain the camera, timing and scale assumptions. Record which failure changed: depth readability, edge quality, editing effort or integration complexity. A representation decision should be supported by that evidence, not by a label such as AAA or by a high file size. This note changes research vocabulary and review criteria only; it does not modify the live game.

## Sources and evidence

- [Returnal developer breakdown](https://housemarque.com/news/2021/9/15/returnal-vfx-breakdown)
- [Saros developer breakdown](https://blog.playstation.com/2026/06/17/the-vfx-tech-behind-saros-from-ngp-to-graphite/)

## Connections

- [INDEX](../../../02%20R6%20Animation/Cinematic%20Atlas/Procedural%20motion%20lab/INDEX.md)
- [INDEX](../Non-mesh%20VFX%20lab/INDEX.md)
- [Procedural simulation is an authoring source not a Roblox export](../../../13%20Tools%20and%20Plugins/Cinematic%20Atlas/Authoring%20tools/Procedural%20simulation%20is%20an%20authoring%20source%20not%20a%20Roblox%20export.md)
- [Case-study index](INDEX.md)

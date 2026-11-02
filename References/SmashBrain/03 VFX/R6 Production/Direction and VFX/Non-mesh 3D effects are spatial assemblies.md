---
title: Non-mesh 3D effects are spatial assemblies
date: 2026-10-17
tags: [vfx, non-mesh, particles, beams, trails, spatial-design]
status: research-and-production-guidance
implementation: false
---

# Non-mesh 3D effects are spatial assemblies

## Resolve the terminology before choosing tools

The owner's newer preference requires serious use of non-mesh effects, overriding the old geometry-only instruction. Here, non-mesh means the visible effect need not be an imported custom mesh. A hidden primitive carrier or an existing character attachment can still position the effect. It does not mean every pixel is rendered by a volumetric simulation.

Roblox particles are 2D images emitted into the world. Beams render textured surfaces between attachments; trails record a moving attachment pair. These can be arranged in depth, but none of these facts makes an individual sprite a solid volume. The official particle guide also cautions that Sphere and Cylinder emission shapes require a BasePart parent rather than an Attachment. [Particles](https://create.roblox.com/docs/effects/particle-emitters), [beams](https://create.roblox.com/docs/effects/beams), [trails](https://create.roblox.com/docs/effects/trails).

## Design the spatial job of each layer

The following assembly patterns are original proposals to test in SMASH. Start with a description of the effect's source, direction, occupied space and end state. Then assign each layer a visual responsibility. A fist charge might have localized gathering motes, a restrained directional ribbon connecting the hand to the gathering point, a release flash and a brief residual wisp. These layers should explain charging and release. They should not all grow into the same glowing sphere.

A broad aura can use particles born throughout a suitable carrier volume, smaller moving accents near the body and a limited number of structured ribbons. Keep the silhouette of the performer readable. If the aura is attached to the character, decide which layers follow it and which should be left behind in world space. If every residue layer remains attached, the aura may look like a flat accessory. If all layers are detached, an intended continuous power field can appear to trail helplessly behind.

A directional energy strike can use a narrow primary connection, a secondary turbulent edge, a brief contact burst and departing sparks. The primary connection tells the player where the force goes. The edge gives its material character. The contact burst identifies the destination. The sparks show aftermath. If all four have equal brightness and size, the direction may disappear into clutter. Tune the hierarchy before increasing counts.

A speed effect can be built from attachment-driven trails and sparse world-space accents, with a brief burst at a meaningful change of state. Do not leave trails enabled through every idle pose, teleport or reposition. An afterimage is a separate representation choice; a trail is not automatically a complete character silhouette. Choose the representation that communicates speed at the actual camera distance rather than describing every glowing streak as an afterimage.

## Make the reusable specification concrete

For each layer, record its carrier, coordinate space, orientation mode, texture or atlas, birth trigger, lifetime behavior, color/value role, cancellation owner and reduced-quality substitute. Record whether it depends on an unuploaded image or an unavailable tool. A concept that relies on an asset still awaiting approval is not implementation-complete. VFXForge may help author the assembly, but its installed version and supported export path must be inspected before promising a button sequence or compatibility.

Prefer a small deliberate set of reusable textures when they can express the intended shape. More unique textures and larger images do not prove sophistication. Evaluate the silhouette, internal motion and transparency at the intended screen size. An effect can be technically non-mesh yet visually flat because all elements are coplanar, camera-facing and identical in scale. Conversely, a restrained assembly can feel spatial when different births, paths and occlusions establish depth.

## Claude construction prompt

“Propose a non-mesh-first assembly for this power. Name each layer's unique job and its world or attachment space. Explain which elements are 2D surfaces and how their placement creates depth. Include one camera angle where the illusion might fail. Do not replace the effect with a single oversized flat image, and do not add a custom mesh merely out of habit. If geometry is needed for a specific silhouette, justify that exception. Deliver an inspectable layer plan before calling the effect finished.”

Related: [Direction and VFX index](INDEX.md), [Camera tests](Camera%20tests%20for%20beams%20particles%20and%20trails.md), [Whole-attack timing](Animate%20the%20effect%20across%20the%20whole%20attack.md), [VFX Production Specialist](../../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md).

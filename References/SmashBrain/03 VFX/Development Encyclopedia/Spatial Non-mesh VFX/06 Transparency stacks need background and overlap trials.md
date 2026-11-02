---
title: "Transparency stacks need background and overlap trials"
date: 2026-10-17
tags: [vfx, non-mesh, transparency, lighting, research]
status: researched-proposal
implementation: false
---

# Transparency stacks need background and overlap trials

## Evidence separated by age and authority

Roblox staff's [April 2017 rendering update](https://devforum.roblox.com/t/rendering-updates-april-2017/35340/1) explained then-current per-object sorting limitations; it is historical context, not a complete description of today's renderer. The [June 2017 update](https://devforum.roblox.com/t/rendering-updates-june-2017/41276) introduced particle light influence. Current [Beam documentation](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Beam.yaml) distinguishes additive blending from environmental light influence and says LightEmission does not illuminate the environment. These sources justify separate blending, lighting, and overlap tests rather than one generic “glow” control.

I also inspected the saved `rIXyQ4RAwws/0386.000.jpg` still. It shows a selected Beam between two blocks, a broad pale band, and visible properties including Transparency 0.5 and LightEmission 0. A still cannot establish sorting behavior during motion. The procedures below are original proposed tests, not measured results.

## Name the visual role of each transparent layer

A bright core, a colored edge, a smoky residual, and a screen flash perform different jobs. Stacking them at the same intensity makes their roles compete. For a Cyclops beam, the core should establish the directed attack, the edge can carry character color, and the contact accent should identify the receiving surface. Smoke should not be necessary to locate the beam. If removing a decorative layer makes the attack easier to read, reconsider why that layer exists.

Design with three backgrounds from the start: dark, middle value, and bright. Add a patterned background after those basic checks. A predominantly additive accent may be striking on black and weak over a white wall. A dark translucent puff may provide mass over a bright floor and disappear into a shadowed corner. Those are expected design tensions, not evidence that the renderer is broken. Avoid making the entire arena darker merely to flatter one effect.

Use a restrained structural layer to support a bright energetic accent when necessary. The structural layer needs its own silhouette and decay curve. A dark outline pasted around every sprite can produce a sticker effect, so review it at ordinary gameplay scale. The goal is enough contrast to communicate shape without drawing attention to individual texture rectangles.

## Overlap changes the composition

Review one instance, two crossing instances, and a plausible maximum encounter. Transparent layers can accumulate into a large bright or dark patch even when each individual instance is tasteful. Put the overlapping effects at different depths and move the camera through their ordering. Record whether a layer abruptly appears to jump forward, whether its silhouette reverses, and whether the opponent becomes unreadable.

Treat sorting as a representation risk rather than relying on an arbitrary offset as a universal cure. Small depth offsets may help a deliberately layered planar graphic, but a camera orbit can reverse which layer should be in front. If an effect requires a stable stack, choose an arrangement whose spatial relationship remains meaningful from the required views, or reduce intersecting transparent coverage. Do not promise that a specific ZOffset value fixes every overlap problem.

Opaque arena geometry provides another test. Let the beam cross behind a wall edge, pass near a transparent window, and intersect a particle cloud. The desired behavior should be stated before reviewing. A through-wall cue may be intentional only if the game's information design permits it. It is not a free improvement to make every source visible through every obstacle.

## Lighting is a separate authored channel

If an attack needs to illuminate a nearby surface, specify an actual light contribution with an owner, range, phase, and cleanup policy. Do not assume increasing a blending property supplies that illumination. Keep this contribution subordinate to gameplay visibility and shared scene ownership. Two effects should not repeatedly overwrite a global lighting state in competing update loops.

Review the light contribution independently from the emissive-looking texture. First show only the texture. Then show only the light. Finally show both. This reveals whether the light is helping the contact feel situated or merely washing out the scene. A persistent broad light after the beam has ended can make the event feel unfinished even when all particles are gone.

For reduced settings, protect contour and timing. Remove broad background wash before removing the one small cue that locates contact. If the light cannot be afforded, ensure the texture still communicates the attack. A fallback must not imply a different range or duration. Document which layer is aesthetic enhancement and which carries essential information.

## Review sheet and Claude prompt

Create a contact sheet for each background and overlap case, but also record moving review footage because sorting and flicker are temporal. Label screenshots with the actual settings and the stage of the effect. Do not compare a dark-background hero shot against a bright-background fallback and conclude that the fallback is inherently worse. The comparison needs matched conditions.

Ask Claude to propose a Cyclops beam with separate core, color edge, contact, residue, and optional local illumination. Require a layer table describing blend intention, environmental response, overlap risk, and removal priority. Require dark, bright, patterned, crossing-beam, wall-edge, and transparent-window checks. Reject an answer that equates LightEmission with a real light, promises universally correct sorting, or uses enormous bloom to hide a weak silhouette. The test must preserve Theme089/Inked Steel and approved camera behavior. No live lighting or effect implementation was changed in this research.

## Related work

- [Camera orbit exposes billboard assumptions](01%20Camera%20orbit%20exposes%20billboard%20assumptions.md)
- [Build volume cues without claiming volume rendering](02%20Build%20volume%20cues%20without%20claiming%20volume%20rendering.md)
- [LOD should preserve phase and projected meaning](07%20LOD%20should%20preserve%20phase%20and%20projected%20meaning.md)
- [Alpha contract](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md)
- [Shared lighting ownership](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/03%20Own%20screen%20feedback%20lights%20and%20highlights%20without%20hijacking%20the%20scene.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)
- [Inspected Beam editor still, sampled at 386 seconds](../../Non-mesh%20Production/References/Frames/rIXyQ4RAwws/0386.000.jpg)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->

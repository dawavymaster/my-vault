---
title: "Build volume cues without claiming volume rendering"
date: 2026-10-17
tags: [vfx, non-mesh, volume, density, research]
status: researched-proposal
implementation: false
---

# Build volume cues without claiming volume rendering

## What the evidence establishes

Roblox's [procedural-emitter announcement](https://devforum.roblox.com/t/new-procedural-particle-emitter-shapes/1517642) describes birth distributions inside shapes or on their surfaces. It does not describe a volumetric renderer. A contrasting [creator sun-shaft breakdown](https://devforum.roblox.com/t/open-source-persistent-3d-sun-shafts-volumetric-light-system/4906553) explicitly uses generated MeshParts and intersecting sampling planes, and acknowledges approximation, sorting, and overdraw. That system is outside this prototype's non-mesh construction constraint; its candid limitations are useful when choosing what to promise.

The following method is an original proposal for perceived depth using spatially arranged particles, beams, and timed density changes. It is not a tested renderer. A convincing cloud can be useful without simulating light transport, but the design must stop short of claiming stable solid occlusion, correct internal scattering, or arbitrary background refraction. Those claims require separate capability evidence.

## Start with empty space

Sketch the volume as a few regions with different jobs. For a Doctor Strange charge, the outer region establishes extent, an intermediate region carries curved motion, and an inner cavity leaves the hand and face readable. For a poison cloud, the gameplay boundary should be independently legible rather than inferred from the outermost stray particle. Defining empty space first prevents the common failure in which every layer fills the same center and the fighter disappears.

Represent the design as occupancy rules rather than a single giant emitter. Candidate points can be accepted only when they lie inside the desired outer region and outside the protected cavity. That acceptance rule belongs to the authored assembly; do not invent a native emitter mask property. For simple shapes, a handful of small birth regions may be sufficient. For a more irregular envelope, an offline-generated point arrangement could be reviewed and saved as editable attachment data. Its placement remains a proposal until rendered.

Density needs rhythm. A compact leading puff can establish a moving mass, while smaller trailing puffs explain breakup. Equal-size sprites placed at uniform intervals often reveal the sampling pattern. Introduce controlled variation with a recorded seed in the authoring data, but distinguish reproducible attachment positions from the engine's own particle randomness. The seed makes the proposed layout repeatable; it does not make every native particle identical across clients.

## Separate structure from optical thickness

Use three design controls: spatial spread, visible overlap, and contrast against the background. Increasing particle count changes more than “detail”; it may close the cavity and flatten the cloud into an opaque patch. Increasing sprite size can bridge gaps but also cause near-camera clipping and heavy overdraw. Increasing brightness can erase the internal layering that was supposed to imply depth. Change one control at a time and record the resulting silhouette.

For a useful diagnostic, remove color and fancy textures. Replace each layer with a simple soft value patch, then review from several distances. If the depth arrangement fails in that neutral form, texture detail will likely disguise rather than solve it. Next restore a restrained color hierarchy: structural mass in a quieter value range, brief energetic edges at the active phase, and residual wisps that decay without becoming a second event.

Depth can also be temporal. When the leading region changes before the rear region, the eye can infer propagation through space. That requires an intentional phase relationship, not random offsets assigned independently to every emitter. Specify a dominant travel axis or radial expansion center, the propagation order, and the stage at which the envelope stops growing. Repeated simultaneous flashes across all regions suggest a flat overlay even when the particles occupy different positions.

## Interior views are a separate requirement

An effect that looks convincing from outside may fail when the camera enters it. Decide whether entry is possible during ordinary play. If so, test the transition from outside to inside, not just the two endpoints. A close camera may suddenly see oversized puffs, abrupt alpha edges, or a completely empty center. Concealing the entire screen with haze would be a new readability problem, not proof that the cloud gained volume.

A proposed repair is a separate restrained near-field layer whose purpose is continuity, with strict priority below combat information. It should not carry threat boundaries or alter the player's controls. Its activation should depend on the camera's relationship to the authored region, with a soft transition and a clear owner. If the effect is forbidden from using screen feedback, keep the repair spatial and accept a lower-density interior rather than silently violating the carrier constraint.

## Performance and reduced representations

Make the cheapest representation answer the same question as the detailed one. A distant spherical charge may reduce to a compact source cue and one clear expansion ring. A smoke field may reduce to several separated masses that preserve its footprint. Do not preserve micro-wisps while deleting the dominant envelope. During a transition, use a shared phase so the replacement does not appear to restart its birth.

The review fixture should include a pale floor, a dark wall, a patterned wall, a moving opponent, and the camera crossing the region. Log visible overlap and frame cost separately. A volume that looks acceptable on a black background may be unreadable over a bright arena. No fixed particle count in this note is a universal performance budget; the necessary budget follows actual device and concurrency evidence.

## Claude prompt and rejection conditions

Design an editable non-mesh spatial charge for Doctor Strange using an outer extent region, a motion region, and a protected inner cavity. Provide a layer table with carrier, birth space, orientation, lifetime phase, density responsibility, and reduced representation. Identify the exact visual cues that imply depth and the physical effects that are not simulated. Give an inside-camera test and a competing-effects test. Reject the design if it fills the protected cavity, confuses brightness with depth, or calls a camera-facing sprite cloud true volumetric scattering. Do not change approved UI, locomotion, or combat authority. Save proposed results as research until a native preview and measured review exist.

## Related work

- [Camera orbit exposes billboard assumptions](01%20Camera%20orbit%20exposes%20billboard%20assumptions.md)
- [Disconnected surfaces need separate emission domains](03%20Disconnected%20surfaces%20need%20separate%20emission%20domains.md)
- [LOD should preserve phase and projected meaning](07%20LOD%20should%20preserve%20phase%20and%20projected%20meaning.md)
- [Charge recipe](../../Non-mesh%20Production/Design%20Recipes/02%20A%20charge%20aura%20that%20preserves%20the%20fighter.md)
- [Poison and smoke grammar](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/04%20Poison%20acid%20and%20smoke%20with%20different%20visual%20grammar.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->

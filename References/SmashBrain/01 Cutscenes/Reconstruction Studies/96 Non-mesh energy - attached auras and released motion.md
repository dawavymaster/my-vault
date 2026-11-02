---
title: 96 Non-mesh energy - attached auras and released motion
date: 2026-10-26
tags: [VFX, non-mesh, Forge, particles, optimization]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 96 Non-mesh energy - attached auras and released motion

## Source-backed implementation distinctions

The official [ParticleEmitter reference](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), read through the creator-docs YAML, distinguishes several controls. `LockedToPart` keeps active particles moving with the source when enabled. `VelocityInheritance` supplies a fraction of parent-part velocity at emission. `Acceleration` uses global axes and affects existing and future particles. `TimeScale` scales particle simulation, with zero freezing it. These controls answer different questions; velocity inheritance is not a substitute for attachment. See [selected primary definitions](../Records/primary027.json). No Studio experiment was performed this session.

Riot's historical [VALORANT shaders and gameplay clarity article](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity) describes balancing presentation, performance and competitive information. Its examples include view-dependent smoke concerns, costly translucent effects and simpler alternatives, with testing across hardware. This is a studio account of that game's renderer, not a list of Roblox rendering features. Its useful production principle is to preserve gameplay information while varying cosmetic expense.

## Sampled result comparison

The [Twozo Jujutsu Shenanigans video](https://www.youtube.com/watch?v=gSE1oOVcn8M) was inspected through twenty-four sparse images. It contains ordinary third-person combat, HUD, large blue and purple energy shapes, and domain-like red/black or starry backgrounds. At roughly136.97seconds, a broad blue-white effect occupies much of the view; around293.5seconds a purple core and surrounding light dominate the frame. These are appearance observations. The video does not reveal whether the source used MeshParts, particles, Beams or a hybrid. It contributes zero strict cutscene bytes here because the sampled content is primarily gameplay.

## Original Forge authoring plan

Divide an effect into stateful layers. An aura belongs to the actor; a released burst belongs to its emission position and velocity; a trail records motion between attachments; a ground accent belongs to a surface or intentional plane. Write the owner, coordinate space and lifetime of each layer. A common failure is a released plume following the actor after a teleport because the whole effect was authored as attached decoration.

For a charging hand, propose an attached low-density particle layer, a small directional accent and a distinct release event. At release, capture the intended world origin and direction. Do not assume reparenting alone preserves all behaviour: test the actual emitter and attachment arrangement in an isolated scene when implementation is authorized. Compare standing release, running release, abrupt direction reversal and interruption. Velocity inheritance should be selected for the desired motion, not turned up merely to make the effect look active.

Keep spatial energy non-mesh under current owner rules. Particle billboards can be placed in three-dimensional space, but their facing behaviour still affects oblique readability. Beam-based ribbons can communicate directional structure while a small particle accent supplies breakup. These are proposed carriers, not identified source techniques. Physical props and the existing Green Lantern construct exception remain separate; do not generalize that exception to every energy character.

## Quality, optimization and prompt

Define a minimum information layer: attack direction, hazardous region, timing and source identity. Cosmetic sparks or peripheral wisps can reduce on lower quality settings without deleting those cues. Measure client frame time, particle count, transparent screen coverage and cleanup under repeated uses; a screenshot cannot prove optimization. Test the same move against bright sky, dark interiors and a crowded fight. Record skipped, cancelled and despawned paths as carefully as the happy path.

Prompt: “Use current Forge rules and study96. Specify owner, space, emission/release behaviour and cleanup for every non-mesh layer. Preserve the gameplay cue at every quality tier. Show oblique and low-graphics captures plus measured repeated-use cost. Label proposed classes separately from reference appearance. Do not claim the JJS reference is non-mesh without source evidence.” Connect [90 Nonmesh trails - teleport and cancellation need explicit cleanup](90%20Nonmesh%20trails%20-%20teleport%20and%20cancellation%20need%20explicit%20cleanup.md) for Trail cleanup and [92 Multi-opponent duel - give each counter a readable owner](92%20Multi-opponent%20duel%20-%20give%20each%20counter%20a%20readable%20owner.md) for effect occlusion during counters.

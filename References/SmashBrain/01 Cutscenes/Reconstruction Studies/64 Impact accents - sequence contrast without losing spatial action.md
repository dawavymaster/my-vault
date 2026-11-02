---
title: 64 Impact accents - sequence contrast without losing spatial action
date: 2026-10-26
tags: [VFX, non-mesh, animation-events, cutscenes, optimization]
evidence: sampled-images-and-primary-sources
implementation_tested: false
---

# 64 Impact accents - sequence contrast without losing spatial action

## Sampled visual evidence

[Animation Practice 2 by CVswhndja](https://www.youtube.com/watch?v=WR6VH4x5VTw) was already present in the vault and was reused. The 20–28-second samples show a metal-faced figure, a large beige cloud, a yellow-blue block figure emerging into an open green environment, and a later impact. [Consecutive frames](../Records/dense023.json) cover 26.000–26.383 seconds. A bright radial accent occupies 26.017–26.083; a darker colored variation appears at 26.100, then a nearly black image at 26.117. A dark wider setting and small bright traveling accents follow, before another high-contrast radial view at 26.367. These observations describe decoded images. They do not identify the original effect objects, authored frame rate or sound design.

The source works as a contrast study because several different visual states occur close together. That does not make its exact flash pattern a suitable default for every player. Full-speed comfort and reduced-effects review remain required. No continuous playback or audio analysis occurred in this session.

## Original non-mesh reconstruction plan

Separate the effect into spatial information and editorial emphasis. Spatial information tells the player where energy starts, where it travels and what it reaches. Editorial emphasis changes the perceived importance of a moment through framing, value, color or brief graphic accents. A radial flash alone cannot establish a coherent trajectory.

Create a world-space anchor for origin and a separate target or travel path. For a non-mesh prototype, consider a short ParticleEmitter burst for the origin, a Beam for a readable connection and a Trail for a moving point. These are proposed Roblox mechanisms, not reverse-engineered facts about the source. Use Forge for effect authoring and Eclipse for character and camera timing under the current project tool decisions. Physical props can remain meshes; energy geometry follows the project's current non-mesh policy and explicit exceptions.

Maintain a timeline with separate rows for anticipation, release, travel, contact, decay and camera recovery. Give every row an owner and a cleanup condition. The brightest phase should have a reason. If all rows reach maximum brightness together, the viewer loses both sequence and scale. Review a version containing only the moving body and origin/target markers; then add one layer at a time. Check whether the motion remains understandable in monochrome and at the intended gameplay distance.

## Animation-event integration boundary

Roblox's [animation-event documentation](https://create.roblox.com/docs/animation/events) describes named timeline markers and `AnimationTrack:GetMarkerReachedSignal()`, including an optional string parameter. The same event name can occur at different positions. This documents the engine mechanism, not verified Eclipse export behavior. Test marker preservation in a disposable export before relying on it.

An original integration contract should state what happens on interruption, repeated playback, seeking and character destruction. A visual event must not independently decide authoritative combat damage. Record whether an effect is idempotent, whether an existing instance must be replaced, and how stale callbacks are prevented from affecting a newer move. Those checks are proposed, not runtime-tested here.

## Claude assignment

Retrieve the current move specification and source timestamps. Produce a six-row phase sheet and an effect-off preview before building the non-mesh layers. Supply a reduced-intensity version that preserves the trajectory and contact cue. Report measured emitter and transparent-layer cost only after profiling. Never describe a sampled offline animation as evidence of native Roblox performance. Connect this exercise to [prop and effect anchors](60%20Physical%20props%20and%20energy%20-%20stable%20anchors%20and%20ownership.md).

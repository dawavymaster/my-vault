---
title: "03 Frigid Rush - contact and effect phases"
tags: [vfx, nonmesh, cutscenes, r6, visual-study]
date: 2026-10-26
status: research-and-original-guidance
implementation: false
---

# 03 Frigid Rush - contact and effect phases

## Evidence

[Frigid Rush — Roblox Animation and VFX Showcase](https://www.youtube.com/watch?v=2fwT64lFtao), Hazaze. An existing local file was reused, avoiding a second encode. Its decoded duration is19.88seconds. Twelve overview samples and16 targeted samples from3–8seconds were inspected in this session. The small existing capture limits fine detail. No continuous playback, audio review or original project inspection was performed. [Overview](../Study%20Frames/2026-10-26/2fwT64lFtao-overview.jpg), [detail](../Study%20Frames/2026-10-26/2fwT64lFtao-detail.jpg), [existing video](../../03%20VFX/References/vfx-reference-hunt-20261014/videos/2fwT64lFtao.mp4).

The visible effects are pale cyan-white arcs, ground rings, short flashes and sparse bright fragments. Their rendered appearance does not establish whether the creator used meshes, particles, Beams or Trails. The nonmesh plan below is an original adaptation for this project's preferred tools.

## Observed progression

At the opening sample two block figures are separated on a large tiled test floor. The camera is wide enough to keep their relationship legible. At1.794seconds tall cyan arcs frame the pair and a small circular shape appears near the ground. At3.0seconds the dark actor is low, the light receiver is displaced to its right, and faint residual arcs do not fill the whole view. At3.333the bodies are close to the floor, then3.667shows a compact airborne grouping with a clearly separated ground shadow. The shadow provides a height cue independent of the effect.

At4.0seconds a concentrated bright contact region appears at ground level. At4.333the light region has spread horizontally while the actor silhouette remains partly readable. By4.667the brightness has mostly receded and the dark actor is again visible above the light receiver. At5.0the dark actor has compressed near the receiver. A new small bright event is visible at5.333. This alternation matters: residual light decreases enough that a subsequent accent can be recognized as another event rather than one long overexposed smear.

At5.667the light receiver is elevated above the dark actor. At6.0the receiver is higher still and the lower figure remains grounded. At6.333the separated receiver is near the top of the composition; a bright star-shaped accent appears much lower. At6.667the dark actor rises toward the receiver. At7.0the image contains the broadest bright vertical-and-ground burst in the sampled interval. At7.333a ground ring persists with the bodies low;7.667shows less light;8.0shows the actors readable again with only sparse residual points. The overview's later frames show another presentation of related movements from a changed view, so the file should not be interpreted as one uninterrupted20second combo without checking playback.

## Reconstruct the action before the light

Create a support ledger for the two characters. At each sampled landmark state whether each actor is grounded, rising, falling or in a recovery pose. Do not make the receiver a child of the attacker for the entire sequence: that would force both to share every translation and erase the separation evident in the samples. If there is an intended temporary contact constraint, define its beginning, end and contact point explicitly.

The grounded preparation should compress the torso and rotate whole R6 legs without manufacturing knee bends. The launch should show a readable release from the ground, not a root teleport hidden under a flash. The camera's wide framing makes small foot errors visible, so review the floor grid and shadows with all effects off. The moment of apparent impact must be solved with the actual actor geometry and chosen ground plane rather than a convenient bright center.

For an original timing exercise, preserve the order of ground compression, airborne separation, convergence, major impact and decay. The sample timestamps are evidence locations, not exact event-frame measurements. Locate exact contact and peak brightness in denser source frames before claiming a frame-matched reconstruction. Use the source's actual playback rate when comparing; importing a24frame source into a30frame timeline without preserving seconds changes the pace.

## Nonmesh layer plan for Forge

Layer A is an actor-bound preparation accent. It follows a named hand or body attachment and ends before it becomes an obscuring halo. Layer B is a short motion path: use an attachment pair and a Trail if the desired appearance records where a moving limb has been, or a Beam if the desired arc is a controlled spatial curve. Layer C is a world-space contact flash with a short lifetime. Layer D is the horizontal expanding residue near the ground. Layer E is sparse upward or outward fragments. Keep the dominant motion direction and relative scale independently adjustable.

A ring-shaped particle texture facing the camera is not automatically a horizontal ring on the floor. Evaluate the available orientation controls and the actual viewing angles. A segmented Beam arrangement or carefully oriented particles may better match the required plane, but those are candidates to test. Likewise, a broad transparency stack may produce high overdraw even without meshes. Nonmesh is an art and implementation preference, not a guarantee of low rendering cost.

The newly acquired Kenney pack supplies possible circle, slash, star, trace and smoke shapes for an isolated study. Its texture names are not a recipe for this reference. Use the shape that matches the layer's job, control its contrast and verify how it appears under the destination lighting. A single huge star placed over the actor would reproduce brightness while losing the distributed structure of the source.

## Compare the reconstruction

Measure when each layer first becomes visible, its peak screen extent and when it stops competing with the actors. Review with background brightness similar to the source, then on a darker and busier arena. If the effect disappears against the sky, increasing every layer's size may make the contact worse; adjust contrast, placement or the smallest number of key layers. Keep a reduced-effects variant that preserves the essential release and contact cues.

Ask whether each bright event has a readable cause. Check that the ground layer stays near the impact location after the hero moves, the trail does not connect unrelated reused attachments, and residual particles do not jump when a pooled effect is reassigned. The campaign's earlier particle-space and lifecycle studies explain these failure modes in more detail. This pass does not claim a Forge project, performance measurement or exact visual match.

Related: [Nonmesh motion contracts](../Studio%20Mastery/Visual%20Evidence%20and%20Character%20Studies/50%20Moving%20nonmesh%20VFX%20needs%20a%20spatial%20contract.md), [Particle pack study](../../03%20VFX/Assets/Kenney%20Particle%20Pack/README.md), [VFX hub](../../03%20VFX/INDEX.md).

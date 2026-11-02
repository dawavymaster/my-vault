---
title: Non-mesh depth from spatial relationships
date: 2026-10-24
tags: [smash, professional-library, vfx, non-mesh, composition]
type: applied-study
implementation: false
---

# Non-mesh depth from spatial relationships

Evidence context: [Roblox particle emitter documentation](https://create.roblox.com/docs/effects/particle-emitters) (primary technical text); [Roblox Beam documentation](https://create.roblox.com/docs/reference/engine/classes/Beam) (primary technical examples and API surface); [Plebarae portfolio](https://plebarae.com/) (creator-authored page; three still images inspected; video and audio unreviewed). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Non-mesh effects can occupy a three-dimensional scene even when individual particles are flat images. The authoring problem is to make origin, direction, depth, and change over time understandable. It is not solved by placing one large glowing image in front of the camera. Start with a spatial plan: where energy begins, how it travels, what it interacts with, and where the viewer sees separation between layers.

Three creator-published Plebarae stills were inspected. One places two figures in a close layered composition; another puts a bright violet-blue effect beside a darker foreground figure; the final still shows more open ground around a smaller residual ring. These are observations of still-image arrangement only. The images do not establish timing, mesh usage, cleanup behavior, or performance. Their useful lesson for this exercise is the contrast between concentrated energy and readable surrounding space.

For a hypothetical SMASH repulsor, sketch an origin accent, a directional path, a contact response, and a residual layer. Give each a role before selecting an implementation component. The origin should remain associated with the hand. The path should communicate direction. The contact should explain where the action resolves. Residual detail should not keep implying an active threat after the gameplay event ends.

Use several diagnostic camera positions. A convincing frontal effect may collapse into an obvious flat strip from the side. That does not mean every component needs volume; it means the composition must be designed for the views players can actually see. Add spatial separation, motion direction, and complementary shapes only where they improve the intended read. Do not add layers simply to increase particle count or visual density.

Preserve the project's non-mesh VFX requirement while distinguishing effects from physical props and approved construct exceptions. A weapon model is not the same category as a glow shell. If a desired reference depends on a mesh, record that fact or uncertainty and propose a different visual solution rather than quietly changing the rule. Technical capability comes from current documentation and tested authoring, not from guessing a reference's internals.

Pass when the effect's origin, path, contact, and residual state remain understandable in the selected views. Fail when all layers occupy the same screen plane, when glow hides the actor, or when the tail reads as continuing damage. Compare the simplest useful version against a denser version and retain detail only when it contributes.

**Prompt:** Design a non-mesh spatial effect by role. Test front, side, and ordinary gameplay views. Separate observed reference composition from inferred implementation. Preserve meaningful empty space and remove layers that do not improve origin, direction, contact, or aftermath.

Related:
- [[14 Particle variation with readable structure]]
- [[15 VFX degradation ladders]]
- [[08 Props and negative-space readability]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)

---
title: "Prop release and handoff without a jump"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Prop release and handoff without a jump

Child Of provides animatable influence and an inverse correction for parent-relative transforms. [Blender capability](https://docs.blender.org/manual/ka/5.1/animation/constraints/relationship/child_of.html).

A thrown prop has at least three ownership states: attached to the hand, independent during travel, and attached to a receiver or resting surface. SMASH authoring should mark the exact transition pose for each state. Solve the incoming and outgoing transforms so the prop occupies the same world pose at the handoff. Matching only position is insufficient: an unnoticed orientation change makes a weapon snap even if its center remains still.

Use a neutral release locator as the visual witness. The hand and prop should agree with it at the release frame, then separate according to the intended motion. The hand may follow through after release; it should not continue dragging the object. Conversely, a catch needs approach, contact and settling, rather than an instant attachment that erases the incoming momentum.

The failure case is a clean Blender playblast with two partially active parents whose blend exports differently, producing a brief curved detour or a double rotation. For validation, inspect the frame before, at and after transfer with each parent contribution isolated. Bake the approved evaluated result, then compare the prop tip and grip point in the exported copy. For a future hero example, specify the exact costume and weapon version first; this method does not authorize a new throw or change an existing move's damage or knockdown rules.

Related: [Discipline index](INDEX.md) · [Constraint baking without changing the pose](Constraint%20baking%20without%20changing%20the%20pose.md) · [Two-actor contact as a shared spatial solve](Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md) · [Comparing world arcs with camera-space arcs](Comparing%20world%20arcs%20with%20camera-space%20arcs.md)

## Sources and evidence scope

- [Blender Manual - Child Of Constraint](https://docs.blender.org/manual/ka/5.1/animation/constraints/relationship/child_of.html)

---
title: "A contact ledger for changing support"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# A contact ledger for changing support

Blender exposes IK targets and chain controls for solving limbs toward a target. The cited older manual is conceptual evidence, not confirmation of today's installed interface. [IK documentation](https://docs.blender.org/manual/en/3.4/animation/constraints/tracking/ik_solver.html).

For a SMASH strike, make a contact ledger before polishing curves: which foot supports the body, when the other foot unloads, whether a hand touches scenery, and when each contact releases. This is more useful than declaring that both feet should always stay planted. A pivot deliberately rotates around a contact region; a step deliberately changes support. Forcing either into a universal foot lock creates a mechanical shuffle.

Choose one observable reference per contact, such as the heel corner or palm center, and follow its world trajectory during the contact interval. Separate the intended rolling movement of a foot from unintended sliding of the entire sole. Blocky R6 feet make the support transfer especially visible, so judge the hip position and torso lean alongside the foot.

A common failure is an attractive upper-body punch whose pelvis passes beyond the support foot without a step, making the hero appear pulled by an invisible cable. Another is a locked foot that stretches the leg as the root advances. Validate a proposed action in side view and three-quarter view with ground markers. Compare the ledger against visible weight transfer, then inspect the baked export. Keep any locomotion correction in a separate proposal; the approved Loco190 animation is not an experimental sandbox.

Related: [Discipline index](INDEX.md) · [Constraint baking without changing the pose](Constraint%20baking%20without%20changing%20the%20pose.md) · [Preventing elbow and knee pole flips](Preventing%20elbow%20and%20knee%20pole%20flips.md) · [Separating body motion from travel distance](Separating%20body%20motion%20from%20travel%20distance.md)

## Sources and evidence scope

- [Blender Manual 3.4 - Inverse Kinematics Constraint](https://docs.blender.org/manual/en/3.4/animation/constraints/tracking/ik_solver.html)

<!-- development:bridge -->
## Cross-discipline consequence

[Hit geometry and visible attack promises](../../../07%20Game%20Design%20and%20Combat/Development%20Studies/Combat%20design/Hit%20geometry%20and%20visible%20attack%20promises.md) — Contact evidence should agree with the attack geometry players are asked to read.
<!-- /development:bridge -->

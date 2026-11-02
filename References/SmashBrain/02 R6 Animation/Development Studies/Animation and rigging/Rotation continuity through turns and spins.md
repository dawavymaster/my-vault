---
title: "Rotation continuity through turns and spins"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Rotation continuity through turns and spins

Blender's bone-roll controls change the reference orientation of bones. [Official rest-pose basis](https://docs.blender.org/manual/en/latest/animation/armatures/bones/editing/bone_roll.html).

A SMASH spin must preserve the intended number and direction of turns across authoring and export. The final orientation alone cannot distinguish a full rotation from no rotation. Treat a spin as a trajectory with intermediate checkpoints: facing direction, leading shoulder, hand arc and intended accumulated turn. This makes a shortest-path interpolation error visible before effects hide it.

Do not change rotation representation halfway through a production action without a controlled comparison. A conversion that preserves individual poses may produce a different path between them. Likewise, an axis correction used to repair one rig can introduce an unexpected roll into a camera or weapon attachment. Keep the rest-pose contract close to the action record.

A common failure is a torso that turns the long way during the recovery blend, or a wrist that unwinds rapidly after appearing correct at contact. Review the action with a simple directional arrow fixed to each important part. Step through the source, baked copy and imported result, noting the first divergence rather than only the final mismatch. Include intermediate samples around rapid rotations and evaluate from a fixed camera. For full-body spins, compare the root's travel path separately from body orientation; a correct rotation with an incorrect center of rotation still makes the hero orbit an unintended point.

Related: [Discipline index](INDEX.md) · [Preventing elbow and knee pole flips](Preventing%20elbow%20and%20knee%20pole%20flips.md) · [Rest-pose axes as a rig compatibility contract](Rest-pose%20axes%20as%20a%20rig%20compatibility%20contract.md) · [Comparing world arcs with camera-space arcs](Comparing%20world%20arcs%20with%20camera-space%20arcs.md)

## Sources and evidence scope

- [Blender Manual - Bone Roll](https://docs.blender.org/manual/en/latest/animation/armatures/bones/editing/bone_roll.html)

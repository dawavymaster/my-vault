---
title: "Rest-pose axes as a rig compatibility contract"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Rest-pose axes as a rig compatibility contract

Bone roll belongs to the rest pose and defines rotation around a bone's length. [Blender bone-roll documentation](https://docs.blender.org/manual/en/latest/animation/armatures/bones/editing/bone_roll.html).

Two rigs can look identical in a neutral pose and still interpret the same rotation channels differently. For SMASH, record a rig compatibility contract containing joint names, hierarchy, rest transforms, local axis directions and the intended root. A matching name is only an address; it is not proof that an action can be transferred unchanged. A shoulder axis mismatch can turn a forward punch into an upward swing.

Build a diagnostic action that rotates one joint at a time by a clearly visible amount. Include shoulders, hips and any prop or camera attachment bones. This small action explains a mismatch faster than a fully animated fight with overlapping body motion. Keep it separate from approved hero actions and avoid altering a rest pose after production animation has already been approved.

A failure often emerges only on the opposite side: the right arm behaves while the mirrored left arm twists because its axes were aligned differently. Compare local axes before adding compensating keys. A proposed validation should import the diagnostic action through the actual future pipeline, then inspect the same joint movements in Studio. If compensation is necessary, store it as an explicit conversion step with source and destination rig versions. Otherwise a later rig update can silently apply the correction twice and break every compatible animation.

Related: [Discipline index](INDEX.md) · [Preventing elbow and knee pole flips](Preventing%20elbow%20and%20knee%20pole%20flips.md) · [Rotation continuity through turns and spins](Rotation%20continuity%20through%20turns%20and%20spins.md) · [Scale variants without stretching contact logic](Scale%20variants%20without%20stretching%20contact%20logic.md)

## Sources and evidence scope

- [Blender Manual - Bone Roll](https://docs.blender.org/manual/en/latest/animation/armatures/bones/editing/bone_roll.html)

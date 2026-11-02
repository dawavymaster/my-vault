---
title: "03 Bone axes are part of the reference contract"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 03 Bone axes are part of the reference contract

Related: [Lab index](INDEX.md) | [02 Rigid six-part export and reimport evidence](02%20Rigid%20six-part%20export%20and%20reimport%20evidence.md) | [04 Frame origins and motion sampling across tools](04%20Frame%20origins%20and%20motion%20sampling%20across%20tools.md) | [08 Numerical transfer success and visual rejection can coexist](08%20Numerical%20transfer%20success%20and%20visual%20rejection%20can%20coexist.md)

## A failure found during the lab

The first version of the synthetic fixture used a local Z rotation for a variable named torso yaw. The torso bone points vertically from its head to tail, so Blender's local bone Y axis follows the vertical direction. The resulting turn was not the intended yaw. Three-view silhouettes exposed the unexpected body tilt. The revised fixture uses the intended local axis and retains the earlier run as a prototype record.

This illustrates an error that more keyframes cannot fix. A name such as yaw, forward, hip, or root is not a coordinate definition. An animation generator must inspect the rest basis, the parent transform, and the actual visible result before producing a whole action. Copying human anatomical labels onto arbitrary local axes creates plausible code and implausible movement.

## An axis probe before authoring

Create a disposable duplicate and record the rest pose. Apply one small rotation around each local axis independently, resetting between probes. Show a front, side, and three-quarter view with an axis legend. Identify which probe produces forward swing, lateral swing, and axial twist for that bone in this rig. Repeat on a limb whose mirrored orientation may differ. A mirrored bone name does not prove mirrored local coordinates.

Do the same for translation channels when the rig allows them. A root bone's local forward direction may differ from the armature object's forward direction, which may differ again from the exported engine convention. Store a mapping with the rig revision, not in a global memory claim that every R6 rig shares it.

For an R6 limb, use the complete rigid segment. Do not compensate for an axis error by adding invisible elbow chains or deforming the block. If an articulated source pose cannot be represented exactly, preserve its dominant line of action, support relationship, and readable hand direction through torso rotation and whole-limb placement. Document the adaptation.

## Quaternion and Euler choices

Choosing quaternion channels does not remove ambiguity about the space in which the rotation is defined. Choosing Euler channels does not automatically produce twitching. The initial problem is the intended orientation and the evaluated path between orientations. Examine actual poses and angular changes before assigning blame to a representation.

The useful review question is whether the local-to-world mapping stays coherent through parenting, constraints, and export. If an isolated positive rotation changes direction after import, investigate conversion and rest transforms. If only a blended in-game action twitches, investigate competing tracks and movement ownership before rewriting the source pose.

## Claude completion evidence

Provide the rig revision, three labeled axis probes, the chosen local channel for each authored motion, and one imported comparison. State whether the selection was inferred from names or established through evaluation. A working axis probe is a reusable capability; a paragraph insisting that Claude understand anatomy is not equivalent evidence.

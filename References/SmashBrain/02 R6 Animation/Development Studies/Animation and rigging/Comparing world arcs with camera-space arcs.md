---
title: "Comparing world arcs with camera-space arcs"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Comparing world arcs with camera-space arcs

Blender motion-path settings support camera-space baking, with a documented limitation around camera switching. [Official motion-path API](https://docs.blender.org/api/main/bpy.types.AnimVizMotionPaths.html).

A fist can follow a beautiful world-space arc and barely move on screen if the camera looks along that arc. Conversely, a camera orbit can make a stationary hand appear to sweep. For SMASH, inspect two witnesses: the extremity's world trajectory and its projected screen trajectory in the intended shot. They answer different questions about mechanics and readability.

Start with a fixed camera while repairing body motion. Once the action is coherent, add the planned shot and check whether the key direction change remains visible. Do not distort the entire strike merely to rescue one close-up if a small camera adjustment can reveal the existing pose. If a deliberate pose cheat is needed, label it as shot-specific and avoid reusing it blindly for gameplay.

A failure appears when the weapon tip travels straight toward the lens and looks motionless until a large effect covers the contact. Another occurs when a tracking camera cancels the body's acceleration, making a powerful lunge look slow. For a future test, overlay sampled tip positions in both spaces and inspect spacing near contact. Repeat per camera shot rather than treating a multi-camera sequence as one continuous diagnostic path. Include a neutral gameplay view as a control. The result should identify whether the problem belongs to animation, staging, camera movement or an intentional combination.

Related: [Discipline index](INDEX.md) · [Prop release and handoff without a jump](Prop%20release%20and%20handoff%20without%20a%20jump.md) · [Reducing animation keys by contact error](Reducing%20animation%20keys%20by%20contact%20error.md) · [Rotation continuity through turns and spins](Rotation%20continuity%20through%20turns%20and%20spins.md)

## Sources and evidence scope

- [Blender API - Motion Path Settings](https://docs.blender.org/api/main/bpy.types.AnimVizMotionPaths.html)

---
title: "Preventing elbow and knee pole flips"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Preventing elbow and knee pole flips

An IK pole target controls a chain's bending orientation; chain length and stretch are separate settings. [Blender IK reference](https://docs.blender.org/manual/en/3.4/animation/constraints/tracking/ik_solver.html).

The production danger appears when a limb approaches a straight configuration and the bend direction becomes visually ambiguous. A tiny control change can send the elbow to the other side. In SMASH, a fast punch may hide this in real time while a cinematic close-up exposes a sudden forearm reversal. Treat the pole trajectory as part of the action, rather than a locator parked wherever the rig initially worked.

Keep the intended bend plane readable through the whole reach. A slight authored bend may communicate tension better than a mathematically straight arm. Decide whether the pole travels with the torso, with the hand's direction, or along a deliberately keyed path. Each choice changes how a turning body carries the elbow. Avoid changing several relationships simultaneously while diagnosing a flip.

A useful investigation sweeps the hand through the full intended reach at several torso rotations, including the pose immediately beyond the final shot framing. Inspect in orthographic side and front views, then in the intended camera. Record the first frame where the elbow crosses its expected plane. After a fix, bake and repeat the sweep because the sampled export can reveal a different transition. Do not mask the problem with motion blur or stronger effects: the underlying arm pose needs to remain stable when viewed without presentation layers.

Related: [Discipline index](INDEX.md) · [A contact ledger for changing support](A%20contact%20ledger%20for%20changing%20support.md) · [Rest-pose axes as a rig compatibility contract](Rest-pose%20axes%20as%20a%20rig%20compatibility%20contract.md) · [Rotation continuity through turns and spins](Rotation%20continuity%20through%20turns%20and%20spins.md)

## Sources and evidence scope

- [Blender Manual 3.4 - Inverse Kinematics Constraint](https://docs.blender.org/manual/en/3.4/animation/constraints/tracking/ik_solver.html)

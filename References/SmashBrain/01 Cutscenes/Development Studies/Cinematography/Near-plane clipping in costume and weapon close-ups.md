---
title: "Near-plane clipping in costume and weapon close-ups"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Near-plane clipping in costume and weapon close-ups

Camera exposes its near-plane value and viewport-related controls. [Roblox Camera API](https://create.roblox.com/docs/reference/engine/classes/Camera).

A SMASH close-up can fail before the camera enters a mesh: a nearby shoulder, mask or weapon may be cut by the near plane. This is especially visible on blocky avatars whose large flat surfaces reveal a sharp missing section. A lens choice that exaggerates a fist can also bring the camera dangerously close to that fist's geometry.

Review the costume silhouette, not just the rig bones. Accessories may extend beyond the body used to author the shot. Keep a minimum practical clearance based on the actual target camera behavior, then compose around it. Moving the camera backward and adjusting framing may preserve the intended emphasis, but compare perspective rather than assuming the result is identical.

The failure case is a heroic low angle that slices through a chest accessory during a breathing motion, or a weapon that vanishes at the moment it is meant to dominate the frame. For future validation, inspect the full animated bounds of face, shoulders, hands and props. Pause at the closest approach and review supported viewport shapes. Include head turns and secondary motion because they can bring geometry toward the lens after the static pose passes. Record whether the fix changes camera position, action staging or shot scope. Avoid promising a near-plane property change as a universal solution without verifying whether that property is writable and appropriate in the target runtime.

Related: [Discipline index](INDEX.md) · [Matching Blender lenses to Roblox field of view](Matching%20Blender%20lenses%20to%20Roblox%20field%20of%20view.md) · [Camera clearance as a swept volume problem](Camera%20clearance%20as%20a%20swept%20volume%20problem.md) · [Action-safe framing across viewport shapes](Action-safe%20framing%20across%20viewport%20shapes.md)

## Sources and evidence scope

- [Roblox - Camera](https://create.roblox.com/docs/reference/engine/classes/Camera)

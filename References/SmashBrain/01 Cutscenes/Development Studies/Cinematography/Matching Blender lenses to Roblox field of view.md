---
title: "Matching Blender lenses to Roblox field of view"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Matching Blender lenses to Roblox field of view

Blender sensor fit changes the angular view; Roblox exposes field-of-view modes. [Blender camera basis](https://docs.blender.org/manual/en/4.4/render/cameras.html) and [Roblox camera controls](https://create.roblox.com/docs/workspace/camera).

A lens number alone is not a transferable SMASH shot specification. Record focal length, sensor dimension, sensor fit, render aspect ratio and the intended field-of-view axis. For a perspective pinhole comparison, the geometric relation is FOV = 2 atan(sensor dimension / (2 × focal length)); use matching units and convert the result into degrees. If converting horizontal angle to vertical angle, include the output aspect ratio. This formula is a proposed matching method, not proof that every rendering detail will agree.

Use a calibration scene containing a center target and landmarks near all four frame edges. Keep camera position and orientation fixed while comparing framing. Moving the camera to compensate for a wrong field of view changes perspective and can conceal the actual mismatch. A face may occupy the correct screen size while the background spacing is wrong.

The failure case is a Blender close-up that crops the hero's hands after import despite a seemingly equivalent lens setting. For future validation, compare projected landmark positions at the actual supported viewport shapes. Record the residual error and whether it changes with aspect ratio. Review animated field-of-view changes separately, since matching the first frame does not establish that the entire lens curve was converted correctly. Preserve the approved shot composition as the target, not an arbitrary default camera value.

Related: [Discipline index](INDEX.md) · [Choosing a dolly move or a field-of-view change](Choosing%20a%20dolly%20move%20or%20a%20field-of-view%20change.md) · [Action-safe framing across viewport shapes](Action-safe%20framing%20across%20viewport%20shapes.md) · [A cinematic validation pass organized by shot intent](A%20cinematic%20validation%20pass%20organized%20by%20shot%20intent.md)

## Sources and evidence scope

- [Blender Manual 4.4 - Cameras](https://docs.blender.org/manual/en/4.4/render/cameras.html)
- [Roblox - Customize the camera](https://create.roblox.com/docs/workspace/camera)

---
title: "Sampling camera motion from time instead of frame count"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Sampling camera motion from time instead of frame count

RunService exposes render-step binding and unbinding interfaces. [Official scheduling API](https://create.roblox.com/docs/reference/engine/classes/RunService).

A camera path authored at a particular frame rate should represent motion over time, not an instruction to advance one key every rendered frame. SMASH presentation must remain coherent when a device produces uneven frames. Evaluate the desired camera pose at the current sequence time and interpolate according to the authored curve or a verified baked representation. Keep the animation and camera on a shared timing interpretation.

A useful diagnostic separates path sampling from visual smoothing. Additional runtime smoothing may reduce jitter but also introduce lag behind a fast contact, repeating the animation-quality problem already noted by the owner. First verify that both systems agree on time, then investigate whether any smoothing is actually needed.

The failure case is a camera orbit that runs slower on a low-frame-rate device, causing the final shot to arrive after the character has finished. Another is cumulative drift from repeatedly adding a small delta rather than sampling the intended pose. For future validation, compare captured camera positions at named timeline moments under stable and deliberately uneven update conditions. Include a sudden frame delay near a cut. A correct system should recover to the current beat instead of replaying obsolete intermediate shots. Record how cuts are handled separately from interpolated moves; interpolation across a hard cut can accidentally send the camera through the arena.

Related: [Discipline index](INDEX.md) · [Avoiding unintended roll in overhead camera paths](Avoiding%20unintended%20roll%20in%20overhead%20camera%20paths.md) · [Camera ownership as a temporary lease](Camera%20ownership%20as%20a%20temporary%20lease.md) · [A cinematic validation pass organized by shot intent](A%20cinematic%20validation%20pass%20organized%20by%20shot%20intent.md)

## Sources and evidence scope

- [Roblox - RunService](https://create.roblox.com/docs/reference/engine/classes/RunService)

---
title: "A cinematic validation pass organized by shot intent"
tags: [development, art, cinematography]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# A cinematic validation pass organized by shot intent

Camera and viewport controls provide measurable framing data, while render-step tools support timed playback. [Camera API](https://create.roblox.com/docs/reference/engine/classes/Camera) and [RunService API](https://create.roblox.com/docs/reference/engine/classes/RunService).

A SMASH review should judge each shot against its job. A close-up needs readable expression and clean costume clearance; a contact shot needs cause and effect; a wide reveal needs scale and geography; a return shot needs orientation and restored control. One global beauty score cannot identify which promise failed.

Build a shot ledger with purpose, key subject, critical moment, dependencies and fallback. Attach evidence from the relevant viewport and map context. Review the unprocessed animatic first, then final effects, then interruption cases. This sequence makes it easier to distinguish weak choreography from camera or post-processing problems. Keep approved animation and UI baselines available for comparison.

The failure case is approving a sequence because its final pose is attractive while the middle contact is hidden and the return camera faces away from the opponent. Another is checking only stills, missing a brief wall intersection during a fast move. For future validation, pair selected stills with continuous playback and a lifecycle test log. Record exactly which stages were executed and which remain proposed. A source document or a frame sample is not proof of runtime reliability. The final review should identify a small number of actionable defects with their first visible frame and likely responsible layer, allowing a focused revision instead of a broad rewrite that risks approved work.

Related: [Discipline index](INDEX.md) · [Matching Blender lenses to Roblox field of view](Matching%20Blender%20lenses%20to%20Roblox%20field%20of%20view.md) · [Matching action across cuts without hiding the hit](Matching%20action%20across%20cuts%20without%20hiding%20the%20hit.md) · [Sampling camera motion from time instead of frame count](Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md)

## Sources and evidence scope

- [Roblox - Camera](https://create.roblox.com/docs/reference/engine/classes/Camera)
- [Roblox - RunService](https://create.roblox.com/docs/reference/engine/classes/RunService)

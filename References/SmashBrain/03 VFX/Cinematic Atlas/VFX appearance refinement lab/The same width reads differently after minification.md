---
title: "The same width reads differently after minification"
tags: [research, vfx, appearance, ai, verification]
date: 2026-10-16
status: offline-tested-runtime-untested
---

# The same width reads differently after minification

A trail that looks pleasantly detailed at its authored size can lose its distinguishing features when it occupies fewer screen pixels. This experiment adds a display diagnostic to the width comparison without changing the effect itself. It takes the same 240 by 240 RGBA images, reduces them to 120 by 120 with a fixed Pillow LANCZOS operation, and composites them onto the same background colors. The smaller tiles remain physically smaller in the sheet; they are not enlarged for presentation.

The saved comparison contains three selected times: 0.400, 0.700 and 0.825 seconds. Both width variants appear at native and reduced sizes on dark and light backgrounds. At the reduced size, the individual rounded pieces are less easy to separate visually, especially through the older, thin end of the curve. That does not prove the underlying construction became continuous. Filtering and reduced display area have removed some evidence of its segmentation.

The wider variant retains a more substantial blue body at the reduced size. Its remainder also remains easier to locate on the dark preview at 0.825 seconds than the narrow version. On the light preview, however, the old fragments are still faint. The reduction does not create a strong endpoint or rescue the missing information from the sparse sixteen-cell playback examined in the previous lab. Spatial sampling and temporal sampling are separate problems.

This is a useful reason to keep native evidence alongside a smaller display check. If a reviewer sees only the reduced image, they may approve apparent smoothness that comes from losing detail. If they see only a magnified image, they may overvalue features that are practically invisible at the intended distance. Neither view is inherently authoritative. The relevant question is what the player or shot audience must understand at the actual presentation scale.

The diagnostic has explicit technical limits. Its resize filter and alpha handling belong to this offline Pillow pipeline. It is not a measurement of Roblox texture filtering, mip selection, antialiasing or a mobile GPU. The preview grid also remains a simple diagnostic background rather than a scaled environment. No cost, frame rate or memory saving is inferred from the fact that the smaller image contains fewer pixels.

A future quality-tier test should preserve meaning rather than reduce every parameter by the same fraction. The essential cue might be a compact moving core and a short directional body, while fine edge breakup becomes optional at distance. That is a proposed design, not an implemented alternate effect in this lab. It should be compared at matching event times, especially where the action changes from moving to finished, so a simpler appearance cannot accidentally imply a different duration or reach.

The practical acceptance question is concrete: at the intended display size, can a reviewer identify where the effect is going and which visible material is only residue? Ask that question without showing the variant label, then record the response and its uncertainty. No such user study was conducted here. The current author review establishes a narrower observation: width still changes the small silhouette, while loss of detail can disguise the very segmentation that motivated the refinement.

## Evidence and scope

[Width comparison](Artifacts/width-comparison.png) · [Trail-only comparison](Artifacts/trail-only-comparison.png) · [Minification comparison](Artifacts/minification-comparison.png) · [Experiment](Artifacts/experiment.json) · [Independent export checks](Artifacts/independent-audit.json)

Primary sources consulted for the runtime and production boundaries: [Roblox trails](https://create.roblox.com/docs/effects/trails) · [Roblox Trail source documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/classes/Trail.yaml) · [Riot clarity principles](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)

Related: [A wider streak can make its beads more obvious](A%20wider%20streak%20can%20make%20its%20beads%20more%20obvious.md) · [An unchanged cleanup clock can have a different visible tail](An%20unchanged%20cleanup%20clock%20can%20have%20a%20different%20visible%20tail.md) · [Quality tier primer](../../Development%20Studies/VFX%20production/Quality%20tiers%20that%20preserve%20phase%20and%20threat%20meaning.md) · [Prior temporal sampling failure](../Moving%20VFX%20lab/A%20sparse%20atlas%20can%20omit%20the%20moving%20head%20endpoint.md) · [Study index](INDEX.md)

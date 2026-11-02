---
title: Bake cages and skew triage
date: 2026-10-24
tags: [smash, baking, materials, technical-art]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Bake cages and skew triage

## Primary source

Marmoset's [Bake Groups documentation](https://docs.marmoset.co/docs/bake-groups/) distinguishes isolating source/destination groups, cage offset, ray-distance limiting and skew correction. Offset changes the projection envelope; skew changes ray direction. I read these body sections. These are Toolbag descriptions, not claims that Toolbag is installed or that Blender exposes identical controls. The diagnostic method below is an original cross-tool production exercise.

## Diagnose the artifact before repainting it

A bad bake can resemble a texture mistake while originating in projection. Missing detail, stretched screws, dark seams and unrelated surfaces appearing in a map are different symptoms. Painting over all of them destroys useful evidence and may leave the same error in other outputs. Start with a small crop and identify the geometry that should have contributed to those pixels.

Keep high source, low destination and intended material assignment explicit. A destination needs the correct UV set. A source part must correspond to the intended destination rather than merely sharing a similar name. Decide which neighboring parts should affect the bake. A close decorative plate may legitimately contribute occlusion in a static object but produce an impossible permanent shadow if it moves away.

## Triage procedure

First inspect whether the detail is present in source geometry and visible to the intended projection. If not, a larger texture cannot recover it. Next inspect the cage or projection envelope at the failing region. If it intersects or excludes source detail, adjust that local relationship. If it reaches another component, isolate the relevant group or limit the projection appropriately. Record the change so the fix survives later source updates.

Then inspect direction. A circular bolt that becomes a stretched streak may require a change to projection direction or supporting geometry rather than a larger envelope. Compare the affected region before and after at the same UV scale. Do not judge a fix solely from the flat map: view it on the destination mesh under neutral and moving light.

Finally examine seams and tangent interpretation in the delivery path. The appearance can change when the low mesh is split differently, normals are modified or an engine interprets the normal map differently. Preserve the accepted low mesh and export settings with the bake. A texture cannot be treated as independent of the geometry for which it was produced.

## Worked SMASH example

A hypothetical Batman utility-belt buckle has a shallow emblem, a raised rim and nearby pouches. The first bake shows the pouch edge stamped onto the buckle. That is not desirable weathering. Separate the projection contributors or alter their relationship in a dedicated bake setup. Keep the actual assembled asset unchanged so the review does not confuse a bake arrangement with the intended prop layout.

The next bake captures the emblem but stretches its top edge. Inspect the low surface and projection directions around the rim. Repair locally and compare. If the emblem changes the visible silhouette in the close shot, it may need physical geometry rather than a normal-map-only representation. Decide based on the shot and asset role, not on a blanket preference for either more mesh or more texture.

Make a defect card containing the source crop, destination crop, map crop, likely cause, changed setting and new result. This is more useful to Claude than a vague instruction to “improve textures.” It also prevents repeated experimentation after context is lost.

## Failure modes and checks

Reject increasing every cage distance until details appear, because that may capture unrelated surfaces. Reject using final texture resolution for every diagnostic iteration when a smaller test reveals the same defect. Reject permanently painting around a projection error without documenting the underlying cause. Avoid copying settings from a different asset whose scale and geometry differ.

Acceptance requires no unintended source transfer, stable detail placement, coherent seams and a verified destination/export relationship. Inspect all outputs that use the same projection, not only the most attractive normal map. Record which tool and version actually produced the bake. This study does not certify any current SMASH material or establish Roblox appearance parity.

## Claude direction

“Classify each bake defect as missing source, envelope clipping, wrong contributor, skew, UV issue or export interpretation. Fix the smallest responsible cause. Show map and shaded-mesh evidence together, and preserve the accepted destination mesh with its bake configuration.”

Related: [Moving assemblies](04%20Moving%20assemblies%20and%20ambient%20occlusion.md), [Modifier order](02%20Modifier%20order%20as%20an%20evidence%20experiment.md), [Panel interfaces](11%20Reusable%20panels%20and%20trim%20interfaces.md), [Index](INDEX.md).

---
title: PoseEasingDirection — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PoseEasingDirection.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PoseEasingDirection.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PoseEasingDirection

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PoseEasingDirection.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used exclusively by Pose.EasingDirection to specify direction of the
EasingStyle curve.


When a Pose has an EasingStyle which is not symmetric, the EasingDirection
determines if the curve is applied from previous keyframe to next, next
keyframe to previous, or in both directions by using two copies of the curve
back to back. For the symmetric Linear and Constant EasingStyles, this
property has no effect. For legacy compatibility reasons, the use of In and
Out are backwards from how these terms are used by most other animation tools
and by TweenService.


## Items

### In

The EasingStyle curve is reversed, with the easing becoming linear as it
approaches the next keyframe.


**Value:** 0

### Out

EasingStyle curves are applied in the forward direction, from the current
keyframe to the next.


**Value:** 1

### InOut

Two easing curves are applied back-to-back with the linear ends of the
curves meeting in the middle.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

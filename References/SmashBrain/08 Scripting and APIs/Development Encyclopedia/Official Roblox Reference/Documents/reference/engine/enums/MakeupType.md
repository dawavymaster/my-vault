---
title: MakeupType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/MakeupType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MakeupType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MakeupType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/MakeupType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The category of makeup asset applied to an avatar through a
[MakeupDescription](../classes/MakeupDescription.md).


`MakeupType` categorizes the region of the avatar face that a
[MakeupDescription](../classes/MakeupDescription.md) targets. Each `MakeupDescription` child of a
[HumanoidDescription](../classes/HumanoidDescription.md) carries a `MakeupType` that determines which
platform asset type is used when loading and compositing the makeup layer.
Multiple layers of the same type can be stacked; their compositing order is
controlled by [MakeupDescription.Order](../classes/MakeupDescription.md). Makeup is only supported on R15
characters with [MeshPart](../classes/MeshPart.md) heads.


## Items

### Face

Makeup asset applied broadly across the face, such as blush or foundation;
the default value of [MakeupDescription.MakeupType](../classes/MakeupDescription.md).


**Value:** 0

### Lip

Makeup asset targeting the lip area, such as lipstick or lip gloss.


**Value:** 1

### Eye

Makeup asset targeting the eye region, such as eyeshadow or eyeliner.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: VRScaling — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VRScaling.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRScaling.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VRScaling

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRScaling.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether [VRService](../classes/VRService.md) automatically adjusts the perceived scale
of the world in VR to match the player's avatar size.


`VRScaling` is used by the [VRService.AutomaticScaling](../classes/VRService.md) property to
determine how the engine scales the player's view in VR. When set to
[VRScaling.World](VRScaling.md), the engine automatically adjusts
[Camera.HeadScale](../classes/Camera.md) so that the scale of the world matches the player's
avatar height, preserving immersion when avatars differ in size. When set to
[VRScaling.Off](VRScaling.md), no automatic adjustment is made and you can set
[Camera.HeadScale](../classes/Camera.md) manually to control the perceived world scale.


## Items

### World

Adjusts [Camera.HeadScale](../classes/Camera.md) so that the world in VR is seen from the
avatar's perspective.


**Value:** 0

### Off

Disables VR automatic scaling; set [Camera.HeadScale](../classes/Camera.md) manually if
needed.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: VRControllerModelMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VRControllerModelMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRControllerModelMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VRControllerModelMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRControllerModelMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls whether and how the player's VR hand controller models are rendered
in an experience.


`VRControllerModelMode` is used by the [VRService.ControllerModels](../classes/VRService.md)
property to determine how the 3D models representing a VR player's hand
controllers are displayed.

The default value of [VRService.ControllerModels](../classes/VRService.md) is
[Transparent](VRControllerModelMode.md).


## Items

### Disabled

The player's VR hand controller models are not rendered.


**Value:** 0

### Transparent

The player's VR hand controller models are rendered with transparency.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

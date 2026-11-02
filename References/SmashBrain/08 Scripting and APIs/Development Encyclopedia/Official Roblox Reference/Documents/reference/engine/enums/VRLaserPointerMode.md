---
title: VRLaserPointerMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/VRLaserPointerMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRLaserPointerMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# VRLaserPointerMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/VRLaserPointerMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies the display mode of the VR laser pointer used to interact with the
user interface.


Specifies the display mode of the laser pointer that a VR player uses to
interact with the user interface. This enum is the type of
[VRService.LaserPointer](../classes/VRService.md), which defaults to
[Pointer](VRLaserPointerMode.md).


## Items

### Disabled

The laser pointer is hidden and no pointer is rendered for any VR hand.


**Value:** 0

### Pointer

A single laser pointer is shown for the primary VR hand; this is the
default value of [VRService.LaserPointer](../classes/VRService.md).


**Value:** 1

### DualPointer

A laser pointer is shown for each VR hand simultaneously.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: UIDragDetectorResponseStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/UIDragDetectorResponseStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorResponseStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# UIDragDetectorResponseStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/UIDragDetectorResponseStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes how the clicked [GuiObject](../classes/GuiObject.md) will be treated once the desired
motion has been calculated.


Describes how the clicked [GuiObject](../classes/GuiObject.md) will be treated once the desired
motion has been calculated.


## Items

### Offset

Move by the [Offset](../datatypes/UDim.md) values of the detector's
parent's [GuiObject.Position](../classes/GuiObject.md) value.


**Value:** 0

### Scale

Move by the [Scale](../datatypes/UDim.md) values of the detector's parent's
[GuiObject.Position](../classes/GuiObject.md) value.


**Value:** 1

### CustomOffset

The UI element will not move at all, but the [Offset](../datatypes/UDim.md)
values of the detector's [DragUDim2](../classes/UIDragDetector.md) will
still be updated and the detector's events will still fire, allowing you
to respond to drag manipulation however you'd like.


**Value:** 2

### CustomScale

The UI element will not move at all, but the [Scale](../datatypes/UDim.md)
values of the detector's [DragUDim2](../classes/UIDragDetector.md) will
still be updated and the detector's events will still fire, allowing you
to respond to drag manipulation however you'd like.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

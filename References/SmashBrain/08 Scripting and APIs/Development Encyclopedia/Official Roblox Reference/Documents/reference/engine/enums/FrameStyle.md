---
title: FrameStyle — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/FrameStyle.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FrameStyle.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FrameStyle

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/FrameStyle.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to set the style of a [Frame](../classes/Frame.md).


The **FrameStyle** enum is used to set the style of a [Frame](../classes/Frame.md).


## Items

### Custom

Uses the frame's [GuiObject.BackgroundColor3](../classes/GuiObject.md),
[GuiObject.BorderColor3](../classes/GuiObject.md), and
[GuiObject.BackgroundTransparency](../classes/GuiObject.md) properties to determine the
frame's appearance. It has no padding; elements with the position
[UDim2.new(0, 0, 0, 0)](../datatypes/UDim2.md) will appear at the frame's top-left
corner.


**Value:** 0

### ChatBlue

Causes the frame to appear similar to a [Dialog](../classes/Dialog.md) with its
[Tone](../classes/Dialog.md) property set to [DialogTone.Neutral](DialogTone.md). Like
**ChatGreen** and **ChatRed**, this has a padding of fifteen pixels on all
sides.


**Value:** 1

### RobloxSquare

Causes the frame to appear as a translucent dark gray rectangle with a
padding of five pixels on all sides.


**Value:** 2

### RobloxRound

Causes the frame to appear as a translucent dark gray rectangle with
rounded edges. Like **RobloxSquare**, this has a padding of five pixels on
all sides.


**Value:** 3

### ChatGreen

Causes the frame to appear similar to a [Dialog](../classes/Dialog.md) with its
[Tone](../classes/Dialog.md) property set to [DialogTone.Friendly](DialogTone.md). Like
**ChatBlue** and **ChatRed**, this has a padding of fifteen pixels on all
sides.


**Value:** 4

### ChatRed

Causes the frame to appear similar to a [Dialog](../classes/Dialog.md) with its
[Tone](../classes/Dialog.md) property set to [DialogTone.Enemy](DialogTone.md). Like
**ChatBlue** and **ChatGreen**, this has a padding of fifteen pixels on
all sides.


**Value:** 5

### DropShadow

Causes the frame to appear as a translucent gray rectangle with blurred
sides. The blur is more apparent on the bottom edge. It has a padding of
eight pixels on all sides.


**Value:** 6

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

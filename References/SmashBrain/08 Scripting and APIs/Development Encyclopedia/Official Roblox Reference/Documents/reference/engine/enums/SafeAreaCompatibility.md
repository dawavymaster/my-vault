---
title: SafeAreaCompatibility — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/SafeAreaCompatibility.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SafeAreaCompatibility.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SafeAreaCompatibility

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/SafeAreaCompatibility.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes how descendants of a [ScreenGui](../classes/ScreenGui.md) adapt to screens with
cutouts.


This enum describes the automatic compatibility transformations that apply to
descendant "fullscreen" [GuiObjects](../classes/GuiObject.md) of a [ScreenGui](../classes/ScreenGui.md) on
displays with screen cutouts.


## Items

### None

Do not apply compatibility transformations to any descendants of the
[ScreenGui](../classes/ScreenGui.md).


**Value:** 0

### FullscreenExtension

If the total area of any descendant [GuiObject](../classes/GuiObject.md) within the
[ScreenGui](../classes/ScreenGui.md) (including any applied border or [UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke.md%29)
covers the device's safe area both horizontally and vertically, its
background area will be expanded to cover the fullscreen area. This
expansion does **not** affect the size or position of the descendant's
**content**, except in the case of [ImageLabel](../classes/ImageLabel.md),
[ImageButton](../classes/ImageButton.md), or [VideoFrame](../classes/VideoFrame.md) where the image/video is
considered part of the background and will be expanded to fullscreen.

Note that this option is intended to automatically improve the appearance
of UI that was authored for screens without any cutouts. However, it's
recommended that you avoid fullscreen extensions for new work; instead,
use the [ScreenInsets](../classes/ScreenGui.md) property to specify
which insets should be respected for different
[ScreenGuis](../classes/ScreenGui.md).


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)

---
title: ScreenGui — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ScreenGui.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScreenGui

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Primary container of on-screen 2D user interface elements.


[ScreenGui](ScreenGui.md) is a storage container for 2D [GuiObjects](GuiObject.md)
displayed on the user's screen. A [ScreenGui](ScreenGui.md) only shows if parented to
a player's [PlayerGui](PlayerGui.md); parenting a [ScreenGui](ScreenGui.md) to
[StarterGui](StarterGui.md) ensures it clones into each player's [PlayerGui](PlayerGui.md) when
they join the experience and their character first spawns. See
[On‑Screen UI Containers](../../../ui/on-screen-containers.md) for further
details.

[Upstream media: Example ScreenGui with various GuiObject children, including a Frame, TextLabel, TextBox, and ImageButton.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/ui/ui-objects/ScreenGui-Example.jpg)

For performance improvements, the appearance of a [ScreenGui](ScreenGui.md) is cached
until one of the following events occurs:

- A descendant is added to or removed from it.
- A property of a descendant changes.
- A property of the [ScreenGui](ScreenGui.md) itself changes.

If any of these events occur, the [ScreenGui](ScreenGui.md) appearance is recomputed
on the next frame it gets rendered.


**Inherits:** [LayerCollector](LayerCollector.md)

**Descendants:** [GuiMain](GuiMain.md)

**Memory Category:** Instances

## Properties

### ScreenGui.ClipToDeviceSafeArea

Whether to clip the contents of this [ScreenGui](ScreenGui.md) to the device's
safe area.


If this property is `true`, all [GuiObject](GuiObject.md) descendants of the
[ScreenGui](ScreenGui.md) will be clipped to the device's safe area (see
[ScreenInsets](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets.md%29). The default is `true` to maintain backwards
compatibility of UI that is intentionally hidden offscreen, such as
objects that slide into view from a screen edge when they're needed.

[Upstream media: Mobile device showing UI button clipped by device safe
area](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/ScreenGui/ClipToDeviceSafeArea-True.png)

If this property is `false`, [GuiObject](GuiObject.md) descendants will **not** be
clipped to the device's safe area and may be obscured by the camera notch
or other screen cutouts.

[Upstream media: Mobile device showing UI button overflowing device safe
area, obscured by screen camera notch](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/ScreenGui/ClipToDeviceSafeArea-False.png)

Note that this property will be ignored if you set
[ScreenInsets](ScreenGui.md) to [None](../enums/ScreenInsets.md),
as doing so implies that you intentionally want to disregard the device's
safe insets.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenGui.DisplayOrder

Controls the Z-index order in which multiple [ScreenGui](ScreenGui.md) containers
are drawn.


This property controls the Z-index order in which multiple
[ScreenGui](ScreenGui.md) containers are drawn. Those with a higher
[DisplayOrder](ScreenGui.md) will be drawn on top of those
with a lower value.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenGui.IgnoreGuiInset

Determines whether the [ScreenGui](ScreenGui.md) overflows into the range of
Roblox's core UI elements.


If this property is `false` (default),
[ScreenInsets](ScreenGui.md) is set to
[CoreUISafeInsets](../enums/ScreenInsets.md), effectively keeping its bounds below
the Roblox top bar core UI.

If this property is changed to `true` and
[ScreenInsets](ScreenGui.md) is currently set to
[CoreUISafeInsets](../enums/ScreenInsets.md),
[ScreenInsets](ScreenGui.md) will be set to
[DeviceSafeInsets](../enums/ScreenInsets.md).

See [ScreenInsets](ScreenGui.md) for details on how screen
insets affect the contents of a [ScreenGui](ScreenGui.md).


**Type:** boolean

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### ScreenGui.SafeAreaCompatibility

Specifies whether automatic UI compatibility transformations are applied
to descendant "fullscreen" [GuiObjects](GuiObject.md) on displays with
screen cutouts.


This property specifies whether automatic UI compatibility transformations
are applied to descendant "fullscreen" [GuiObjects](GuiObject.md) of the
[ScreenGui](ScreenGui.md) on displays with screen cutouts. Eligibility occurs if
the total area of the descendant [GuiObject](GuiObject.md) (including any applied
border or [UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke.md%29) covers the device's safe area both
horizontally and vertically. See the [SafeAreaCompatibility](../enums/SafeAreaCompatibility.md) enum
reference for details.

The default value is [FullscreenExtension](../enums/SafeAreaCompatibility.md) in
order to automatically improve the appearance of UI that was authored for
screens without any cutouts. However, it's recommended that you avoid
fullscreen extensions for new work; instead, use the
[ScreenInsets](ScreenGui.md) property to specify which
insets should be respected for different [ScreenGui](ScreenGui.md) containers.

Note that descendant UI objects will continue to be clipped by the
device's safe area if
[ClipToDeviceSafeArea](ScreenGui.md) is set to
`true`.


**Type:** SafeAreaCompatibility

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenGui.ScreenInsets

Controls the safe area insets that are applied to the contents of the
[ScreenGui](ScreenGui.md).


This property controls the safe area insets that are applied to the
contents of the [ScreenGui](ScreenGui.md).

The default of [CoreUISafeInsets](../enums/ScreenInsets.md) keeps all descendant
[GuiObjects](GuiObject.md) inside the core UI safe area, clear of the
Roblox top bar buttons and other screen cutouts like the device's camera
notch.

[Upstream media: Mobile device showing UI buttons inside core UI safe area](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/ScreenInsets/CoreUISafeInsets.png)

If you set this property to [None](../enums/ScreenInsets.md), UI objects may be
obscured behind core UI objects or device cutouts like the camera notch.
As a result, you should only use [None](../enums/ScreenInsets.md) for a
[ScreenGui](ScreenGui.md) that contains noninteractive content like background
images.

See
[On-Screen UI Containers](../../../ui/on-screen-containers.md#screen-insets)
for alternative examples.


**Type:** ScreenInsets

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#screengui) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

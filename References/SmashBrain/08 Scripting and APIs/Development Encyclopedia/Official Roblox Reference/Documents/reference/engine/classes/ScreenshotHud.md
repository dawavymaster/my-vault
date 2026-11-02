---
title: ScreenshotHud — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ScreenshotHud.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenshotHud.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ScreenshotHud

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenshotHud.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A 2D user interface that allows users to capture and save screenshots to their
local device.


The [ScreenshotHud](ScreenshotHud.md) is a 2D user interface that allows users to capture
and save screenshots to their local device. It consists of the following UI
elements:

- An overlay containing the experience name and Roblox branding. These remain
  on screen when a screenshot is taken, although the experience name can be
  disabled through the [ScreenshotHud.ExperienceNameOverlayEnabled](ScreenshotHud.md)
  property.
- A camera button that hides all UI except for the overlay and takes a
  screenshot.
- A close button that closes the [ScreenshotHud](ScreenshotHud.md).

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/ScreenshotHud/Diagram.jpg)


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

**Code Samples:** ["ScreenshotHud"]

## Properties

### ScreenshotHud.CameraButtonIcon

Asset ID of the icon used for the camera button.


Asset ID of the icon used for the camera button.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.CameraButtonIconContent

The image content used as the icon for the camera button.


The image [Content](../datatypes/Content.md) used as the icon for the camera button on the
[ScreenshotHud](ScreenshotHud.md). This is the [Content](../datatypes/Content.md)-type equivalent of
the legacy [ScreenshotHud.CameraButtonIcon](ScreenshotHud.md) property and supports
asset URIs. When set, the camera button displays the specified image
instead of the default icon.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.CameraButtonPosition

Screen location of the camera button.


Screen location of the camera button.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.CloseButtonPosition

Screen location of the close button.


Screen location of the close button.


**Type:** UDim2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.CloseWhenScreenshotTaken

Whether the [ScreenshotHud](ScreenshotHud.md) closes automatically when a screenshot
is taken.


Determines whether the [ScreenshotHud](ScreenshotHud.md) closes automatically when a
screenshot is taken.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.ExperienceNameOverlayEnabled

Whether the experience name in the overlay is enabled.


Determines whether the experience name in the overlay is enabled.


**Type:** boolean

**Tags:** ["Hidden", "Deprecated"]

**Deprecation Message:** This property is deprecated. Do not use it for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.HideCoreGuiForCaptures

Whether Roblox's core GUI is hidden while a screenshot is captured.


Determines whether Roblox's core GUI is hidden while a screenshot is
captured through the [ScreenshotHud](ScreenshotHud.md). Defaults to `true`, so any
enabled [CoreGuiType](../enums/CoreGuiType.md) elements are hidden for the duration of the
capture and restored afterward. A saved capture is only flagged as
GUI-free when both this property and
[ScreenshotHud.HidePlayerGuiForCaptures](ScreenshotHud.md) are enabled.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.HidePlayerGuiForCaptures

Whether the local player's GUI is hidden while a screenshot is captured.


Determines whether the local player's GUI is hidden while a screenshot is
captured through the [ScreenshotHud](ScreenshotHud.md). Defaults to `true`, so any
enabled [ScreenGui](ScreenGui.md) instances under the
[Players.LocalPlayer](Players.md)'s [PlayerGui](PlayerGui.md) are hidden for the
duration of the capture and restored afterward. A saved capture is only
flagged as GUI-free when both this property and
[ScreenshotHud.HideCoreGuiForCaptures](ScreenshotHud.md) are enabled.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.OverlayFont

[Font](../datatypes/Font.md) used for the experience name in the overlay.


The [Font](../datatypes/Font.md) used for the experience name in the overlay.


**Type:** Enum.Font

**Tags:** ["Hidden", "Deprecated"]

**Deprecation Message:** This property is deprecated. Do not use it for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.UsernameOverlayEnabled

Has no effect.


Currently has no effect.


**Type:** boolean

**Tags:** ["Hidden", "Deprecated"]

**Deprecation Message:** This property is deprecated. Do not use it for new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ScreenshotHud.Visible

Determines whether the [ScreenshotHud](ScreenshotHud.md) is visible.


Determines whether the [ScreenshotHud](ScreenshotHud.md) is visible.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#screenshothud) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

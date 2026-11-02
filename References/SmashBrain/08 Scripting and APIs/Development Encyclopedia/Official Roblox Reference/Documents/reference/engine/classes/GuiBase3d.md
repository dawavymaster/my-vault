---
title: GuiBase3d — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/GuiBase3d.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase3d.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# GuiBase3d

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/GuiBase3d.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class for 3D GUI elements that are rendered in the world.


An abstract class for 3D GUI elements that are rendered in the world.


**Inherits:** [GuiBase](GuiBase.md)

**Descendants:** [FloorWire](FloorWire.md), [InstanceAdornment](InstanceAdornment.md), [PVAdornment](PVAdornment.md), [PartAdornment](PartAdornment.md), [SelectionLasso](SelectionLasso.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### GuiBase3d.Color

Sets the color of a GUI object.


Sets the color of a GUI object.


**Type:** BrickColor

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property has been deprecated in favor of `Class.GuiBase3d.Color3`,
which allows for greater color customization and should be used in new
work instead.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### GuiBase3d.Color3

Sets the color of this [GuiBase3d](GuiBase3d.md) object.


Sets the color of this [GuiBase3d](GuiBase3d.md) object.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase3d.Transparency

Sets the transparency of this [GuiBase3d](GuiBase3d.md) object.


Sets the transparency of this [GuiBase3d](GuiBase3d.md) object, where `1` is
invisible and `0` is fully visible.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### GuiBase3d.Visible

Determines whether this [GuiBase3d](GuiBase3d.md) object and its descendants will
be displayed.


Determines whether this [GuiBase3d](GuiBase3d.md) object and its descendants will
be displayed.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#guibase3d) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

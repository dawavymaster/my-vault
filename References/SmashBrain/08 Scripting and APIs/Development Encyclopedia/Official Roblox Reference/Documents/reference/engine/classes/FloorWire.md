---
title: FloorWire — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FloorWire.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FloorWire.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FloorWire

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FloorWire.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A FloorWire attempts to make a wire from two of its properties:
[FloorWire.From](FloorWire.md) and [FloorWire.From](FloorWire.md), which both need to be set
to a [BasePart](BasePart.md).


A FloorWire attempts to make a wire from two of its properties:
[FloorWire.From](FloorWire.md) and [FloorWire.To](FloorWire.md), which both need to be set to
a [BasePart](BasePart.md). It sometimes goes through bricks but the majority of the
time it works fine. It starts at From's center and goes to To's center. Which
side of each one it goes into depends on the BaseParts's positions. It chooses
the fastest route.


**Inherits:** [GuiBase3d](GuiBase3d.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new work.


**Memory Category:** Instances

## Properties

### FloorWire.CycleOffset

A decimal number between 0 and 1, through which you can control how far
all of the decals are along the wire.


A decimal number between 0 and 1, through which you can control how far
all of the decals are along the wire.


**Type:** float

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### FloorWire.From

The object that the FloorWire travels from.


The object that the FloorWire travels from.


**Type:** BasePart

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### FloorWire.StudsBetweenTextures

The number of studs between each FloorWire segment.


The number of studs between each FloorWire segment.


**Type:** float

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### FloorWire.Texture

Sets the texture to be displayed on the FloorWire.


Sets the texture to be displayed on the FloorWire.


**Type:** ContentId

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### FloorWire.TextureSize

Sets the size of the texture used with the FloorWire.


Sets the size of the texture used with the FloorWire.


**Type:** Vector2

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### FloorWire.To

The object that the FloorWire travels to.


The object that the FloorWire travels to.


**Type:** BasePart

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### FloorWire.Velocity

The speed that the textures flow along the wire.


The speed that the textures flow along the wire.


**Type:** float

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### FloorWire.WireRadius

The radius of the wire.


The radius of the wire.


**Type:** float

**Deprecation Message:** The FloorWire object has been deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#floorwire) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

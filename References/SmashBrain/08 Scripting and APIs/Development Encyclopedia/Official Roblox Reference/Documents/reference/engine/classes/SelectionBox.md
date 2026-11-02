---
title: SelectionBox — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SelectionBox.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionBox.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelectionBox

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionBox.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Renders a 3D box around its [Adornee](PVAdornment.md).


`SelectionBox` renders a 3D box around its [Adornee](PVAdornment.md)
when it is a descendant of the [Workspace](Workspace.md) or anywhere where GUI objects
are rendered. The box's geometry consists of rectangular prisms forming an
outline/wireframe in addition to a surface for each of its faces.
`SelectionBox` does not capture any form of input; it is solely a visual
effect.

For an outline/fill overlay effect which covers non‑primitive geometry such as
that of a [MeshPart](MeshPart.md), see [Highlight](Highlight.md).


**Inherits:** [InstanceAdornment](InstanceAdornment.md)

**Memory Category:** Instances

## Properties

### SelectionBox.LineThickness

Determines the thickness of the boxes outlines, in studs.


`LineThickness` determines the thickness of the box's outlines, measured
in studs. If set to `0`, the outline will not be visible at all.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### SelectionBox.SurfaceColor

A [BrickColor](../datatypes/BrickColor.md) version of
[SurfaceColor3](SelectionBox.md).


A [BrickColor](../datatypes/BrickColor.md) version of
[SurfaceColor3](SelectionBox.md).


**Type:** BrickColor

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated in favor of
`Class.SelectionBox.SurfaceColor3|SurfaceColor3` which uses the more
precise `Datatype.Color3` data type instead of a `Datatype.BrickColor`
used by this property.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic", "UI"]

### SelectionBox.SurfaceColor3

Determines the color of the box's surfaces.


`SurfaceColor3` determines the color of the box's surfaces.

See also [Color3](SelectionBox.md), a property of the superclass
[GuiBase3d](GuiBase3d.md) which controls the color of the outline rather than the
surface faces.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### SelectionBox.SurfaceTransparency

Determines the transparency of the box's surfaces.


`SurfaceTransparency` determines the transparency of the box's surfaces,
similar to the way [BasePart.Transparency](BasePart.md) works. By default, this
property is `1` which causes the surfaces to be invisible.

See also [Transparency](SelectionBox.md), a property of the
superclass [GuiBase3d](GuiBase3d.md) which controls the transparency of the
outline rather than the surfaces.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#selectionbox) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

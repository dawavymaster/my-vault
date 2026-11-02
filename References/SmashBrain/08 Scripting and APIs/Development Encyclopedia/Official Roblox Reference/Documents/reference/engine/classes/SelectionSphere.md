---
title: SelectionSphere — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SelectionSphere.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionSphere.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SelectionSphere

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SelectionSphere.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Renders a 3D sphere around its [Adornee](PVAdornment.md).


`SelectionSphere` renders a 3D sphere around its
[Adornee](PVAdornment.md) when it is a descendant of the
[Workspace](Workspace.md) or anywhere where GUI objects are rendered. The sphere's
geometry consists of a ring/outline in addition to a surface.
`SelectionSphere` does not capture any form of input; it is solely a visual
effect.

For an outline/fill overlay effect which covers non‑primitive geometry such as
that of a [MeshPart](MeshPart.md), see [Highlight](Highlight.md).


**Inherits:** [PVAdornment](PVAdornment.md)

**Memory Category:** Instances

## Properties

### SelectionSphere.SurfaceColor

A [BrickColor](../datatypes/BrickColor.md) version of
[SurfaceColor3](SelectionBox.md).


A [BrickColor](../datatypes/BrickColor.md) version of
[SurfaceColor3](SelectionBox.md).


**Type:** BrickColor

**Tags:** ["Hidden", "NotReplicated", "Deprecated"]

**Deprecation Message:** This property is deprecated in favor of
`Class.SelectionSphere.SurfaceColor3|SurfaceColor3` which uses the more
precise `Datatype.Color3` data type instead of a `Datatype.BrickColor`
used by this property.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic", "UI"]

### SelectionSphere.SurfaceColor3

Determines the color of the sphere's surface.


`SurfaceColor3` determines the color of the sphere's surface.

See also [Color3](SelectionSphere.md), a property of the
superclass [GuiBase3d](GuiBase3d.md) which controls the color of the outline
rather than the surface faces.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### SelectionSphere.SurfaceTransparency

Determines the transparency of the sphere's surface.


`SurfaceTransparency` determines the transparency of the sphere's surface,
similar to the way [BasePart.Transparency](BasePart.md) works. By default, this
property is `1` which causes the surfaces to be invisible.

See also [Transparency](SelectionSphere.md), a property of
the superclass [GuiBase3d](GuiBase3d.md) which controls the transparency of the
outline rather than the surface.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#selectionsphere) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

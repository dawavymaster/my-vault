---
title: CylinderHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CylinderHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CylinderHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CylinderHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A cylinder-shaped handle that can be adorned to a [BasePart](BasePart.md).


`CylinderHandleAdornment` is a cylinder-shaped handle that can be adorned to a
[BasePart](BasePart.md). If parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md), handles can listen to input events for purposes such as
making dragger tools.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

## Properties

### CylinderHandleAdornment.Angle

Angle of the cylinder handle as in a "pie slice" sector.


The angle of the cylinder handle as in a "pie slice" sector. For example,
if set to `90`, a quarter cylinder will render instead of a full cylinder.
This property can be combined with
[InnerRadius](CylinderHandleAdornment.md) to render a sector
of a hollow cylinder.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### CylinderHandleAdornment.Height

Height of the cylinder adornment.


The height of the cylinder adornment in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### CylinderHandleAdornment.InnerRadius

Inner radius with which to render a hollow cylinder.


The inner radius with which to render a hollow cylinder, in studs. For
example, if [Radius](CylinderHandleAdornment.md) is `2` and
`InnerRadius` is `1`, the adornment will be a hollow cylinder with a "wall
thickness" of 1 stud. This property can be combined with
[Angle](CylinderHandleAdornment.md) to render a sector of a hollow
cylinder.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### CylinderHandleAdornment.Radius

Radius of the cylinder adornment.


The radius of the cylinder adornment in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### CylinderHandleAdornment.Shading

Determines how the cylinder adornment is shaded and whether it draws
through geometry that would otherwise occlude it.


`Shading` selects the material and render pass used to draw the cylinder,
using a value of the [AdornShading](../enums/AdornShading.md) enum. It defaults to
[Default](../enums/AdornShading.md), which draws the cylinder unlit and occluded
by scene geometry like an ordinary world object.

[Shaded](../enums/AdornShading.md) and [XRayShaded](../enums/AdornShading.md) light the
cylinder with the scene's lighting instead of drawing it unlit, while
[XRay](../enums/AdornShading.md) and [XRayShaded](../enums/AdornShading.md) draw the
cylinder through geometry that would otherwise occlude it.
[AlwaysOnTop](../enums/AdornShading.md) draws the cylinder on top of everything
else with no depth testing.

The legacy [HandleAdornment.AlwaysOnTop](HandleAdornment.md) property only takes effect
while `Shading` is [Default](../enums/AdornShading.md); any other `Shading` value
determines the render pass on its own.


**Type:** AdornShading

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#cylinderhandleadornment) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

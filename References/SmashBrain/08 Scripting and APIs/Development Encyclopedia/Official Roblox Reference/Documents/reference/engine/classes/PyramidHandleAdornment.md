---
title: PyramidHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/PyramidHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PyramidHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PyramidHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PyramidHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A pyramid-shaped handle that can be adorned to a [BasePart](BasePart.md).


`PyramidHandleAdornment` is a pyramid-shaped handle that can be adorned to a
[BasePart](BasePart.md). If parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md), handles can listen to input events for purposes such as
making dragger tools.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

## Properties

### PyramidHandleAdornment.Height

Height of the pyramid adornment.


The height of the pyramid adornment in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### PyramidHandleAdornment.Shading

The [AdornShading](../enums/AdornShading.md) mode that controls shading and whether the pyramid
draws through occluding geometry.


An [AdornShading](../enums/AdornShading.md) value that selects the material and render pass
used to draw the pyramid. Defaults to [Default](../enums/AdornShading.md), which
draws the pyramid unlit and occluded by scene geometry like an ordinary
world object.

[Shaded](../enums/AdornShading.md) and [XRayShaded](../enums/AdornShading.md) light the
pyramid with the scene's lighting instead of drawing it unlit, while
[XRay](../enums/AdornShading.md) and [XRayShaded](../enums/AdornShading.md) draw the
pyramid through geometry that would otherwise occlude it.
[AlwaysOnTop](../enums/AdornShading.md) draws the pyramid on top of everything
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

### PyramidHandleAdornment.Sides

Number of sides for the pyramid adornment.


The number of sides for the pyramid adornment. Default is `4`, minimum is
`3`, and maximum is `32`.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### PyramidHandleAdornment.Size

Size of the pyramid adornment's base.


The size of the pyramid adornment's base in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20N-P.md#pyramidhandleadornment) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

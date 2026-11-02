---
title: BoxHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BoxHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BoxHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BoxHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BoxHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A box-shaped handle that can be adorned to a [BasePart](BasePart.md).


`BoxHandleAdornment` is a box-shaped handle that can be adorned to a
[BasePart](BasePart.md). If parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md), handles can listen to input events for purposes such as
making dragger tools.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

## Properties

### BoxHandleAdornment.Shading

Determines how the box adornment is shaded and whether it draws through
geometry that would otherwise occlude it.


`Shading` selects the material and render pass used to draw the box, using
a value of the [AdornShading](../enums/AdornShading.md) enum. It defaults to
[Default](../enums/AdornShading.md), which draws the box unlit and occluded by
scene geometry like an ordinary world object.

[Shaded](../enums/AdornShading.md) and [XRayShaded](../enums/AdornShading.md) light the
box with the scene's lighting instead of drawing it unlit, while
[XRay](../enums/AdornShading.md) and [XRayShaded](../enums/AdornShading.md) draw the box
through geometry that would otherwise occlude it.
[AlwaysOnTop](../enums/AdornShading.md) draws the box on top of everything else
with no depth testing.

The legacy [HandleAdornment.AlwaysOnTop](HandleAdornment.md) property only takes effect
while `Shading` is [Default](../enums/AdornShading.md); any other `Shading` value
determines the render pass on its own.


**Type:** AdornShading

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### BoxHandleAdornment.Size

Size of the adornment.


The size of the adornment in studs.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#boxhandleadornment) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

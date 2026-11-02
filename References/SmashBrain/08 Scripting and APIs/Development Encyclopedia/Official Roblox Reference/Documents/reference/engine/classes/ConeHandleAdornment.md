---
title: ConeHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ConeHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConeHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ConeHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ConeHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A cone-shaped handle that can be adorned to a [BasePart](BasePart.md).


`ConeHandleAdornment` is a cone-shaped handle that can be adorned to a
[BasePart](BasePart.md). If parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md), handles can listen to input events for purposes such as
making dragger tools.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

## Properties

### ConeHandleAdornment.Height

Height of the cone adornment.


The height of the cone adornment in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### ConeHandleAdornment.Hollow

Determines whether the cone is drawn as a hollow shell rather than a
solid, capped cone.


When `Hollow` is `true`, the cone is drawn as an open shell without its
base cap; when `false`, the default, it is drawn as a solid, capped cone.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### ConeHandleAdornment.Radius

Radius of the cone adornment.


The radius of the cone adornment in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### ConeHandleAdornment.Shading

Determines how the cone adornment is shaded and whether it draws through
geometry that would otherwise occlude it.


Selects the material and render pass used to draw the cone via
[AdornShading](../enums/AdornShading.md). Defaults to [Default](../enums/AdornShading.md), which draws
the cone unlit and occluded by scene geometry.

[Shaded](../enums/AdornShading.md) and [XRayShaded](../enums/AdornShading.md) light the
cone with the scene's lighting. [XRay](../enums/AdornShading.md) and
[XRayShaded](../enums/AdornShading.md) draw through occluding geometry.
[AlwaysOnTop](../enums/AdornShading.md) draws on top of everything with no depth
testing.

The legacy [HandleAdornment.AlwaysOnTop](HandleAdornment.md) property only applies while
`Shading` is [Default](../enums/AdornShading.md); any other value controls the
render pass on its own.


**Type:** AdornShading

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#conehandleadornment) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

---
title: SphereHandleAdornment — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SphereHandleAdornment.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SphereHandleAdornment.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SphereHandleAdornment

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SphereHandleAdornment.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A sphere-shaped handle that can be adorned to a [BasePart](BasePart.md).


`SphereHandleAdornment` is a sphere-shaped handle that can be adorned to a
[BasePart](BasePart.md). If parented to a player's [PlayerGui](PlayerGui.md) or the
[CoreGui](CoreGui.md), handles can listen to input events for purposes such as
making dragger tools.


**Inherits:** [HandleAdornment](HandleAdornment.md)

**Memory Category:** Instances

## Properties

### SphereHandleAdornment.Radius

Radius of the sphere adornment.


The radius of the sphere adornment in studs.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

### SphereHandleAdornment.Shading

Determines how the sphere adornment is shaded and whether it draws through
geometry that would otherwise occlude it.


`Shading` selects the material and render pass used to draw the sphere,
via [AdornShading](../enums/AdornShading.md). It defaults to [AdornShading.Default](../enums/AdornShading.md), which
draws the sphere unlit and occluded by scene geometry like an ordinary
world object.

[AdornShading.Shaded](../enums/AdornShading.md) and [AdornShading.XRayShaded](../enums/AdornShading.md) light the
sphere with the scene's lighting instead of drawing it unlit, while
[AdornShading.XRay](../enums/AdornShading.md) and [AdornShading.XRayShaded](../enums/AdornShading.md) draw the
sphere through geometry that would otherwise occlude it.
[AdornShading.AlwaysOnTop](../enums/AdornShading.md) draws the sphere on top of everything else
with no depth testing.

The legacy [HandleAdornment.AlwaysOnTop](HandleAdornment.md) property only takes effect
while `Shading` is [AdornShading.Default](../enums/AdornShading.md); any other `Shading` value
determines the render pass on its own.


**Type:** AdornShading

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#spherehandleadornment) — 1 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

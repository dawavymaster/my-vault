---
title: ViewportFrame — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ViewportFrame.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ViewportFrame.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ViewportFrame

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ViewportFrame.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

[GuiObject](GuiObject.md) that renders 3D objects inside its bounds.


`ViewportFrame` is a [GuiObject](GuiObject.md) that renders 3D objects inside its
bounds, offering a way to display 3D objects in a 2D space like a
[ScreenGui](ScreenGui.md). This object has the following caveats:

- No shadows or
  [post-processing](../../../environment/post-processing-effects.md) effects
  are rendered.

- [Material.Neon](../enums/Material.md) and [Material.Glass](../enums/Material.md) materials render at the
  lowest quality.

- Nested [GuiObjects](GuiObject.md) aren't supported.

- By default, lighting inside a `ViewportFrame` acts as if
  [Lighting.EnvironmentSpecularScale](Lighting.md) and
  [Lighting.EnvironmentDiffuseScale](Lighting.md) are both set to `0`, so properties
  that rely on these fields, such as [SurfaceAppearance.MetalnessMap](SurfaceAppearance.md),
  may look different.

- This object can use a [Sky](Sky.md) child as a cubemap for reflections, in
  which case only the [Sky](Sky.md) object's six `Skybox[…]` properties are
  used. Assuming these properties are valid, lighting inside the
  `ViewportFrame` acts similarly to if
  [Lighting.EnvironmentSpecularScale](Lighting.md) and
  [Lighting.EnvironmentDiffuseScale](Lighting.md) are both set to `1`. For details,
  see [here](../../../ui/viewport-frames.md).


**Inherits:** [GuiObject](GuiObject.md)

**Memory Category:** Gui

**Code Samples:** ["viewportframe---create-gui", "viewportframe---control-camera"]

## Properties

### ViewportFrame.Ambient

The lighting hue applied to the area within the `ViewportFrame`.


This property determines the lighting hue applied to the area within the
`ViewportFrame`. Defaults to

[Color3.fromRGB(200, 200, 200)](../datatypes/Color3.md)

(ghost grey).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ViewportFrame.CurrentCamera

[Camera](Camera.md) that is used to render children objects.


[Camera](Camera.md) instance that is used to render children objects. Defaults
to `nil`.

The [Camera](Camera.md) object does not replicate so the
[ViewportFrame.CurrentCamera](ViewportFrame.md) won't replicate either. When you set
this property, [Camera.CFrame](Camera.md) and [Camera.FieldOfView](Camera.md) will
be saved and replicate with the `ViewportFrame` internally so the client
can render the frame without a [Camera](Camera.md) object.


**Type:** Camera

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["UI"]

### ViewportFrame.ImageColor3

Determines how the rendered viewport image will be colorized.


This property determines how the rendered viewport image will be
colorized, allowing you to change the color without directly modifying the
rendered object. The default colorization value is 
[Color3.new(1, 1, 1)](../datatypes/Color3.md)
 (white) at which
no color modification occurs.

See also [ImageTransparency](ViewportFrame.md) which
determines the transparency of the rendered image.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ViewportFrame.ImageTransparency

Determines the transparency of the rendered viewport image.


This property determines the transparency of the rendered viewport image,
allowing you to change the transparency without directly modifying the
rendered object. A value of `0` (default) is completely opaque and a value
of `1` is completely transparent (invisible).

See also [ImageColor3](ViewportFrame.md) which determines
how the rendered image will be colorized.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Image

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ViewportFrame.LightColor

The color of the emitted light.


The color of the emitted light. Defaults to

[Color3.fromRGB(140, 140, 140)](../datatypes/Color3.md)

(silver).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

### ViewportFrame.LightDirection

A [Vector3](../datatypes/Vector3.md) representing the direction of the light source.


A [Vector3](../datatypes/Vector3.md) representing the direction of the light source from
position 
`(0, 0, 0)`
. Defaults to

[Vector3.new(-1, -1, -1)](../datatypes/Vector3.md)
.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["UI"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#viewportframe) — 6 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

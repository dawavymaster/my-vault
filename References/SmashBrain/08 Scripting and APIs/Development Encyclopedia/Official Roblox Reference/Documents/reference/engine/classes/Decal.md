---
title: Decal — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Decal.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Decal.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Decal

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Decal.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Applies an image texture to a face of a parent [BasePart](BasePart.md).


The [Decal](Decal.md) object applies an image texture to a face of a parent
[BasePart](BasePart.md). The affected face is dependent on the
[Face](Decal.md) property, and the size of the decal is dependent on
the size of the face.

The applied image texture is determined by its
[ColorMapContent](Decal.md) property. For details on how to
upload images, see
[asset management](../../../projects/assets/index.md#asset-management).

For more information, review
[textures and decals](../../../parts/textures-decals.md). See also:

- [Texture](Texture.md) for repeating surface images.
- [MeshPart.TextureContent](MeshPart.md) to apply an image texture to a
  [MeshPart](MeshPart.md).
- [SurfaceGui](SurfaceGui.md) to apply an [ImageLabel](ImageLabel.md) or [ImageButton](ImageButton.md) to
  an in-experience 3D object.


**Inherits:** [FaceInstance](FaceInstance.md)

**Descendants:** [Texture](Texture.md)

**Memory Category:** GraphicsTexture

**Code Samples:** ["Changing-Decal-Texture", "Fading-Decal"]

## Properties

### Decal.AutoLocalize

When set to `true`, the decal's image asset is eligible for automatic
localization capture.


When set to `true`, the decal's image asset is eligible for automatic
localization through the Automatic Asset Capture system. The
[LocalizationService](LocalizationService.md) uses this property to determine whether the
decal's [ColorMapContent](Decal.md) should be captured
and potentially replaced with a localized version.

This property only applies to non-PBR decals. If any PBR maps
([NormalMapContent](Decal.md),
[RoughnessMapContent](Decal.md), or
[MetalnessMapContent](https://create.roblox.com/docs/reference/engine/classes/Decal.md%29) are set, automatic
localization capture is suppressed to avoid inconsistent rendering.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Localization

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.Color3

The [Color3](../datatypes/Color3.md) tint of the [Decal](Decal.md).


The [Color3](../datatypes/Color3.md) tint of the [Decal](Decal.md). Note that this property
only sets the **tint** of the decal rather than the color; unless the
image associated with the [Decal](Decal.md) was originally pure white, then
the color cannot be freely changed using this property.


**Code Samples:** ["Decal-Color3"]

**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.ColorMap

Content ID that determines the color and opacity of the surface.


This property takes a content ID to determine the color and opacity of the
surface. This texture is sometimes called the **albedo** texture.


**Type:** ContentId

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Decal.ColorMapContent

[Content](../datatypes/Content.md) object that determines the color and opacity of the
surface.


This property takes a [Content](../datatypes/Content.md) object to determine the color and
opacity of the surface. This texture is sometimes called the **albedo**
texture.


**Type:** Content

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Decal.LocalTransparencyModifier

Acts as a multiplier for the decal's
[Transparency](Decal.md) property. The effects are only
visible to the local player.


Acts as a multiplier for the decal's
[Transparency](Decal.md) property. The effect is only
visible to the [LocalPlayer](Players.md) and will not
replicate to the server.

When this property is set to `1`, the [Decal](Decal.md) will be completely
invisible regardless of its original transparency. When it is set to `0`,
the decal's rendered transparency will match the
[Transparency](Decal.md) value.


**Type:** float

**Tags:** ["Hidden", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### Decal.MetalnessMap

Content ID that determines the metalness map of the surface.


This property takes a content ID that determines the metalness map applied
to the surface. A metalness map controls how metallic the surface appears
at each point, blending between a dielectric (non-metal) and a metallic
response to light. It defaults to an empty content, in which case no
metalness map is applied.

Assigning a normal, roughness, or metalness map makes the [Decal](Decal.md) a
physically based rendering (PBR) surface. To assign this map from a
[Content](../datatypes/Content.md) object, use
[MetalnessMapContent](Decal.md).


**Type:** ContentId

**Tags:** ["Hidden"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.MetalnessMapContent

[Content](../datatypes/Content.md) object that determines the metalness map of the
surface.


This property takes a [Content](../datatypes/Content.md) object that determines the
metalness map applied to the surface. A metalness map controls how
metallic the surface appears at each point, blending between a dielectric
(non-metal) and a metallic response to light. It defaults to an empty
content, in which case no metalness map is applied.

Assigning a normal, roughness, or metalness map makes the [Decal](Decal.md) a
physically based rendering (PBR) surface.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.NormalMap

Content ID that determines the normal map of the surface.


This property takes a content ID that determines the normal map applied to
the surface. A normal map perturbs the surface normals used in lighting
calculations, adding the appearance of fine detail such as bumps and
grooves without changing the underlying geometry. It defaults to an empty
content, in which case no normal map is applied.

Assigning a normal, roughness, or metalness map makes the [Decal](Decal.md) a
physically based rendering (PBR) surface. To assign this map from a
[Content](../datatypes/Content.md) object, use
[NormalMapContent](Decal.md).


**Type:** ContentId

**Tags:** ["Hidden"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.NormalMapContent

[Content](../datatypes/Content.md) object that determines the normal map of the surface.


This property takes a [Content](../datatypes/Content.md) object that determines the normal
map applied to the surface. A normal map perturbs the surface normals used
in lighting calculations, adding the appearance of fine detail such as
bumps and grooves without changing the underlying geometry. It defaults to
an empty content, in which case no normal map is applied.

Assigning a normal, roughness, or metalness map makes the [Decal](Decal.md) a
physically based rendering (PBR) surface.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.Rotation

Rotates the decal texture.


This property controls the rotation angle of the decal texture in degrees.
Rotation is applied to the UV coordinates in the clockwise direction.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.RoughnessMap

Content ID that determines the roughness map of the surface.


This property takes a content ID that determines the roughness map applied
to the surface. A roughness map controls how rough or smooth the surface
appears at each point, which in turn determines how sharp or blurry its
reflections are. It defaults to an empty content, in which case no
roughness map is applied.

Assigning a normal, roughness, or metalness map makes the [Decal](Decal.md) a
physically based rendering (PBR) surface. To assign this map from a
[Content](../datatypes/Content.md) object, use
[RoughnessMapContent](Decal.md).


**Type:** ContentId

**Tags:** ["Hidden"]

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.RoughnessMapContent

[Content](../datatypes/Content.md) object that determines the roughness map of the
surface.


This property takes a [Content](../datatypes/Content.md) object that determines the
roughness map applied to the surface. A roughness map controls how rough
or smooth the surface appears at each point, which in turn determines how
sharp or blurry its reflections are. It defaults to an empty content, in
which case no roughness map is applied.

Assigning a normal, roughness, or metalness map makes the [Decal](Decal.md) a
physically based rendering (PBR) surface.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.Shiny

Deprecated property that previously set the shininess of the decal.


This property dictates how shiny the decal is. It takes a value between
`0` and `1`, where `1` is "fully shiny."


**Type:** float

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This non-functional property is deprecated and should not be used in new
work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Decal.Specular

Deprecated property that previously set the specularity of the decal.


Sets the specularity, which is how the surface responds to light being
shined on it.


**Type:** float

**Tags:** ["NotReplicated", "Deprecated"]

**Deprecation Message:** This property no longer functions correctly and is deprecated. It should
not be used in new work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["Basic"]

### Decal.Texture

The content ID of the image to be applied by the [Decal](Decal.md).


The content ID of the image to be applied by the [Decal](Decal.md).


**Type:** ContentId

**Deprecation Message:** This property has been deprecated. Use
`Class.Decal.ColorMapContent|ColorMapContent` for future work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.TextureContent

The texture content displayed by the [Decal](Decal.md).


The texture content displayed by the [Decal](Decal.md). Supports
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableImage](EditableImage.md) objects.


**Type:** Content

**Deprecation Message:** This property has been deprecated. Use
`Class.Decal.ColorMapContent|ColorMapContent` for future work.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.TexturePackContent

Engine-managed [Content](../datatypes/Content.md) that stores the compressed runtime
texture-pack data for PBR decals.


Managed by the engine and not accessible from scripts. A
[Content](../datatypes/Content.md) that holds the decal's compressed runtime texture data.
When the [Decal](Decal.md) is a physically based rendering (PBR) surface, the
engine packs its color, normal, roughness, and metalness maps into a
single texture-pack asset and references it here. Defaults to an empty
content.


**Type:** Content

**Security:** {"read": "RobloxEngineSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.Transparency

Determines the transparency of the [Decal](Decal.md).


Determines the transparency of the [Decal](Decal.md) with `0` being completely
opaque and `1` completely transparent.

Note that
[LocalTransparencyModifier](Decal.md) acts as
a **multiplier** for this transparency level and should be used when the
transparency of the decal is likely to be changed by another script.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.UVOffset

Shifts the UV coordinates by adding an offset before texture mapping.


This property controls the UV coordinate translation. The
[X](../datatypes/Vector2.md) value (**U**&nbsp;offset) and
[Y](../datatypes/Vector2.md) value (**V**&nbsp;offset) are added to every
corresponding UV coordinate during texture mapping.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.UVScale

Stretches or compresses the UV coordinates by multiplying a scale factor.


This property controls the scale applied to the horizontal and vertical
coordinates. The [X](../datatypes/Vector2.md) value (**U**&nbsp;scale) and
[Y](../datatypes/Vector2.md) value (**V**&nbsp;scale) are multiplied by every
corresponding UV coordinate during texture mapping.


**Type:** Vector2

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Decal.ZIndex

Determines the rendering order when multiple decals are assigned the same
face.


This property determines the order in which decals on the same
[Face](Decal.md) of a [BasePart](BasePart.md) are rendered. Lower values
are rendered first, so a decal with a higher `ZIndex` renders on top of
those with a lower `ZIndex`.

If you're unsure whether you'll need to layer a decal between two
already-existing decals in the future, use larger separations between
`ZIndex` values such as `10` or `100` to ensure space for future decals
between.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#decal) — 20 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

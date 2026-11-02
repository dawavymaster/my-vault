---
title: SurfaceAppearance — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SurfaceAppearance.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceAppearance.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SurfaceAppearance

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SurfaceAppearance.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that allows developers to override the appearance of a MeshPart with
advanced graphics options.


**SurfaceAppearance** objects let you override the appearance of a
[MeshPart](MeshPart.md) with advanced graphics options. Most notably, it can apply a
set of **Physically‑Based Rendering** (PBR) texture images, or maps, on a
single object. Combining multiple texture maps can more accurately simulate
color, roughness, and reflectivity in any lighting environment and can enhance
the visual elements of your assets and environment; see
[PBR Textures](../../../art/modeling/surface-appearance.md) for more details.



[Upstream media: A realistic leafy bush](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-1.jpg)
[Upstream media: A realistic mossy rock](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/surface-appearance/SurfaceAppearance-Example-3.jpg)



Appearance of this object on a [MeshPart](MeshPart.md) depends on the user's device
and graphics quality level. For best results, you may want to preview your
content with different quality level settings.

Note that most [SurfaceAppearance](SurfaceAppearance.md) properties cannot be modified by
scripts, as the necessary pre-processing is usually too expensive during
runtime.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### SurfaceAppearance.AlphaMode

Determines how the alpha channel of the [SurfaceAppearance.ColorMap](SurfaceAppearance.md)
is used.


This property determines how the alpha channel of the
[SurfaceAppearance.ColorMap](SurfaceAppearance.md) is used.

When set to [Transparency](../enums/AlphaMode.md) and the
[MeshPart.Transparency](MeshPart.md) is set to `0`, opaque pixels in the
[ColorMap](SurfaceAppearance.md) will render as completely
opaque in the 3D scene. This combination works better with depth-based
effects and occlusion.

When set to [Transparency](../enums/AlphaMode.md) and the
[MeshPart.Transparency](MeshPart.md) is set to at least `0.02`, a different
blending method is used that can better represent smooth transparency
gradients and soft edges. This combination does not support all effects
and occlusion may not be perfect.

See [here](../../../art/modeling/surface-appearance.md#alpha-modes) for
more information.


**Type:** AlphaMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.Color

Applies a tint to your existing colormap. Set directly with color picker
or programmatically with [Color3](../datatypes/Color3.md).


Applies a tint to your existing colormap. Set directly with color picker
or programmatically with [Color3](../datatypes/Color3.md).


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.ColorMap

Determines the color and opacity of the surface.


This property determines the color and opacity of the surface. This
texture is sometimes called the **albedo** texture. The alpha channel of
this texture controls its opacity, which behaves differently based on the
[SurfaceAppearance.AlphaMode](SurfaceAppearance.md) setting.

See [here](../../../art/modeling/surface-appearance.md#color-albedo) for
more information.


**Type:** ContentId

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.ColorMapContent

[Content](../datatypes/Content.md) object that determines the color and opacity of the
surface.


A [Content](../datatypes/Content.md) that determines the color and opacity of the surface
(sometimes called the **albedo** texture). The content can hold an
[asset URI](../../../projects/assets/index.md#asset-uris) or a reference
to an [EditableImage](EditableImage.md) object.

The alpha channel of the texture controls its opacity, which behaves
differently based on the [SurfaceAppearance.AlphaMode](SurfaceAppearance.md) setting. It
defaults to an empty content, in which case no color map is applied.
Assigning an [EditableImage](EditableImage.md) is useful for dynamically generating or
modifying textures at runtime, such as in avatar customization and other
in-experience content creation workflows.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.EmissiveMaskContent

Determines the emissivity across the surface.


This property determines the apparent emissivity across the surface. An
emissive mask is a grayscale image where black pixels correspond to no
emissivity, and white pixels correspond to full emissivity.

The emissive contribution gets added to total lighting contribution across
the surface, and the sum gets multiplied by the albedo texture, which
would be sampled from [ColorMap](SurfaceAppearance.md) if
provided.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.EmissiveStrength

Determines the strength of emissive contribution.


This value is a multiplier to control how strong the emissive contribution
is across the surface. If the final contribution of emissives goes beyond
supported dynamic range, it will get clamped; this could result in
emissive contribution appearing all white when using large emissive
strength values. Since this value is a multiplier, the maximum value to
prevent clamping depends on all of the other contributing values,
including [EmissiveTint](SurfaceAppearance.md),
[ColorMap](SurfaceAppearance.md) and combined lighting
contribution.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.EmissiveTint

Determines the tinting color for emissive contribution.


This value is an RGB color for tinting emissive contribution.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.MetalnessMap

Determines which parts of the surface are metal or non-metal.


This property determines which parts of the surface are metal or
non-metal. The metalness map is a grayscale image where black pixels
correspond to non-metals and white pixels correspond to metals.

Metals only reflect light the same color as the metal, and they reflect
much more light than non-metals. Most pixels in a metalness map will be
either pure black or pure white, while values in between can be used to
simulate dirt or grunge on top of an underlying metal area.

When [Lighting.EnvironmentSpecularScale](Lighting.md) is 0, metalness has no
effect. For the most realistic reflections, it's recommended to set
[Lighting.EnvironmentSpecularScale](Lighting.md) and
[Lighting.EnvironmentDiffuseScale](Lighting.md) to 1, as well as
[Lighting.Ambient](Lighting.md) and [Lighting.OutdoorAmbient](Lighting.md) to
`(0, 0, 0)`.

See [here](../../../art/modeling/surface-appearance.md#metalness) for more
information.


**Type:** ContentId

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.MetalnessMapContent

[Content](../datatypes/Content.md) object that determines which parts of the surface are
metal or non-metal.


A [Content](../datatypes/Content.md) that determines which parts of the surface are metal
or non-metal. The metalness map is a grayscale image where black pixels
correspond to non-metals and white pixels correspond to metals. The
content can hold an
[asset URI](../../../projects/assets/index.md#asset-uris) or a reference
to an [EditableImage](EditableImage.md) object.

Metals only reflect light the same color as the metal, and they reflect
much more light than non-metals. Most pixels in a metalness map will be
either pure black or pure white, while values in between can be used to
simulate dirt or grunge on top of an underlying metal area.

When [Lighting.EnvironmentSpecularScale](Lighting.md) is 0, metalness has no
effect. Defaults to an empty content, in which case no metalness map is
applied.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.NormalMap

Modifies the lighting of the surface by adding bumps, dents, cracks, and
curves.


This property modifies the lighting of the surface by adding bumps, dents,
cracks, and curves, without adding more polygons. The normal map is an RGB
image that modifies the surface's normal vector used for lighting
calculations. Its **R**, **G**, and **B** channels correspond to the
**X**, **Y**, and **Z** components of the local surface vector
respectively, and byte values of 0 and 255 for each channel correspond
linearly to normal vector components of -1 and 1.016 respectively. This
range is stretched slightly from -1 to 1 so that a byte value of 127 maps
to exactly 0.

The normal vector's **Z** axis is always defined as the direction of the
underlying mesh's normal. A uniform `(127, 127, 255)` image translates to
a completely flat normal map where the normal is everywhere perpendicular
to the mesh surface; this format is referred to as a "tangent space"
normal map. Note that Roblox does not support world space or object space
normal maps.

Incorrectly flipped normal components can make bumps appear like indents.
If you import a normal map and notice the lighting looks off, you may need
to invert the **G** channel of the image. The **X** and **Y** axes of the
tangent space frame correspond to the **X** and **Y** directions in the
image after it's transformed by the mesh UVs. If you view your normal map
in an image editor as if it were displayed on a surface, normals pointing
towards the right side of the screen should appear more red, and normals
pointing towards the top side of your screen should appear more green. The
terms "DirectX format" and "OpenGL format" are sometimes used to describe
whether the **G** channel of the normal map is inverted or not (Roblox
expects the OpenGL format).

Roblox also expects imported meshes to include tangents. Modeling software
may also refer to this as "tangent space" information. If you apply a
normal map and it does not seem to make any visual difference, you may
need to re-export your mesh along with its tangent information from the
modeling software.

See [here](../../../art/modeling/surface-appearance.md#normal) for more
information.


**Type:** ContentId

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.NormalMapContent

[Content](../datatypes/Content.md) object that modifies the lighting of the surface by
adding bumps, dents, cracks, and curves.


A [Content](../datatypes/Content.md) that modifies the lighting of the surface by adding
bumps, dents, cracks, and curves, without adding more polygons. The normal
map is an RGB image that modifies the surface's normal vector used for
lighting calculations, where the **R**, **G**, and **B** channels
correspond to the **X**, **Y**, and **Z** components of the local surface
vector respectively. The content can hold an
[asset URI](../../../projects/assets/index.md#asset-uris) or a reference
to an [EditableImage](EditableImage.md) object.

Roblox expects tangent-space normal maps in the "OpenGL format" (the **G**
channel is not inverted), and imported meshes must include tangent
information. Defaults to an empty content, in which case no normal map is
applied.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.ResampleMode

Selects the texture resampling mode used for the surface's texture maps.


Determines how the surface's texture maps look when they are scaled. When
set to the default [ResamplerMode.Default](../enums/ResamplerMode.md), the textures smooth out
using bilinear filtering when displayed larger or smaller than their size
in texture memory. When set to [Pixelated](../enums/ResamplerMode.md),
the textures preserve the sharp edges of pixels using nearest-neighbor
filtering. Defaults to [ResamplerMode.Default](../enums/ResamplerMode.md).


**Type:** ResamplerMode

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.RoughnessMap

Determines the apparent roughness across the surface.


This property determines the apparent roughness across the surface. The
roughness map is a grayscale image where black pixels correspond to a
maximally smooth surface, and white pixels correspond to a maximally rough
surface.

Note that surface roughness works on a very small scale. Reflections on
smooth surfaces are sharp and concentrated, while reflections on rough
surfaces are more blurry and dispersed.

See [here](../../../art/modeling/surface-appearance.md#roughness) for more
information.


**Type:** ContentId

**Security:** {"read": "PluginSecurity", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.RoughnessMapContent

[Content](../datatypes/Content.md) object that determines the apparent roughness across
the surface.


A [Content](../datatypes/Content.md) that determines the apparent roughness across the
surface. The roughness map is a grayscale image where black pixels
correspond to a maximally smooth surface, and white pixels correspond to a
maximally rough surface. The content can hold an
[asset URI](../../../projects/assets/index.md#asset-uris) or a reference
to an [EditableImage](EditableImage.md) object.

Surface roughness works on a very small scale. Reflections on smooth
surfaces are sharp and concentrated, while reflections on rough surfaces
are more blurry and dispersed. Defaults to an empty content, in which case
no roughness map is applied.


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SurfaceAppearance.TexturePackContent

Engine-managed [Content](../datatypes/Content.md) that stores the compressed runtime
texture data for the surface appearance.


Managed by the engine and not intended to be set directly. A
[Content](../datatypes/Content.md) that holds the compressed runtime texture data for the
surface appearance. It is the backing storage for
[SurfaceAppearance.TexturePack](SurfaceAppearance.md): when the object is published, the
engine bakes its individual texture maps into a single texture pack asset
and stores the resulting reference here.

Requires elevated permissions to read (`RobloxScript` security) and is
writable only by the engine (`RobloxEngine` security). Defaults to an
empty content.


**Type:** Content

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#surfaceappearance) — 13 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->

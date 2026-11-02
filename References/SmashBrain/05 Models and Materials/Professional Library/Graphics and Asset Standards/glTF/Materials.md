---
title: "Materials"
tags: ["graphics-reference", "gltf", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc"
license: "CC-BY-4.0"
---

# Materials

> **Applicability:** Asset-interchange reference; exporter/importer support must be verified in the current tools.

Source: [pinned upstream entry](https://github.com/KhronosGroup/glTF/blob/7cee0fcddd5730e90d488bfb5aa2e52171483dde/specification/2.0/Specification.adoc). Copyright 2013–2026 The Khronos Group Inc. and glTF contributors. Source-markup adaptation under CC-BY-4.0; not an official ratified publication.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

### Overview

glTF defines materials using a common set of parameters that are based on widely used material representations from Physically Based Rendering (PBR). Specifically, glTF uses the metallic-roughness material model. Using this declarative representation of materials enables a glTF file to be rendered consistently across platforms.

### Physically Based Rendering Example
[Source figure: pdfwidth=6in,align=left] — see the pinned upstream document.

A material object describes material parameters that control mesh primitive rendering. Material parameters can be uniform, i.e., with a single value applied to the whole mesh primitive, or texturable, i.e., with parameter values varying across the mesh primitive's surface.

Values of properties that represent texturable material parameters are JSON objects that contain the `index` property that specifies the texture index and the `texCoord` property that specifies the texture coordinate set index used for sampling from that texture. Some texturable parameters include additional parameter-specific properties that affect how the sampled values are applied.

### Metallic-Roughness Material

All parameters related to the metallic-roughness material model are defined under the `pbrMetallicRoughness` object property of a material object.

The base metallic-roughness material model is defined by the following parameters:

* _base color_ - The base color of the material.
* _metalness_ - The metalness of the material; values range from $0.0$ (non-metal) to $1.0$ (metal); see Appendix B for the interpretation of intermediate values.
* _roughness_ - The roughness of the material; values range from $0.0$ (smooth) to $1.0$ (rough).

The base color has two different interpretations depending on the value of metalness. When the material is a metal, the base color is the specific measured reflectance value at normal incidence (F0). For a non-metal, the base color represents the reflected diffuse color of the material. The F0 value for non-metals is fixed to 4% (0.04).

The value for each of these parameters **MAY** be defined using factors and/or textures (e.g., `baseColorTexture` and `baseColorFactor`). If a texture is not given, all respective texture components within this material model have a value of $1.0$. The factor value is a linear multiplier for the corresponding texture components.

**NOTE**
### Example
This example shows a gold-like material defined using only factors.

```json
{
    "materials": [
        {
            "pbrMetallicRoughness": {
                "baseColorFactor": [ 1.000, 0.766, 0.336, 1.0 ],
                "metallicFactor": 1.0,
                "roughnessFactor": 0.0
            }
        }
    ]
}
```

If a mesh primitive specifies a vertex color using the `COLOR_0` attribute semantic name, its per-vertex values are interpolated across topology primitives and used as an extra multiplier for the base color value. Vertex colors that use the `COLOR_0` attribute semantic name are encoded with the linear transfer function, i.e., their values are used as-is.

**NOTE**
### Implementation Note
As defined in the vertex attributes section, all `COLOR_0` components are always in the $[0.0, 1.0]$ range.

The _base color_ texture is represented by the `baseColorTexture` property. The red, green, and blue components of the texture **MUST** be encoded with the piecewise sRGB opto-electronic transfer function. Client implementations **SHOULD** apply the inverse of that function to get linear base color texture values before multiplying them with base color factors or vertex colors. When the texture sampler uses linear filtering, the transfer function **SHOULD** be decoded prior to linear interpolation. The alpha channel, if present, **MUST** be encoded with the linear transfer function.

**NOTE**
### Implementation Note
Graphics APIs usually support dedicated sRGB texture format enums that enable correct transfer function decoding and texture filtering.

**NOTE**
### Example
Let:

- $\langle 0.2, 1.0, 0.7, 1.0 \rangle$ be the base color factor value;
- $\langle 0.7, 0.8, 0.9, 0.5 \rangle$ be the vertex color value interpolated at the current pixel;
- $\langle 64, 124, 231, 255 \rangle$ be the 8-bit value stored in the base color texture for the current pixel; this value is dequantized and decoded to $\langle 0.051, 0.202, 0.799, 1.0 \rangle$.

Then the effective per-pixel base color RGBA value is
\langle 0.2, 1.0, 0.7, 1.0 \rangle \odot \langle 0.7, 0.8, 0.9, 0.5 \rangle \odot \langle 0.051, 0.202, 0.799, 1.0 \rangle =\
\langle 0.00714, 0.1616, 0.50337, 0.5 \rangle

The textures for metalness and roughness parameters are packed together in a single texture represented by the `metallicRoughnessTexture` property. Its green channel contains roughness values and its blue channel contains metalness values. This texture **MUST** be encoded with the linear transfer function. The red and alpha channels are ignored.

**NOTE**
### Example
The following example shows a material that uses two textures.

```json
{
    "materials": [
        {
            "pbrMetallicRoughness": {
                "baseColorTexture": {
                    "index": 0
                },
                "metallicRoughnessTexture": {
                    "index": 1
                }
            }
        }
    ],
    "textures": [
        {
            "source": 0
        },
        {
            "source": 1
        }
    ],
    "images": [
        {
            "uri": "base_color.png"
        },
        {
            "uri": "metallic_roughness.png"
        }
    ]
}
```

Implementations of the bidirectional reflectance distribution function (BRDF) itself **MAY** vary based on device performance and resource constraints. See Appendix B for more details on the BRDF calculations.

### Emissive Parameter

The _emissive_ parameter controls the color and intensity of the light being emitted by the material. This parameter is provided by the `emissiveFactor` and `emissiveTexture` properties.

If the `emissiveTexture` property is not defined, the emissive texture components implicitly have a value of $1.0$.

The red, green, and blue components of the emissive texture **MUST** be encoded with the piecewise sRGB opto-electronic transfer function. Client implementations **SHOULD** apply the inverse of that function to get linear emissive texture values before multiplying them with the factors. When the texture sampler uses linear filtering, the transfer function **SHOULD** be decoded prior to linear interpolation. The alpha channel is ignored.

The units for the multiplicative product of the emissive texture and factor are candela per square meter (**cd / m^2^**), sometimes called _nits_.

**NOTE**
### Implementation Note
Because the value is specified per square meter, it indicates the brightness of any given point along the surface. However, the exact conversion from scene-referred photometric units to the brightness of rendered screen pixels requires knowledge of the camera's exposure settings, which are left as an implementation detail unless otherwise defined by a glTF extension.

Some rendering engines simplify this calculation by assuming that an emissive factor of $1.0$ results in a fully exposed pixel; however, that may not match the authoring intent.

**NOTE**
### Example
This material defines its emissive parameter. Since the default emissive factor component values are zeros, the `emissiveFactor` property has to be defined for the emissive texture to have any effect. All other material parameters use their default values in this example.

```json
{
    "materials": [
        {
            "emissiveFactor": [ 0.2, 0.1, 0.0 ],
            "emissiveTexture": {
                "index": 0
            }
        }
    ]
}
```

### Additional Textures

#### Overview

The material definition also provides for _normal_ and _occlusion_ textures that **MAY** also be used with the metallic-roughness material model as well as other material models, which could be provided via glTF extensions.

**NOTE**
### Example
The following material defines these additional textures. All other material parameters use their default values in this example.

```json
{
    "materials": [
        {
            "normalTexture": {
                "index": 1,
                "texCoord": 0,
                "scale": 2
            },
            "occlusionTexture": {
                "index": 2,
                "texCoord": 1,
                "strength": 0.5
            }
        }
    ]
}
```

#### Normal Texture

The `normalTexture` property defines a tangent space normal texture. The texture encodes XYZ components of a normal vector in tangent space as RGB values.

If the `normalTexture` property is not defined, the material uses surface normal vectors as is.

**NOTE**
This could also be interpreted as an implicit normal texture filled with the $\langle 0.5, 0.5, 1.0 \rangle$ solid RGB values.

The normal texture **MUST** be encoded with the linear transfer function. The alpha channel is ignored.

The sampled RGB values are linearly mapped to XYZ directions as follows: red $[0.0, 1.0]$ to X $[-1.0, +1.0]$, green $[0.0, 1.0]$ to Y $[-1.0, +1.0]$, blue $(0.5, 1.0]$ to Z $(0.0, +1.0]$. Normal textures **SHOULD NOT** contain blue values less than or equal to $0.5$. After mapping RGB values to XYZ directions, the X and Y components are multiplied by the value of the `scale` property of the object that refers to the normal texture.

(\mathit{sampledNormalValue_{rgb}} \cdot 2.0 - 1.0) \odot \langle \mathit{scale}, \mathit{scale}, 1.0 \rangle

Finally, the scaled normal vector is normalized before being used in lighting equations.

#### Occlusion Texture

The `occlusionTexture` property defines an occlusion texture. It indicates areas that would receive less indirect lighting from ambient sources. Direct lighting is not affected.

Client implementations that are capable of computing indirect lighting themselves, e.g., via path tracing, **SHOULD** ignore the occlusion texture.

The occlusion texture **MUST** be encoded with the linear transfer function. The red channel of the texture encodes the occlusion value, where $0.0$ means fully-occluded area (no indirect lighting) and $1.0$ means unoccluded area (full indirect lighting). Other texture channels are ignored.

**NOTE**
### Implementation Note
Since occlusion textures use only the red channel and metallic-roughness textures use only green and blue channels, the `occlusionTexture` and `metallicRoughnessTexture` properties could point to the same texture that packs all three parameters.

The effective occlusion value is computed from the value sampled from the occlusion texture and the value of the `strength` property of the object that refers to the occlusion texture as follows.

1.0 + \mathit{strength} \cdot (\mathit{sampledOcclusionValue} - 1.0)

### Texture Priority

If a client implementation is resource-bound and cannot support all the textures defined, it **SHOULD** support textures in the following priority order. Resource-bound implementations **SHOULD** drop textures from the bottom to the top.

```text
| Texture   | Rendering impact when feature is not supported
| Normal    | Geometry will appear less detailed than authored.
| Occlusion | Model will appear brighter in areas that are intended to be darker.
| Emissive  | Model with lights will not be lit. For example, the headlights of a car model will be off instead of on.
```

### Alpha Coverage

The `alphaMode` property defines how the alpha value is interpreted. The alpha value is taken from the fourth component of the _base color_ for metallic-roughness material model.

`alphaMode` can be one of the following values:

* `OPAQUE` - The rendered output is fully opaque and any alpha value is ignored.
* `MASK` - The rendered output is either fully opaque or fully transparent depending on the alpha value and the specified _alpha cutoff_ value; the exact appearance of the edges **MAY** be subject to implementation-specific techniques such as "`Alpha-to-Coverage`".
**NOTE**
### Note
This mode is used to simulate geometry such as tree leaves or wire fences.
* `BLEND` - The rendered output is combined with the background using the "`over`" operator as described in Compositing digital images.
**NOTE**
### Note
This mode is used to simulate geometry such as gauze cloth or animal fur.

When `alphaMode` is set to `MASK` the `alphaCutoff` property specifies the cutoff threshold. If the alpha value is greater than or equal to the `alphaCutoff` value then it is rendered as fully opaque, otherwise, it is rendered as fully transparent. `alphaCutoff` value is ignored for other modes.

**NOTE**
### Implementation Note for Real-Time Rasterizers
Real-time rasterizers typically use depth buffers and mesh sorting to support alpha modes. The following describe the expected behavior for these types of renderers.

* `OPAQUE` - A depth value is written for every pixel and mesh sorting is not required for correct output.
* `MASK` - A depth value is not written for a pixel that is discarded after the alpha test. A depth value is written for all other pixels. Mesh sorting is not required for correct output.
* `BLEND` - Support for this mode varies. There is no perfect and fast solution that works for all cases. Client implementations should try to achieve the correct blending output for as many situations as possible. Whether depth value is written or whether to sort is up to the implementation. For example, implementations may discard pixels that have zero or close to zero alpha value to avoid sorting issues.

### Double Sided

The `doubleSided` property specifies whether the material is double sided.

When this value is false, back-face culling is enabled, i.e., only front-facing triangles are rendered.

When this value is true, back-face culling is disabled, triangles are rendered from both sides, and the normal vectors of the back-facing triangles are negated.

### Default Material

The default material, used when a mesh does not specify a material, is defined to be a material with no properties specified. All the default values of `material` apply.

**NOTE**
### Implementation Note
This material does not emit light and will be black unless some lighting is present in the scene.

### Point and Line Materials

This specification does not define size or style of non-triangular primitives (such as _points_ or _lines_), and applications **MAY** use various techniques to render these primitives as appropriate. However, the following conventions are **RECOMMENDED** for consistency:

* Points and Lines **SHOULD** have widths of 1px in viewport space.
* Points or Lines with `NORMAL` and `TANGENT` attributes **SHOULD** be rendered with standard lighting including normal textures.
* Points or Lines with `NORMAL` but without `TANGENT` attributes **SHOULD** be rendered with standard lighting but ignoring any normal textures on the material.
* Points or Lines with no `NORMAL` attribute **SHOULD** be rendered without lighting and instead use the sum of the _base color_ value (as defined above, multiplied by `COLOR_0` when present) and the _emissive_ value.

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

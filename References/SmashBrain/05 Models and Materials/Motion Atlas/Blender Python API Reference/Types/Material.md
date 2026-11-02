---
title: "bpy.types.Material"
tags: [blender-api, official-reference, imported-unreviewed]
source_version: "4.4.3"
source_commit: "802179c51ccc68b776e7a2fad23503b961577013"
source_url: "https://docs.blender.org/api/4.4/bpy.types.Material.html"
evidence: "installed-rna-metadata-extracted-unreviewed"
license: "GPL-3.0-or-later"
tested_implementation: false
---

# bpy.types.Material

[Archive index](../INDEX.md) · [Subject route](../Subjects/Materials%20Images%20and%20Textures.md) · [License and attribution](../LICENSE-AND-PROVENANCE.md)

**Version:** Blender 4.4.3, build `802179c51ccc`. **Status:** imported, unreviewed API metadata; no behavior or example execution certification. This is an RNA extraction, not a copy of the published HTML page.

**Official class route:** [Material](https://docs.blender.org/api/4.4/bpy.types.Material.html). The published 4.4 site was inaccessible during acquisition; this link is a reference route, not a claimed page read.

## Type identity

- RNA identifier: `Material`
- Python name exposed in `bpy.types`: `Material`
- RNA display name: Material

Material data-block to define the appearance of geometric objects for rendering

## Structural relationships

RNA base: [ID](ID.md).

Exact literal RNA declaration found in the pinned source (other supporting definitions may be elsewhere):

- [source/blender/makesrna/intern/rna_material.cc:919](https://github.com/blender/blender/blob/802179c51ccc68b776e7a2fad23503b961577013/source/blender/makesrna/intern/rna_material.cc#L919) · [preserved source](../Sources/source/blender/makesrna/intern/rna_material.cc).

## Properties defined at this RNA level

Selection compares member identifiers with the immediate RNA base. Same-name inherited overrides are not expanded by this extractor.

### property surface_render_method

Controls the blending and the compatibility with certain features

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"DITHERED"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `DITHERED` | Dithered | Allows for grayscale hashed transparency, and compatible with render passes and raytracing. Also known as deferred rendering. | 0 |
| `BLENDED` | Blended | Allows for colored transparency, but incompatible with render passes and raytracing. Also known as forward rendering. | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property displacement_method

Method to use for the displacement

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"BUMP"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `BUMP` | Bump Only | Bump mapping to simulate the appearance of displacement | 0 |
| `DISPLACEMENT` | Displacement Only | Use true displacement of surface only, requires fine subdivision | 1 |
| `BOTH` | Displacement and Bump | Combination of true displacement and bump mapping for finer detail | 2 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property blend_method

Blend Mode for Transparent Faces (Deprecated: use 'surface_render_method')

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"OPAQUE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `OPAQUE` | Opaque | Render surface without transparency | 0 |
| `CLIP` | Alpha Clip | Use the alpha threshold to clip the visibility (binary visibility) | 3 |
| `HASHED` | Alpha Hashed | Use noise to dither the binary visibility (works well with multi-samples) | 4 |
| `BLEND` | Alpha Blend | Render polygon transparent, depending on alpha channel of the texture | 5 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property alpha_threshold

A pixel is rendered only if its alpha value is above this threshold

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.5`
- `default_array`: `[]`

### property use_transparency_overlap

Render multiple transparent layers (may introduce transparency sorting problems)

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property show_transparent_back

Render multiple transparent layers (may introduce transparency sorting problems) (Deprecated: use 'use_tranparency_overlap')

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_backface_culling

Use back face culling to hide the back side of faces

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_backface_culling_shadow

Use back face culling when casting shadows

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_backface_culling_lightprobe_volume

Consider material single sided for light probe volume capture. Additionally helps rejecting probes inside the object to avoid light leaks.

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_transparent_shadow

Use transparent shadows for this material if it contains a Transparent BSDF, disabling will render faster but not give accurate shadows

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `true`
- `default_array`: `[]`

### property use_raytrace_refraction

Use raytracing to determine transmitted color instead of using only light probes. This prevents the surface from contributing to the lighting of surfaces not using this setting.

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_screen_refraction

Use raytracing to determine transmitted color instead of using only light probes. This prevents the surface from contributing to the lighting of surfaces not using this setting. Deprecated: use 'use_raytrace_refraction'.

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property use_sss_translucency

Add translucency effect to subsurface (Deprecated)

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property refraction_depth

Approximate the thickness of the object to compute two refraction events (0 is disabled) (Deprecated)

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property thickness_mode

Approximation used to model the light interactions inside the object

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"SPHERE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `SPHERE` | Sphere | Approximate the object as a sphere whose diameter is equal to the thickness defined by the node tree | 0 |
| `SLAB` | Slab | Approximate the object as an infinite slab of thickness defined by the node tree | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_thickness_from_shadow

Use the shadow maps from shadow casting lights to refine the thickness defined by the material node tree

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property volume_intersection_method

Determines which inner part of the mesh will produce volumetric effect

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"FAST"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `FAST` | Fast | Each face is considered as a medium interface. Gives correct results for manifold geometry that contains no inner parts. | 0 |
| `ACCURATE` | Accurate | Faces are considered as medium interface only when they have different consecutive facing. Gives correct results as long as the max ray depth is not exceeded. Have significant memory overhead compared to the fast method. | 1 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property max_vertex_displacement

The max distance a vertex can be displaced. Displacements over this threshold may cause visibility issues.

- `type`: `"FLOAT"`
- `subtype`: `"DISTANCE"`
- `unit`: `"LENGTH"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `3.4028234663852886e+38`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property preview_render_type

Type of preview render

- `type`: `"ENUM"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `default`: `"SPHERE"`

Static enum items exposed in this process:

| Identifier | Label | Description | Numeric value |
|---|---|---|---|
| `FLAT` | Flat | Flat XY plane | 0 |
| `SPHERE` | Sphere | Sphere | 1 |
| `CUBE` | Cube | Cube | 2 |
| `HAIR` | Hair | Hair strands | 10 |
| `SHADERBALL` | Shader Ball | Shader ball | 3 |
| `CLOTH` | Cloth | Cloth | 12 |
| `FLUID` | Fluid | Fluid | 13 |

Static items exposed by RNA; dynamic context-dependent items may be absent.

### property use_preview_world

Use the current world background to light the preview render

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property pass_index

Index number for the "Material Index" render pass

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `32767`
- `soft_min`: `0`
- `soft_max`: `32767`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property node_tree

Node tree for node based materials

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [NodeTree](NodeTree.md)

### property use_nodes

Use shader nodes to render the material

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property animation_data

Animation data for this data-block

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [AnimData](AnimData.md)

### property texture_paint_images

Texture images used for texture painting

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [Image](Image.md)

### property texture_paint_slots

Texture slots defining the mapping and influence of textures

- `type`: `"COLLECTION"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [TexPaintSlot](TexPaintSlot.md)

### property paint_active_slot

Index of active texture paint slot

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `32767`
- `soft_min`: `0`
- `soft_max`: `32767`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property paint_clone_slot

Index of clone texture paint slot

- `type`: `"INT"`
- `subtype`: `"UNSIGNED"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `32767`
- `soft_min`: `0`
- `soft_max`: `32767`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property diffuse_color

Diffuse color of the material

- `type`: `"FLOAT"`
- `subtype`: `"COLOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `4`
- `array_dimensions`: `[4, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.800000011920929`
- `default_array`: `[0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0]`

### property specular_color

Specular color of the material

- `type`: `"FLOAT"`
- `subtype`: `"COLOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `3`
- `array_dimensions`: `[3, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `1.0`
- `default_array`: `[1.0, 1.0, 1.0]`

### property roughness

Roughness of the material

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.4000000059604645`
- `default_array`: `[]`

### property specular_intensity

How intense (bright) the specular reflection is

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.5`
- `default_array`: `[]`

### property metallic

Amount of mirror reflection for raytrace

- `type`: `"FLOAT"`
- `subtype`: `"FACTOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `1.0`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[]`

### property line_color

Line color used for Freestyle line rendering

- `type`: `"FLOAT"`
- `subtype`: `"COLOR"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `true`
- `array_length`: `4`
- `array_dimensions`: `[4, 0, 0]`
- `hard_min`: `0.0`
- `hard_max`: `3.4028234663852886e+38`
- `soft_min`: `0.0`
- `soft_max`: `1.0`
- `step`: `10.0`
- `precision`: `3`
- `default`: `0.0`
- `default_array`: `[0.0, 0.0, 0.0, 0.0]`

### property line_priority

The line color of a higher priority is used at material boundaries

- `type`: `"INT"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `false`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `hard_min`: `0`
- `hard_max`: `32767`
- `soft_min`: `0`
- `soft_max`: `32767`
- `step`: `1`
- `default`: `0`
- `default_array`: `[]`

### property grease_pencil

Grease Pencil color settings for material

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [MaterialGPencilStyle](MaterialGPencilStyle.md)

### property is_grease_pencil

True if this material has Grease Pencil data

- `type`: `"BOOLEAN"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `true`
- `is_array`: `false`
- `array_length`: `0`
- `array_dimensions`: `[0, 0, 0]`
- `default`: `false`
- `default_array`: `[]`

### property lineart

Line Art settings for material

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [MaterialLineArt](MaterialLineArt.md)

### property cycles

Cycles material settings

- `type`: `"POINTER"`
- `subtype`: `"NONE"`
- `unit`: `"NONE"`
- `is_readonly`: `true`
- `is_required`: `false`
- `is_never_none`: `false`
- `is_output`: `false`
- `is_enum_flag`: `false`
- `is_animatable`: `false`
- Referenced RNA type: [CyclesMaterialSettings](https://docs.blender.org/api/4.4/bpy.types.CyclesMaterialSettings.html) (not archived as a standalone type)

## Functions defined at this RNA level

No additional functions are defined at this RNA level. See inherited members below.

## Inherited member routes


Inherited properties:

- [ID](ID.md): `asset_data`, `id_type`, `is_editable`, `is_embedded_data`, `is_evaluated`, `is_library_indirect`, `is_missing`, `is_runtime_data`, `library`, `library_weak_reference`, `name`, `name_full`, `original`, `override_library`, `preview`, `session_uid`, `tag`, `use_extra_user`, `use_fake_user`, `users`.

Inherited functions:

- [ID](ID.md): `animation_data_clear`, `animation_data_create`, `asset_clear`, `asset_generate_preview`, `asset_mark`, `copy`, `evaluated_get`, `make_local`, `override_create`, `override_hierarchy_create`, `preview_ensure`, `rename`, `update_tag`, `user_clear`, `user_of_id`, `user_remap`.

## Typed usage links

These are actual RNA pointer/collection or function-parameter relationships, not inferred conceptual associations.

- [BlendData](BlendData.md) — property `materials`.
- [BlendDataMaterials](BlendDataMaterials.md) — function `create_gpencil_data`.
- [BlendDataMaterials](BlendDataMaterials.md) — function `new`.
- [BlendDataMaterials](BlendDataMaterials.md) — function `remove`.
- [BlendDataMaterials](BlendDataMaterials.md) — function `remove_gpencil_data`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `material`.
- [BrushGpencilSettings](BrushGpencilSettings.md) — property `material_alt`.
- [Curve](Curve.md) — property `materials`.
- [Curves](Curves.md) — property `materials`.
- [GeometryNodeInputMaterial](GeometryNodeInputMaterial.md) — property `material`.
- [GreasePencilArrayModifier](GreasePencilArrayModifier.md) — property `material_filter`.
- [GreasePencilBuildModifier](GreasePencilBuildModifier.md) — property `material_filter`.
- [GreasePencilColorModifier](GreasePencilColorModifier.md) — property `material_filter`.
- [GreasePencilDashModifierData](GreasePencilDashModifierData.md) — property `material_filter`.
- [GreasePencilEnvelopeModifier](GreasePencilEnvelopeModifier.md) — property `material_filter`.
- [GreasePencilHookModifier](GreasePencilHookModifier.md) — property `material_filter`.
- [GreasePencilLatticeModifier](GreasePencilLatticeModifier.md) — property `material_filter`.
- [GreasePencilLengthModifier](GreasePencilLengthModifier.md) — property `material_filter`.
- [GreasePencilLineartModifier](GreasePencilLineartModifier.md) — property `target_material`.
- [GreasePencilMirrorModifier](GreasePencilMirrorModifier.md) — property `material_filter`.
- [GreasePencilMultiplyModifier](GreasePencilMultiplyModifier.md) — property `material_filter`.
- [GreasePencilNoiseModifier](GreasePencilNoiseModifier.md) — property `material_filter`.
- [GreasePencilOffsetModifier](GreasePencilOffsetModifier.md) — property `material_filter`.
- [GreasePencilOpacityModifier](GreasePencilOpacityModifier.md) — property `material_filter`.
- [GreasePencilOutlineModifier](GreasePencilOutlineModifier.md) — property `material_filter`.
- [GreasePencilOutlineModifier](GreasePencilOutlineModifier.md) — property `outline_material`.
- [GreasePencilShrinkwrapModifier](GreasePencilShrinkwrapModifier.md) — property `material_filter`.
- [GreasePencilSimplifyModifier](GreasePencilSimplifyModifier.md) — property `material_filter`.
- [GreasePencilSmoothModifier](GreasePencilSmoothModifier.md) — property `material_filter`.
- [GreasePencilSubdivModifier](GreasePencilSubdivModifier.md) — property `material_filter`.
- [GreasePencilTextureModifier](GreasePencilTextureModifier.md) — property `material_filter`.
- [GreasePencilThickModifierData](GreasePencilThickModifierData.md) — property `material_filter`.
- [GreasePencilTintModifier](GreasePencilTintModifier.md) — property `material_filter`.
- [GreasePencilWeightAngleModifier](GreasePencilWeightAngleModifier.md) — property `material_filter`.
- [GreasePencilWeightProximityModifier](GreasePencilWeightProximityModifier.md) — property `material_filter`.
- [GreasePencilv3](GreasePencilv3.md) — property `materials`.
- [IDMaterials](IDMaterials.md) — function `append`.
- [IDMaterials](IDMaterials.md) — function `pop`.
- [MaterialSlot](MaterialSlot.md) — property `material`.
- [Mesh](Mesh.md) — property `materials`.
- [MetaBall](MetaBall.md) — property `materials`.
- [NodeSocketMaterial](NodeSocketMaterial.md) — property `default_value`.
- [NodeTreeInterfaceSocketMaterial](NodeTreeInterfaceSocketMaterial.md) — property `default_value`.
- [Object](Object.md) — property `active_material`.
- [PointCloud](PointCloud.md) — property `materials`.
- [ViewLayer](ViewLayer.md) — property `material_override`.
- [Volume](Volume.md) — property `materials`.

## Evidence and use limits

Attribution: Blender Authors and the source contributors named in the preserved upstream files. This rearranged metadata reference is offered under GPL-3.0-or-later; original source files retain their individual license notices. See [license and provenance](../LICENSE-AND-PROVENANCE.md).

Descriptions, flags, ranges and static enums are extracted documentation, not proof of runtime success. Dynamic enum items, context-sensitive behavior, Python-defined convenience methods, operator polling, evaluated-data lifetime and third-party add-ons are not fully represented. Use [reading and validation guidance](../READING-AND-VALIDATION.md) before authoring automation.

The raw record for this identifier is retained in [the complete RNA snapshot](../Records/rna-snapshot.json); source/output hashes and exclusions are in [the manifest](../Records/manifest.json).

<!-- studio-capability-member-route -->
## Individually addressable member references

[Documented own members of Material](../../../Capability%20Library/Blender%20Members/Types/Material/INDEX.md) provides symbol-level lookup from the same Blender 4.4.3 RNA snapshot. It does not add tested behavior; sparse entries remain documented on this full type page.
<!-- /studio-capability-member-route -->

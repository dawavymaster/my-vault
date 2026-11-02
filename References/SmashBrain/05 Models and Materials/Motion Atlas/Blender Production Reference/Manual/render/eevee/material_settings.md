---
title: "Materials"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/material_settings.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/material_settings.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/material_settings.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Materials

Section anchor. ^rst-3969f98eeb79c2ed

**See also**
While EEVEE shares the same material node system as Cycles, not all features are supported.
See [Shader nodes limitations](limitations/limitations.md#^rst-0146dca5b9335d14).

Reference anchor: `eevee-materials-thickness`. ^rst-3e908b3e0a68a5de

## Thickness

Section anchor. ^rst-f96dcf1fe6e2c3af

**UI reference**
:Panel:     **Properties → Material → Thickness**
Used to approximate the inner geometry structure of the object without heavy computation.
This is currently used for [Subsurface Scattering](../shader_nodes/shader/sss.md),
[Translucent BSDF](../shader_nodes/shader/translucent.md),
[Refraction BSDF](../shader_nodes/shader/refraction.md), and the nodes containing these effects.

If no value is plugged into the output node,
a default thickness based on the smallest dimension of the object is used.
If a value is connected it will be used as object space thickness (i.e. scaled by object transform).
A value of zero will disable the thickness approximation and treat the object as having only one interface.

This output is only used by the EEVEE render engine.

**Note**
- The thickness is used to skip the inner part of the object.
- Refraction will not refract objects inside the thickness distance.
- Shadow casting object will not cast shadow within the thickness distance.

**Tip**
- For large or compound meshes (e.g. vegetation),
the thickness should be set to the thickness of individual parts (e.g. leaves, grass blades).
- Thickness can be baked to textures or custom attributes for more accurate result.

**See also**
[Thickness Mode](material_settings.md#^rst-9c31faf67dd0f90c) -- controls how the thickness value is used.
## Material Settings

Section anchor. ^rst-ecc0b1170de4604f

**UI reference**
:Panel:     **Properties → Material → Settings**
**Pass Index**
Index number for the *Material Index* [render pass](../layers/passes.md).
This can be used to give a mask to a material which then can be read with
the [ID Mask Node](../../compositing/types/mask/id_mask.md) in the Compositor.

**Note**
[Volume Objects](../../modeling/volumes/introduction.md) do not support the pass index.
## Surface

Section anchor. ^rst-3bda9292c98606e2

Reference anchor: `bpy.types.Material.use_backface_culling`. ^rst-2be6c1133d41c9b3

**Backface Culling**
Backface Culling hides the back side of faces.
This option should be turned on whenever it is possible, as it has an impact on performance.

**Camera**
Use back face culling to hide the back side of the face.

**Shadow**
Use back face culling when casting shadows.

**Light Probe Volume**
Use back face culling when baking [Light Probe Volumes](light_probes/volume.md).
Additionally helps rejecting capture point inside the object to avoid light leaking

Reference anchor: `bpy.types.Material.displacement_method`. ^rst-65499772cf591017

**Displacement**
Controls how the displacement output from the shader node tree is used.

**:Bump Only:**
Use Bump Mapping to simulated the appearance of displacement.
This only modifies the shading normal of the object. Vertex position is not affected.
**:Displacement Only:**
This mode is not supported and falls back to *Displacement and Bump*.
**:Displacement and Bump:**
Combination of true displacement and bump mapping for finer details.
Vertex position is modified.

**Note**
This type of displacement is not precomputed. It has a performance impact multiplied by the
render sample count. However, the evaluation is much faster than doing it using geometry
nodes or a displacement modifier.

**Note**
Displacing flat shaded geometry will split adjacent faces.
This can be worked around by passing the vertex normals as a custom attribute.

Reference anchor: `bpy.types.Material.max_vertex_displacement`. ^rst-fa3d2851a72cd78a

**Max Distance**
The maximum distance a vertex can be displaced when using true displacement,
or that the surface position can be offset in the [Shadow Raycast](../shader_nodes/input/shadow_raycast.md#^rst-f726b73741357c34) node.
Displacements over this threshold may cause visibility issues.
These visibility issues can be observed when the object is out of view at the edge of screen
with parts being displaced inside the view. The object would then disappear because of camera culling.
This can also produce missing shadow updates where the displaced geometry is.

Reference anchor: `bpy.types.Material.use_transparent_shadow`. ^rst-2d70f3145e314804

**Transparent shadows**
Use transparent shadows for this material if it contains a Transparent BSDF.
Disabling will render faster but not give accurate shadows.

Reference anchor: `bpy.types.Material.surface_render_method`. ^rst-0f2f1a57481d8afb

**Render Method**
Controls the blending and the compatibility with certain features.

**:Dithered:**
Allows for grayscale hashed transparency, and compatible with render passes and raytracing.
Also known as deferred rendering.

When using *Dithered* render method, the materials are rendered in layers.
Each layer can only transmit (e.g. refract) light emitted from previous layers.
If no intersection with the layers below exists, the transmissive BSDFs will fallback to light probes.

Reference anchor: `bpy.types.Material.use_raytrace_refraction`. ^rst-74f93bc984d63ac9

**Raytraced Transmission**
Use raytracing to determine transmitted color instead of using only light probes.
This prevents the surface from contributing to the lighting of surfaces not using this setting.

**:Blended:**
Allows the colored transparency, but incompatible with render passes and raytracing.
Also known as forward rendering.

**Sorting Problem**
:class: important
When using *Blended* render method, the order in which the color blending
happens is important as it can change the final output color.
EEVEE does not support per-fragment (pixel) sorting or per-triangle sorting.
Only per-object sorting is available and is automatically done on all
transparent surfaces based on object origin.
Opaque surfaces (i.e. that have no transparency)
will still have correct sorting regardless of the render method.

**Tip**
Face order can be adjusted in edit mode by using
[sort element](../../modeling/meshes/editing/mesh/sort_elements.md) or using a
[geometry node](../../modeling/geometry_nodes/geometry/operations/sort_elements.md).

**Note**
Per-object sorting has a performance cost and having thousands of
objects in a scene will greatly degrade performance.

Reference anchor: `bpy.types.Material.use_transparency_overlap`. ^rst-7e120b14ed1fd8fa

**Transparency Overlap**
If enabled, all transparent fragments will be rendered.
If disabled, only the front-most surface fragments will be rendered.
This option can be disabled to fix sorting issues caused by blending order.
Only available for the *Blended* render method.

Reference anchor: `bpy.types.Material.thickness_mode`. ^rst-9c31faf67dd0f90c

**Thickness**
Determines what model to use to approximate the object geometry.

**:Sphere:**
Approximate the object as a sphere whose diameter is equal to the thickness defined by the node tree.
This is more suited to objects with rounder edges (e.g. a monkey head), and is perfectly suited to spheres.
**:Slab:**
Approximate the object as an infinite slab of thickness defined by the node tree.
This is more suited to very flat or thin objects (e.g. glass panels, grass blades).

Reference anchor: `bpy.types.Material.use_thickness_from_shadow`. ^rst-a1ae380e019ec0d6

**From Shadow**
Use the shadow maps from shadow casting lights to refine the thickness defined by the material node tree.
This takes the minimum thickness between the shadow map and the material node tree value.
This is useful for objects where pre-computation is difficult (e.g. complex meshes), impossible
(e.g. procedural geometry with displacement) or just impractical.
However, this will have a performance impact that scale with the number of render samples.

## Volume

Section anchor. ^rst-d45111a663fb026d

Reference anchor: `bpy.types.Material.volume_intersection_method`. ^rst-3acdf39ee1bd499a

**Intersection**
Determines which inner part of the mesh will produce volumetric effect.

**:Fast:**
Each face is considered as a medium interface. Gives correct results for manifold geometry
that contains no inner part.
**:Accurate:**
Faces are considered as medium interface only when they have different consecutive facing.
Gives correct results as long as the max ray depth is not exceeded. Has significant memory
overhead compared to the fast method.

## Alpha Clip Setup

Section anchor. ^rst-323fba28473de854

When using raytracing with material set to dithered render mode, this can lead to noisy renders around transparent
areas. To make edges clean, it is necessary to quantize alpha value to either 0 or 1. This can be done using greater
than math node.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_eevee_alpha_clip.png).
> Figure option: :align: center
Alpha clip setup

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/material_settings.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/material_settings.html)

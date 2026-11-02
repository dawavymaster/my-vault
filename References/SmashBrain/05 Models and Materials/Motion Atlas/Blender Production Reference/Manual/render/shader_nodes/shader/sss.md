---
title: "Subsurface Scattering"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/sss.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/sss.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/sss.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeSubsurfaceScattering`. ^rst-82b15427b5274c48

# Subsurface Scattering

Section anchor. ^rst-da16d4d487b4e675

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeSubsurfaceScattering.webp).
> Figure option: :align: right
> Figure option: :alt: Subsurface Scattering node.
The *Subsurface Scattering* node is used to add simple subsurface multiple scattering,
for materials such as skin, wax, marble, milk and others. For these materials,
rather than light being reflect directly off the surface, it will penetrate the surface and
bounce around internally before getting absorbed or leaving the surface at a nearby point.

How far the color scatters on average can be configured per RGB color channel. For example,
for skin, red colors scatter further, which gives distinctive red-colored shadows,
and a soft appearance.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Color**
Color of the surface, or physically speaking, the probability that light is reflected for each wavelength.
**Scale**
Global scale factor for the scattering radius.
**Radius**
Average distance that light scatters below the surface.
Higher radius gives a softer appearance, as light bleeds into shadows and through the object.
The scattering distance is specified separately for the RGB channels,
to render materials such as skin where red light scatters deeper.
The X, Y and Z values are mapped to the R, G and B values, respectively.
**IOR **Cycles Only****
Index of refraction for *Subsurface Scattering*.
**Anisotropy **Cycles Only****
Directionality of volume scattering within the subsurface medium. Zero scatters uniformly
in all directions, positive values scatter deeper into the object, and negative
values scatter more backwards.
For example, skin has been measured to have an anisotropy of 0.8.
**Roughness **Cycles Only****
Roughness of the glossy surface surrounding the subsurface volume.
**Normal**
Normal used for shading; if nothing is connected the default shading normal is used.

## Properties

Section anchor. ^rst-bb8bddb70783a01d

**Subsurface Method**
Rendering method to simulate [Subsurface Scattering](../../../glossary/index.md#^rst-cf30243e6a824ea6).

**:Christensen-Burley:**
An approximation to physically-based volume scattering.
This method is less accurate than *Random Walk* however,
in some situations this method will resolve noise faster.
- :Random Walk: **Cycles Only**
Provides accurate results for thin and curved objects.
Random Walk uses true volumetric scattering inside the mesh,
which means that it works best for closed meshes.
Overlapping faces and holes in the mesh can cause problems.
- :Random Walk (Skin): **Cycles Only**
Random walk method optimized for skin rendering. The radius
is automatically adjusted based on the color texture, and
the subsurface entry direction uses a mix of diffuse and
specular transmission with custom [IOR](../../../glossary/index.md#^rst-9fb0504520ef2f91). This tends to retain
greater surface detail and color and matches measured skin
more closely.
- :Random Walk (Legacy): **Cycles Only**
The same as Random Walk, but uses a different mapping from albedo to
scattering parameters. Will be deleted in the future.

## Outputs

Section anchor. ^rst-18813ec3937860bf

**BSSRDF**
BSSRDF (Bidirectional Scattering Surface Reflectance Distribution Function) shader output.

## Examples

Section anchor. ^rst-c1592d658fdfcc61

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_sss_example.jpg).
Random walk subsurface scattering.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/sss.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/sss.html)

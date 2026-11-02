---
title: "Metallic BSDF"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/shader/metallic.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/metallic.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/metallic.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeBsdfMetallic`. ^rst-7297e4e5bbfb07c8

# Metallic BSDF

Section anchor. ^rst-f1033c2ae9f3f386

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeBsdfMetallic.webp).
> Figure option: :align: right
> Figure option: :alt: Metallic BSDF node.
The *Metallic* BSDF (Bidirectional Scattering Distribution Function)
node is used to recreate the appearance of metals.

## Inputs

Section anchor. ^rst-2ed1e4a9e04347c9

### F82 Tint

Section anchor. ^rst-381c59b5216b1f9b

**Base Color**
Color of the material when viewed straight on.

**Edge Tint**
Color of the material when viewed at a 82° angle.

### Physical Conductor

Section anchor. ^rst-556479d78a1f745c

**IOR**
Refractive index per color channel. This is the real part of a complex refractive index,
scientifically denoted as n.

**Extinction**
Extinction coefficients per color channel. This is the imaginary part of a
complex refractive index, scientifically denoted as k.

### Common

Section anchor. ^rst-b5e4eef1a57b651a

**Roughness**
Sharpness of the reflection; perfectly sharp at 0.0 and smoother with higher values.

**Anisotropy **Cycles Only****
Amount of anisotropy. Higher values give elongated highlights along the tangent direction;
negative values give highlights shaped perpendicular to the tangent direction.

**Rotation **Cycles Only****
Rotates the direction of anisotropy, with 1.0 going full circle.

Compared to the *Glossy BSDF* node, the direction of highlight elongation
is rotated by 90°. Add 0.25 to the value to correct.

**Normal**
Normal used for shading; if nothing is connected the default shading normal is used.

**Tangent**
Tangent used for shading; if nothing is connected the default shading tangent is used.

## Properties

Section anchor. ^rst-3eff7efb8f8ab882

**Distribution**
Microfacet distribution to use.

**:GGX:**
GGX microfacet distribution.
**:Multiscatter GGX:**
Takes multiple scattering events between microfacets into account.
This gives more energy conserving results, which would otherwise be visible as excessive darkening.
- :Beckmann: **Cycles Only**
Beckmann microfacet distribution.

**Fresnel Type**
Models for describing the metal's appearance, by specifying the apparent color or the physical IOR.

**:F82 Tint:**
Uses the [Adobe F82-Tint formula ](https://helpx.adobe.com/content/dam/substance-3d/general-knowledge/asm/Adobe%20Standard%20Material%20-%20Technical%20Documentation%20-%20May2023.pdf)
for the metallic fresnel. This allows for artist friendly control of the color near the edge of the
material to simulate a complex IOR.
**:Physical Conductor:**
Accepts Complex IOR measurements from real world metals to replicate a more accurate rendering
of metals than the *F82 Tint* Fresnel type.

Complex IOR values can be found from sources like the
[Physically Based database for CG artists ](https://physicallybased.info/)
and [Refractive Index nk database ](https://refractiveindex.info/).

## Outputs

Section anchor. ^rst-baaae3e1017a0e86

**BSDF**
Standard shader output.

## Examples

Section anchor. ^rst-93d4370d32519566

### F82 Tint

Section anchor. ^rst-c35f6b749f51d21a

**Table — structured rows**
Table option: :widths: 12 22 22 22 22
**Row 1**
**Column 1:**

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_f82-Ti.webp).
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_f82-Al.webp).
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_f82-Cu.webp).
**Column 5:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_f82-Au.webp).
**Row 2**
**Column 1:**
Material
**Column 2:**
Titanium (Default)
**Column 3:**
Aluminum
**Column 4:**
Copper
**Column 5:**
Gold
**Row 3**
**Column 1:**
Base Color
**Column 2:**
0.617, 0.576, 0.540
**Column 3:**
0.911, 0.912, 0.917
**Column 4:**
0.972, 0.694, 0.486
**Column 5:**
1.000, 0.735, 0.353
**Row 4**
**Column 1:**
Edge Tint
**Column 2:**
0.695, 0.726, 0.770
**Column 3:**
0.848, 0.877, 0.916
**Column 4:**
0.961, 0.969, 0.942
**Column 5:**
0.993, 1.000, 1.000

### Physical Conductor

Section anchor. ^rst-58b3b71317110907

**Table — structured rows**
Table option: :widths: 12 22 22 22 22
**Row 1**
**Column 1:**

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_physical-Ti.webp).
**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_physical-Al.webp).
**Column 4:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_physical-Cu.webp).
**Column 5:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_shader_metallic_physical-Au.webp).
**Row 2**
**Column 1:**
Material
**Column 2:**
Titanium (Default)
**Column 3:**
Aluminum
**Column 4:**
Copper
**Column 5:**
Gold
**Row 3**
**Column 1:**
IOR
**Column 2:**
2.757, 2.512, 2.231
**Column 3:**
1.333, 0.945, 0.582
**Column 4:**
0.235, 0.729, 1.369
**Column 5:**
0.000, 0.470, 1.439
**Row 4**
**Column 1:**
Extinction
**Column 2:**
3.867, 3.404, 3.009
**Column 3:**
7.434, 6.340, 5.181
**Column 4:**
5.666, 2.562, 2.227
**Column 5:**
182.6, 2.189, 1.660

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/shader/metallic.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/shader/metallic.html)

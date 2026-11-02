---
title: "Spatial Noise"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/modifiers/geometry/spatial_noise.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/spatial_noise.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/spatial_noise.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../../../README.md) and [full license](../../../../../../../LICENSE.txt).

Reference anchor: `bpy.types.LineStyleGeometryModifier_SpatialNoise`. ^rst-2c62f47e3f497f0a

# Spatial Noise

Section anchor. ^rst-9cf60615b4afb3e7

The *Spatial Noise* modifier adds some spatial noise to the stroke.
Spatial noise displacements are added in the normal direction
(i.e. the direction perpendicular to the tangent line) evaluated at each stroke vertex.

**Amplitude**
How much the noise distorts the stroke.
**Scale**
How wide the noise is along the stroke.
**Octaves**
The level of detail of the noise.
**Smooth**
When enabled, apply some smoothing over the generated noise.
**Pure Random**
When disabled, the next generated random value depends on the previous one;
otherwise they are completely independent. Disabling this setting gives a more "consistent" noise along a stroke.

---

[Reference library index](../../../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/modifiers/geometry/spatial_noise.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/modifiers/geometry/spatial_noise.html)

---
title: "Light Probe Plane"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/light_probes/plane.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/plane.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/plane.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.LightProbePlane`. ^rst-89d7907f40d8817f

# Light Probe Plane

Section anchor. ^rst-061b35472ea60c67

A light probe plane records the light incoming from a single direction for all visible points on a plane.
The specular reflection direction is the only one currently available.

This type of light probe is suited to smooth planar surfaces.

Each visible planar light probe increases the render time as the scene needs to be rendered for
each of them.

Light probe planes only work when the ray tracing method is set to `Screen-Trace`.
When enabled, they accelerate the tracing process and complete the missing data from the screen space ray tracing.

**Note**
Reflections and volumetrics are not supported inside Light probe planes.

## Placement

Section anchor. ^rst-5148a6aee39a5758

If Backface Culling is not enabled, snapping the light probe plane to the planar surface
will effectively capture the underside of the surface.

You can manually move the light probe plane above the surface enough for it to not appear in the capture.
Alternatively you can disable the light probe visibility in the object visibility panel.

## Properties

Section anchor. ^rst-fe07e2dbda87b713

**UI reference**
:Panel:     **Object Data → Probe**
Reference anchor: `bpy.types.LightProbe.influence_distance`. ^rst-e8a34e17a258e2ef

**Distance**
A probe object only influences the lighting of surfaces inside its influence zone.
This influence zone is defined by the distance parameter and the object's scale.

For light probe planes, the influence distance is the distance from the plane.
Only surfaces whose normals are aligned with the Reflection Plane will receive the captured reflection.

Reference anchor: `bpy.types.LightProbe.parallax_distance`. ^rst-101dafbb161e0b90

**Parallax**
Controls the amount of parallax applied to reflections on
[Blended materials](../material_settings.md#^rst-0f2f1a57481d8afb) and
[Shader To RGB evaluation](../../shader_nodes/color/shader_to_rgb.md).

Increasing this value enhances the perceived depth of reflections,
while lower values produce a flatter, less distorted result.

### Capture

Section anchor. ^rst-48679d3f8a2fda3f

**Clipping Offset**
Define how far below the plane the near clip is when capturing the scene.
Increasing this can fix reflection contact problems.

### Viewport Display

Section anchor. ^rst-530977cd07f1026f

**UI reference**
:Panel:     **Object Data → Viewport Display**
**Arrow Size**
Size of the arrow showing the reflection plane normal.

**Capture**
Show the captured reflected image onto a fully reflective plane in the 3D Viewport.

**Influence**
Show the influence bounds in the 3D Viewport.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/plane.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/light_probes/plane.html)

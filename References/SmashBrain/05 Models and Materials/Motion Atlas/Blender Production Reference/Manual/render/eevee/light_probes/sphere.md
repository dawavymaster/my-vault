---
title: "Light Probe Sphere"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/eevee/light_probes/sphere.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/sphere.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/sphere.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.LightProbeSphere`. ^rst-057064dec9b67671

# Light Probe Sphere

Section anchor. ^rst-ead040e2c8ad274d

A light probe sphere records the light incoming from many directions at a single location.

They are used for smooth and semi-rough reflections.
Sphere probes smoothly blend to light probe volume lighting for completely diffuse reflections.

If *Raytracing* is turned on, they are used as a fallback if a ray misses.

**Note**
In both usages, the light probe spheres are shadowed by light probe volume.
This is done in order to reduce light leaking in shadowed areas and reduce the need to
setup more light probe spheres.

Adjusting their resolution is done inside the [Scene data](../scene_settings.md) panel.

The world also has an internal light probe sphere with a resolution that can be adjusted
in the [World data](../world_settings.md) panel.

## Properties

Section anchor. ^rst-d6a311b102b2073b

**UI reference**
:Panel:     **Object Data → Probe**
Reference anchor: `bpy.types.LightProbeSphere.influence_type`. ^rst-1dd84544e0e4582d

**Type**
Shape of the influence volume. Can be set to Sphere or Box.

**Radius / Size**
A probe object only influences the lighting of nearby surfaces.
This influence zone is defined by the size parameter and object scaling.

Reference anchor: `bpy.types.LightProbeSphere.falloff`. ^rst-ef6420882ffa4e3d

**Falloff**
Percentage of the influence distance in which the influence of a probe fades linearly.

### Capture

Section anchor. ^rst-bc93ac29a94bc760

**Note**
In the viewport, capture only happens if an update is detected on the light probe data or position.
For renders, the capture happens at the start of each frame.

Reference anchor: `bpy.types.LightProbeSphere.clip_end`. ^rst-8e5efbf3724c981c

**Clipping Start, End**
Define the near and far clip distances when capturing the scene.

Reference anchor: `bpy.types.LightProbeSphere.use_custom_parallax`. ^rst-911dad6e9079ff13

Reference anchor: `bpy.types.LightProbeSphere.parallax_type`. ^rst-584af698f9ce8cd8

Reference anchor: `bpy.types.LightProbeSphere.parallax_distance`. ^rst-c33e2913fe092385

### Custom Parallax

Section anchor. ^rst-b96df3986a5e0c22

**UI reference**
:Panel:     **Object Data → Custom Parallax**
By default, the influence volume is also the parallax volume.
The parallax volume is a volume on which the recorded light is projected.
It should roughly fit it surrounding area. In some cases it may be better to
adjust the parallax volume without touching the influence parameters.
In this case, enable the *Custom Parallax* and
change the shape and radius of the parallax volume independently.

### Viewport Display

Section anchor. ^rst-e9d8d997069f35fc

**Data**
Show the captured light using a reflective sphere of the given size.

**Clipping**
Show the clipping distance in the 3D Viewport.

**Influence**
Show the influence bounds in the 3D Viewport. The inner sphere is where the falloff starts.

Reference anchor: `bpy.types.LightProbeSphere.show_parallax`. ^rst-48dd0251bbe5e1f8

**Parallax**
Show the *Custom Parallax* shape in the 3D Viewport.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/eevee/light_probes/sphere.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/eevee/light_probes/sphere.html)

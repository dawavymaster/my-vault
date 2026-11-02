---
title: "Startup Scene"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: editors/3dview/startup_scene.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/startup_scene.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/startup_scene.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Startup Scene

Section anchor. ^rst-de862673ace9216f

After closing the [splash screen](../../interface/window_system/splash.md),
the startup scene is displayed in the 3D Viewport (if no other blend-file was loaded).
This startup scene can be [customized](../../interface/window_system/topbar.md#^rst-54b716729db89484).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/editors_3dview_startup-scene_labels.png).
The startup scene.

## Elements

Section anchor. ^rst-a3f01da3a4267138

**Cube**
The gray cube in the center of the scene is a [mesh](../../modeling/meshes/index.md) object.
Its orange outline indicates that it's selected.
The orange dot in the center is its [Origin](../../scene_layout/object/origin.md),
which indicates its precise location.

**Light**
The set of concentric black circles is a [light source](../../render/lights/light_object.md)
illuminating the cube.

**Camera**
The pyramid with a big triangle above it is the [camera](../../render/cameras.md),
which is used as the point of view for rendering.
3D Cursor
The [3D cursor](3d_cursor.md), a cross with a red-and-white circle,
determines where newly added objects are placed and can also serve as a
transformation [pivot point](controls/pivot_point/index.md).
**Grid Floor**
The gray lines forming a floor mark the zero height of the world.
The red and green lines are the axes of the world coordinate system.
They meet at the world origin, which is also where the origin of the *Cube* is located.
The Grid Floor settings are in the [Viewport Overlays](display/overlays.md) popover.

### Text Info

Section anchor. ^rst-0d713bab2d9270b7

The top left corner of the viewport shows various bits of information --
see [Viewport Overlays](display/overlays.md) for details.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/editors/3dview/startup_scene.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/editors/3dview/startup_scene.html)

---
title: "Freestyle"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/freestyle.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/freestyle.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/freestyle.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ViewLayer.use_freestyle`. ^rst-5ec31f31b707cb47

Reference anchor: `bpy.types.FreestyleSettings`. ^rst-fe7a5dbb52634cf0

# Freestyle

Section anchor. ^rst-3219fc357baca630

**UI reference**
:Panel:     **Properties → View Layer → Freestyle**
There is only one view map per view layer. It controls the edge detection parameters.
Freestyle can be enabled/disabled per View Layer by toggling the checkbox in the panel header.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_view-layer_freestyle-panel.png).
> Figure option: :align: center
View Layer: Freestyle panel.

Reference anchor: `bpy.types.FreestyleSettings.mode`. ^rst-f08e2550d962d68c

**Control Mode**
Which detected edges are actually rendered, and how, can be controlled either through:

**:Parameter Editor Mode:**
Lines are rendered via parameters defined in a user-friendly interface
to define and control Line Sets and line styles.

A view map (hence a view layer) can have multiple Line Sets,
and each line set is linked to one line style.
**:Python Scripting Mode:**
Lines are rendered via [Python scripting](../python.md), powerful but complex.

Reference anchor: `bpy.types.FreestyleSettings.use_view_map_cache`. ^rst-aa2741ac5b3f53c4

**View Map Cache**
An option to reuse a previously computed view map for subsequent rendering.
The cache is automatically updated when the mesh geometry of the input 3D scene has been changed.

This functionality offers a major performance boost for Freestyle animation rendering
when the camera-space mesh geometry is static, as well as for repeated still renders
with updates of line stylization options.

Although the *View Map Cache* checkbox is a view layer option,
the cache memory is shared by all view layers and scenes.
This means that if Freestyle is used for two or more view layers
(possibly in different scenes through the Compositor),
then the cached view map for one view layer is replaced by a new view map
for another view layer and hence no performance gain is expected.

Reference anchor: `bpy.types.FreestyleSettings.as_render_pass`. ^rst-37bb4c9ef516f7c5

**As Render Pass**
Freestyle lines will not immediately be visible on top of the render image.
Instead, Freestyle lines are rendered as a [Render Pass](../../layers/passes.md)
which can be composited with the rendered image with an Alpha Over node.

## Edge Detection

Section anchor. ^rst-4c32cd541f154df6

Reference anchor: `bpy.types.FreestyleSettings.crease_angle`. ^rst-cddb9e8fd0a1e51e

**Crease Angle**
If two adjacent faces form an angle less than the defined *Crease Angle*,
the edge between them will be rendered when using *Crease* edge type selection in a line set.
The value also affects *Silhouette* edge type selection.

Reference anchor: `bpy.types.FreestyleSettings.use_culling`. ^rst-1a50ffb0a9a066e6

**Culling**
Ignore the edges that are out of view.
(Saves some processing time and memory, but may reduce the quality of the result in some cases.)

Reference anchor: `bpy.types.FreestyleSettings.use_smoothness`. ^rst-ca6787f488ced304

**Face Smoothness**
Takes *Smooth Shading* into account for edges calculation.

Reference anchor: `bpy.types.FreestyleSettings.sphere_radius`. ^rst-7345ea324417be40

**Sphere Radius**
Affects the calculation of curvatures for *Ridge*, *Valley*
and *Suggestive Contour* edge type selection in a line set.
The curvature at each vertex is computed by averaging the shape
of the surface within the specified radius.
Increasing the value reduces noise and detail.

Reference anchor: `bpy.types.FreestyleSettings.kr_derivative_epsilon`. ^rst-d9d9476f7955c727

**Kr Derivative Epsilon**
Controls the threshold on the minimum rate of change of curvature used to filter the output
of the *Suggestive Contour* edge type selection. Increasing the value reduces the amount of
rendered lines, starting from smoother areas of the object (further information in
[this PDF ](https://archive.blender.org/wiki/2015/index.php/File:Manual-2.6-Render-Freestyle-PrincetownLinestyle.pdf)).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/freestyle.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/freestyle.html)

---
title: "The Brush"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: sculpt_paint/sculpting/introduction/brush.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/brush.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/brush.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

# The Brush

Section anchor. ^rst-3a2dca6e0d037781

Sculpt Mode is very recognizable by the behavior and visualization of the brush.
All the usual brush controls still apply, yet the brush for sculpting is displayed in 3D.
This means that the brush will follow the curvature of the surface
by orienting the radius to match the topology [Normal](../../../glossary/index.md#^rst-26d54bb961ac832a).

The inner ring of the brush cursor is used to visualize the strength of the brush.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_introduction_brush.jpg).
**Note**
How closely the cursor follows the curvature of the mesh can be changed in
the [Brush Settings](../tool_settings/brush_settings.md) with "Normal Radius".
This can make hard surface sculpting easier, for example with the
[Plane](../brushes/plane.md) brush.

The brush is also used for other [tools](../tools/index.md) in the toolbar
to better display how that tool works. For example, the [Box Trim](../tools/trim_tools.md#^rst-1e40a9da2a2c3aa6)
and [Lasso Trim](../tools/trim_tools.md#^rst-fef23f2a2942fe25) tools are able to use the current brush radius
for how deep geometry is trimmed or added.

## Common Brushes

Section anchor. ^rst-202fc61cbe94fab9

There are many brushes to choose from but these are the most common brushes to be used during sculpting.
More information on sculpting brushes in the [Toolbar](../toolbar.md).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/sculpt-paint_sculpting_introduction_common_brushes.png).
> Figure option: :align: left
**[Clay Strips](../brushes/clay_strips.md)**
Block out broad shapes and build up volumes before refining them further.

**[Grab](../brushes/grab.md)**
Move geometry across the screen for general shaping.

**[Smooth](../brushes/smooth.md)**
Smooth and shrink surfaces to remove noise or flatten shapes.

**[Draw](../brushes/draw.md)**
Generic adding and subtracting on surfaces.
This brush is often customized with different stroke methods and textures for various effects.

**[Plane](../brushes/plane.md)**
Scrape and fill surfaces either for hard surface sculpting or more aggressive smoothing.

**[Inflate](../brushes/inflate.md)**
Inflate or shrink volumes or surfaces.
Especially useful for controlling the thickness of cylindrical shapes.

**[Draw Sharp](../brushes/draw_sharp.md)**
Same as *Draw* but with a much sharper falloff. Useful for adding creases, cracks and other sharp edges.

**[Crease](../brushes/crease.md)**
A mix of the *Draw* and *Pinch* brushes.
Useful for creating detailed creases or sharpening existing creases for additional polish.

**[Snake Hook](../brushes/snake_hook.md).**
Similar to *Grab* but this brush will dynamically let go and pick up geometry during the stroke.
The dragged geometry is also following the angle of the stroke, making it very useful for
pulling geometry out.
Ideally used together with [dyntopo_introduction](adaptive.md#^rst-ae8086cd90aef38a).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/sculpt_paint/sculpting/introduction/brush.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/sculpt_paint/sculpting/introduction/brush.html)

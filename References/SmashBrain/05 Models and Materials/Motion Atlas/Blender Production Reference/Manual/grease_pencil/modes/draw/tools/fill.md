---
title: "Fill Tool"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: grease_pencil/modes/draw/tools/fill.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

Reference anchor: `tool-grease-pencil-draw-fill`. ^rst-f54a5533f621e888

# Fill Tool

Section anchor. ^rst-5bb2a1a353dd3902

**UI reference**
:Mode:      Draw Mode
:Tool:      **Toolbar → Fill**
The Fill tool creates filled Grease Pencil strokes by detecting enclosed
regions formed by existing strokes.

Depending on the selected *Fill Solver*, the boundary can be computed from
the stroke geometry or from a pixel-based representation, allowing fills to
work with both clean line art and more complex drawings.

The Fill tool uses any of the Grease Pencil *Fill* draw mode brushes.
Activating a brush from an asset shelf or brush selector also activates this
tool for convenience.

## Tool Settings

Section anchor. ^rst-27052d5d5f52f02a

### Brush Asset

Section anchor. ^rst-029afba321c05ad7

The asset selector can be used to open a pop-up asset browser to select the active brush asset for the tool.

See [brush-management-utility-operators](../../../../sculpt_paint/brush/brush_management.md#^rst-358d734c4489d0f8) for more information.

### Brush Settings

Section anchor. ^rst-131e5565dae20881

You can also configure the brush's main settings exposed in the Tool Settings for convenience.

Reference anchor: `bpy.types.BrushGpencilSettings.fill_direction`. ^rst-2e4abb2645106dfd

**Direction **Ctrl****
Determines which side of the detected boundary is filled.

**:Normal:**
Fill the enclosed region under the cursor.
**:Inverted:**
Fill the region outside the detected boundary. This is useful for
filling the background around a drawing.

**Size **Delaunay****
Maximum distance used to search for an enclosed region around the cursor.

Reference anchor: `bpy.types.BrushGpencilSettings.fill_factor`. ^rst-093bf093bca8afcd

**Precision **Pixel****
Controls the accuracy of the pixel-based boundary detection.

Higher values produce more accurate fills at the cost of increase computation time.

Reference anchor: `bpy.types.BrushGpencilSettings.dilate`. ^rst-e0543ac82b2898b0

**Dilate/Contract **Pixel****
Expand or shrink the detected fill region relative to the boundary strokes.

**Thickness **Pixel****
Thickness of the boundary strokes used by the *Pixel* fill solver.

#### Advanced

Section anchor. ^rst-3eb0089c59a5ad70

Reference anchor: `bpy.types.BrushGpencilSettings.fill_solver`. ^rst-2f9fcc6f075fca1f

**Fill Solver**
Method used to detect the fill region.

**:Delaunay:**
Uses the stroke geometry directly to compute enclosed regions.
Produces accurate fills that are independent of viewport resolution.
**:Pixel:**
Rasterizes the strokes and performs a flood fill.
Useful for sketches or drawings where geometric boundaries are less reliable.

**Size Unit **Delaunay****
Controls how the brush *Size* is measured.

**:View:**
Measure the brush *Size* in screen space.
**:Scene:**
Measure the brush *Size* in scene units.

The brush size remains constant regardless of the viewport zoom level.
The unit system is configured in the [Scene Units](../../../../scene_layout/scene/properties.md#^rst-03bd01ab13ee4458).

Reference anchor: `bpy.types.BrushGpencilSettings.fill_draw_mode`. ^rst-2d485af3c5b6ac49

**Boundary**
Determines which strokes are considered when detecting fill boundaries.

- :All: Use both strokes and fill guide strokes.
- :Strokes: Use only strokes.
- :Edit Lines: Use only fill guide strokes.

Reference anchor: `bpy.types.BrushGpencilSettings.show_fill_boundary`. ^rst-3bcd68671a993f71

**[icon omitted: hide_on] / [icon omitted: hide_off] Show Lines**
Display the auxiliary lines used to compute the fill boundary.

Reference anchor: `bpy.types.BrushGpencilSettings.fill_layer_mode`. ^rst-d8f4ee8b1f2962aa

**Layers**
Determines which [Layers](../../../properties/layers.md)
contribute to the fill boundary.

- :Visible: Calculate boundaries using all visible layers.
- :Active: Calculate boundaries using only the active layer.
- :Layer Above: Calculate boundaries using the layer above the active layer.
- :Layer Below: Calculate boundaries using the layer below the active layer.
- :All Above: Calculate boundaries using all layers above the active layer.
- :All Below: Calculate boundaries using all layers below the active layer.

Reference anchor: `bpy.types.BrushGpencilSettings.fill_simplify_level`. ^rst-11f01bf4d51ee6d9

**Simplify **Pixel****
Reduce the complexity of the detected boundary before filling.

Higher values improve performance but may reduce the accuracy of the filled region.

Reference anchor: `bpy.types.BrushGpencilSettings.show_fill`. ^rst-4f1e830c3d67933c

Reference anchor: `bpy.types.BrushGpencilSettings.fill_threshold`. ^rst-d8079a96494d047f

**Ignore Transparent**
Ignore strokes whose material opacity falls below the specified threshold
when calculating fill boundaries.

The slider controls the opacity threshold used to consider a material transparent.

Reference anchor: `bpy.types.BrushGpencilSettings.use_fill_limit`. ^rst-a722a98c11085a79

**Limit to Viewport **Pixel****
Fill only regions visible in the viewport.

Reference anchor: `bpy.types.BrushGpencilSettings.use_auto_remove_fill_guides`. ^rst-94ce5246d7bff12c

**Auto-Remove Fill Guides**
Automatically remove manually created fill guide strokes after creating a fill.

##### Gap Closure

Section anchor. ^rst-c5e3c0aa290a6b59

Gap closure generates temporary helper lines to automatically close small
gaps between strokes, allowing open regions to be filled.

Reference anchor: `bpy.types.BrushGpencilSettings.fill_internal_gaps`. ^rst-c440ea0b618b4c1e

**Internal Gaps**
Stop helper lines at internal gaps.

Reference anchor: `bpy.types.BrushGpencilSettings.fill_gap_factor`. ^rst-c24bc74887343f1e

**Detection Factor**
Controls the sensitivity of gap detection.

Higher values detect more gaps, which can result in smaller fill regions.

Reference anchor: `bpy.types.BrushGpencilSettings.extend_stroke_factor`. ^rst-16f4389c55ece12d

**Size **Pixel****
Maximum distance used by the selected gap closure method when creating
temporary helper lines.

Reference anchor: `bpy.types.BrushGpencilSettings.fill_extend_mode`. ^rst-1c71965bd457955b

**Mode **S** **Pixel****
Method used to generate temporary helper lines.

**:Radius:**
Connect nearby open stroke endpoints that fall within the specified radius.
**:Extend:**
Extend open stroke ends until they intersect another stroke or reach
the specified distance.

Reference anchor: `bpy.types.BrushGpencilSettings.show_fill_extend`. ^rst-f2653107e5dfc504

**Visual Aids **Pixel****
Display the temporary helper lines used for gap closure.

Reference anchor: `bpy.types.BrushGpencilSettings.use_collide_strokes`. ^rst-4b2526bb9dd419cb

**Strokes Collision **D** **Pixel****
Stop extending helper lines when they intersect an existing stroke.

## Usage

Section anchor. ^rst-e135d71b8efcdbd6

### Selecting a Brush and Material

Section anchor. ^rst-ba73a87b0b2dffcc

In the Tool Settings select the brush, material and color type to use with the tool.
The Fill tool uses *Fill Brush* types.
See [grease-pencil-draw-common-options](../brushes/draw.md#^rst-1305a35d4fff29ef) for more information.

### Filling Areas

Section anchor. ^rst-a63310c1e87df501

Click **LMB** in a closed stroke area. The tool will automatically calculate
the boundary and create a new closed stroke filled with the material selected.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_example-01.png).
> Figure option: :width: 200px
Original Drawing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_example-02.png).
> Figure option: :width: 200px
Use the fill tool to leak materials on closed areas.

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_example-03.png).
> Figure option: :width: 200px
Final filled drawing.

### Fill Guides

Section anchor. ^rst-1416b6e86943ac69

If you have a large gap in an area that you want fill,
you can add fill guides manually, a temporary auxiliary lines for closing open shapes.
To create a fill guide stroke use **Alt-LMB** and draw a line to close the desired area.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_boundary-strokes-01.png).
> Figure option: :width: 200px
Original drawing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_boundary-strokes-02.png).
> Figure option: :width: 200px
Add fill guide to close open areas (red lines).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_boundary-strokes-03.png).
> Figure option: :width: 200px
Use the Fill tool to leak material on the new closed area.

When you are satisfied with the fill result you can delete the fill guide using
the *Clean Up* tool in the [Grease Pencil Menu](../../edit/grease_pencil_menu.md) in Edit Mode.

### Automatic Gap Closure

Section anchor. ^rst-6d2c8f6d4b9e30d0

A more automatic way to close gaps in an area that you want fill is using temporarily helper lines.
There are two method to use "Radius" or "Extend"

*Radius* use temporary auxiliary lines calculated from the radius of nearby open points to close open shapes.
Set the size more than zero to control the circle size over opened points
(the circle will disappear when the line close the gap).
Click over the area you want to be filled and change the length of the strokes using
**PageUp** **PageDown** or **Wheel**.
When you are satisfied with the length and you are sure the temporarily strokes cross each other,
click again to fill the area.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_extended-strokes-01.png).
> Figure option: :width: 200px
Original Drawing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_radius-02.png).
> Figure option: :width: 200px
Use Radius mode to close open areas (Red circles and cyan lines).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_radius-03.png).
> Figure option: :width: 200px
Use Fill Tool to leak material on the new closed area.

*Extend* use temporary auxiliary lines extending the actual strokes ends for closing open shapes.
Set the size more than zero to use the extended lines, click over the area you want to be filled
and change the length of the strokes using **PageUp**/**PageDown**, **Wheel** or a pen's **MMB**.
When you are satisfied with the length and you are sure the temporarily strokes cross each other,
click again to fill the area.

**Table — structured rows**
**Row 1**
**Column 1:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_extended-strokes-01.png).
> Figure option: :width: 200px
Original Drawing.

**Column 2:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_extended-strokes-02.png).
> Figure option: :width: 200px
Use Extend mode to close open areas (cyan lines).

**Column 3:**
> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/grease-pencil_modes_draw_tools_fill_extended-strokes-03.png).
> Figure option: :width: 200px
Use Fill Tool to leak material on the new closed area.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst#L314).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst#L315).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst#L317).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst#L318).

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst#L319).

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/grease_pencil/modes/draw/tools/fill.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/grease_pencil/modes/draw/tools/fill.html)

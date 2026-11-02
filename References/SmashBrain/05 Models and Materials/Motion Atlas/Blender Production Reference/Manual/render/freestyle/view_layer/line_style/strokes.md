---
title: "Strokes"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/freestyle/view_layer/line_style/strokes.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/strokes.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/strokes.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

# Strokes

Section anchor. ^rst-ebeb23fd49ece4ca

Strokes are the final rendered lines. Yet you can tweak them, for example,
by removing the ones longer/shorter than some threshold,
chaining lines into a single stroke or breaking a stroke into several ones based on angles,
dashed pattern, etc.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_strokes_tab.png).
> Figure option: :align: center
> Figure option: :width: 50%
Line Style: Strokes.

Reference anchor: `bpy.types.FreestyleLineStyle.caps`. ^rst-5d8175c45228b4b1

**Caps**
You can choose between three types of line caps:

**:Butt:**
Flat cap, exactly at the point the line ends.
**:Round:**
A half circle centered on the end point of the line.
**:Square:**
A square centered on the end point of the line
(hence, like the circle, the drawn end of the line is slightly extended compared to its computed value).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_freestyle_parameter-editor_line-style_strokes_caps-example.png).
> Figure option: :align: center
Line caps example.

Reference anchor: `bpy.types.FreestyleLineStyle.use_chaining`. ^rst-9e3503ca79855f07

## Chaining

Section anchor. ^rst-a8801c8a518376c2

By default all retrieved lines from the line set are chained together.
There are two basic chaining methods:

Reference anchor: `bpy.types.FreestyleLineStyle.chaining`. ^rst-db2af11140e436dd

**Method**
**:Plain:**
The default chaining method; it creates simple chains.
**:Sketchy:**
This chaining option allows for generating chains of feature edges with sketchy multiple strokes.
Basically, it generates *Round* strokes instead of a single one.
It is only really useful if you use some random-driven modifiers in the line style!

Reference anchor: `bpy.types.FreestyleLineStyle.rounds`. ^rst-f62b69c43cb09119

**Rounds**
It specifies the number of rounds in sketchy strokes.

Reference anchor: `bpy.types.FreestyleLineStyle.use_same_object`. ^rst-c484738ea692000f

**Same Object**
If true, only feature edges of the same object are joined.

Chaining can also be turned off to render each line separately,
which can be useful for line styles which depend on accurate representation of the line set.

## Splitting

Section anchor. ^rst-4e57c4fa42ddba19

You can split up chains of Freestyle lines by enabling one of the following:

Reference anchor: `bpy.types.FreestyleLineStyle.use_angle_min`. ^rst-b9b59a7590cceb02

Reference anchor: `bpy.types.FreestyleLineStyle.use_angle_max`. ^rst-9d559331d749c82d

Reference anchor: `bpy.types.FreestyleLineStyle.angle_min`. ^rst-afa99c94fa97893f

Reference anchor: `bpy.types.FreestyleLineStyle.angle_max`. ^rst-ed5b15361a68534c

**Min/Max 2D Angle**
Splits chains of feature edges when they make a 2D angle above (or below) a minimum (or maximum) threshold.

Reference anchor: `bpy.types.FreestyleLineStyle.use_split_length`. ^rst-1fc0161396feb6f9

Reference anchor: `bpy.types.FreestyleLineStyle.split_length`. ^rst-2e8769b458cc1bff

2D Length
Splits chains when they are longer than the given value.

Reference anchor: `bpy.types.FreestyleLineStyle.material_boundary`. ^rst-e2fb093fc8968579

**Material Boundary**
Splits chains of feature edges if they cross from one material to another.

Reference anchor: `bpy.types.FreestyleLineStyle.use_split_pattern`. ^rst-202fc95d6adccdff

### Split Pattern

Section anchor. ^rst-054a8a0a2b43bb7c

Splits the chains using the given dashed pattern (see also [Dashed Line](strokes.md#^rst-54023180935d9be5)).

Reference anchor: `bpy.types.FreestyleLineStyle.split_dash`. ^rst-949c96afd57a1412

**Dash 1, 2, 3**
Length of the specified dash for splitting.

Reference anchor: `bpy.types.FreestyleLineStyle.split_gap`. ^rst-1e0715b22cee1fe8

**Gap 1, 2, 3**
Length of the specified gap for splitting.

Reference anchor: `bpy.types.FreestyleLineStyle.use_sorting`. ^rst-d25b3273aa1db9f4

## Sorting

Section anchor. ^rst-5717aae1c7628049

You can sort the order of your strokes, allowing the lines to stack in the order given.

Reference anchor: `bpy.types.FreestyleLineStyle.sort_key`. ^rst-77107b8ede1a5bc9

**Sort Key**
A sort key is used to determine the stacking order of lines.

**:Distance from Camera:**
Lines closer to the camera lie on top of further lines.
**:2D Length:**
Longer lines lie on top of shorter lines.
**:Projected X/Y:**
Sort by the projected X or Y value in the image coordinate system.

Reference anchor: `bpy.types.FreestyleLineStyle.integration_type`. ^rst-592dd93afd478256

**Integration Type**
Use in tandem with the Sort Key to determine the range for sorting.
Since the distance of a line from the camera may vary over vertices,
this option computes the sort key for a line from the values computed at
individual vertices. The value computed for the line is:

- :Mean: The mean of the values obtained for the vertices.
- :Min: The minimum of the values obtained for the vertices.
- :Max: The maximum of the values obtained for the vertices.
- :First: The value obtained for the first vertex.
- :Last: The value obtained for the last vertex.

Reference anchor: `bpy.types.FreestyleLineStyle.sort_order`. ^rst-9e58a1e85cfaeb86

**Sort Order**
With the given result you can choose to "Reverse" the sort order.

## Selection

Section anchor. ^rst-6326d4a517e864e9

You can also choose to only render selected chains.

Reference anchor: `bpy.types.FreestyleLineStyle.use_length_min`. ^rst-1dfaa21d677d3f76

Reference anchor: `bpy.types.FreestyleLineStyle.use_length_max`. ^rst-40b77caa189cb041

Reference anchor: `bpy.types.FreestyleLineStyle.length_min`. ^rst-e0242c5f146c8e5c

Reference anchor: `bpy.types.FreestyleLineStyle.length_max`. ^rst-38c0b1c1f7814a9a

**Min/Max 2D Length**
Chains longer and/or shorter than *2D Length*.

Reference anchor: `bpy.types.FreestyleLineStyle.use_chain_count`. ^rst-c5f234d9db31a477

Reference anchor: `bpy.types.FreestyleLineStyle.chain_count`. ^rst-48a730db2b94a200

**Chain Count**
Allows the selection of first N chains.

Reference anchor: `bpy.types.FreestyleLineStyle.use_dashed_line`. ^rst-49512a164d8f13d1

## Dashed Line

Section anchor. ^rst-54023180935d9be5

By enabling the *Dashed Line* checkbox,
you can specify three pairs of dash and gap lengths.
Dash values define the lengths of dash strokes,
while gap values specify intervals between two dashes.

If a zero gap is specified,
then the corresponding dash is ignored even if it has a nonzero value.

Dashes are treated as separate strokes, meaning that you can apply line caps,
as well as color, alpha and thickness modifiers.

Reference anchor: `bpy.types.FreestyleLineStyle.dash`. ^rst-7bbc5a6069a439c9

**Dash 1, 2, 3**
Length of the specified dash for dashed lines.

Reference anchor: `bpy.types.FreestyleLineStyle.gap`. ^rst-2016a05c7bdf47be

**Gap 1, 2, 3**
Length of the specified gap for dashed lines.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/freestyle/view_layer/line_style/strokes.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/freestyle/view_layer/line_style/strokes.html)

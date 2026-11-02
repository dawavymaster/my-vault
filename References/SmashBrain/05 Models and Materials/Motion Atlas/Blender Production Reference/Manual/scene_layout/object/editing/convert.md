---
title: "Convert"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: scene_layout/object/editing/convert.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/convert.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/convert.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `object-convert-to`. ^rst-c6dd79acbfcca6d8

Reference anchor: `bpy.ops.object.convert`. ^rst-07ba710ad4f4fd8f

# Convert

Section anchor. ^rst-0a72ef9e372fb48d

## Curve

Section anchor. ^rst-202d20f23790c1d2

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Convert → Curve**
Converts the selected mesh or text object into a curve object.

- **For mesh objects**: Only loose edges (edges not part of any faces) will be included in the conversion.
- **For text objects**: The text is converted into curve outlines, preserving its shape.

The resulting curve will be [Poly Curve](../../../modeling/curves/structure.md#^rst-6c1e69dad46d30c1) by default.
To create smooth segments, convert the curve to a [Bézier Curve](../../../modeling/curves/structure.md#^rst-6955c452cce8f305)
using [bpy.ops.curve.spline_type_set](../../../modeling/curves/editing/curve.md#^rst-6e42813290af03e7).

## Mesh

Section anchor. ^rst-2ab608d1250edb1b

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Convert → Mesh**
Converts the selected curve, metaball, surface, or text object to a mesh object.
The actual defined resolution of these objects will be taken into account for the conversion.
Note that it also keeps the faces and volumes created by closed and extruded curves.

## Grease Pencil

Section anchor. ^rst-daa40f97dbcefffd

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Convert → Grease Pencil**
Converts the selected curve, mesh, or text object to a Grease Pencil object, generating strokes
that follow the original shape. Basic materials are also created.
When multiple objects are selected, they are combined into a single Grease Pencil object.

**Keep Original**
Keeps the original object by creating a duplicate before conversion.
**Thickness**
Defines the stroke thickness.
**Stroke Offset**
Adjusts the offset to separate strokes from filled areas.
**Export Faces**
Converts mesh faces into filled strokes.

## Trace Image to Grease Pencil

Section anchor. ^rst-856aeba4353cdd88

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Convert → Trace Image to Grease Pencil**
See [Trace Image to Grease Pencil](../../../grease_pencil/modes/object/trace_image.md).

Reference anchor: `bpy.ops.image.convert_to_mesh_plane`. ^rst-1303c834c22a5371

## Convert to Mesh Plane

Section anchor. ^rst-d2afa0d00af23022

**UI reference**
:Mode:      Object Mode
:Menu:      **Object → Convert → Convert to Mesh Plane**
Converts the selected [image empty](../../../modeling/empties.md#^rst-5150a5e57d62cc1d) to a textured mesh plane.

For a description of the options see [Mesh Plane](../../../modeling/meshes/import_images_as_planes.md).

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/scene_layout/object/editing/convert.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/scene_layout/object/editing/convert.html)

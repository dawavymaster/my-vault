---
title: "Separate Geometry Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/geometry/operations/separate_geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/separate_geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/separate_geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Separate Geometry
Reference anchor: `bpy.types.GeometryNodeSeparateGeometry`. ^rst-45b5e4bccb130d3b

# Separate Geometry Node

Section anchor. ^rst-e7a39c7608662bba

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeSeparateGeometry.webp).
> Figure option: :align: right
> Figure option: :alt: Separate Geometry node.
The *Separate Geometry* node produces two geometry outputs. Based on the *Selection* input,
the input geometry is split between the two outputs.

**Tip**
This node can be combined with the [Compare Node](../../utilities/math/compare.md)
for a more precise control of which parts are separated to a given output geometry.

## Inputs

Section anchor. ^rst-4625dd8b214bedbb

**Geometry**
Standard Geometry input.

**Selection**
Boolean field used to calculate which output each part of the geometry will go to.
Parts in the selection will move to the *Selection* output.
Parts not in the selection will move to the *Inverted* output.

## Properties

Section anchor. ^rst-fe07e2dbda87b713

**Domain**
The domain on which the selection field is evaluated.

**:Point:**
The selection is on the points, control points, and vertices of the geometry.
**:Edge:**
The selection is on the edges of the mesh component. The other components
are not modified.
**:Faces:**
The selection is on the faces of the mesh component. The other components
are not modified.
**:Spline:**
The selection is on the splines in the curve component. For each spline, it
is either entirely in the selection or not at all. The other components are not
modified.

**Note**
When selecting a domain that doesn't modify all components, the unmodified
components will appear in both outputs.

## Outputs

Section anchor. ^rst-1fbbc8b2726be195

**Selection**
The parts of the geometry in the selection.

**Inverted**
The parts of the geometry not in the selection.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/geometry/operations/separate_geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/geometry/operations/separate_geometry.html)

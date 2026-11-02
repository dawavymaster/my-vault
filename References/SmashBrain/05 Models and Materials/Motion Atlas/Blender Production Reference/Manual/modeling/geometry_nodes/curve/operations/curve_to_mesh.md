---
title: "Curve to Mesh Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/geometry_nodes/curve/operations/curve_to_mesh.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curve_to_mesh.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curve_to_mesh.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../../README.md) and [full license](../../../../../LICENSE.txt).

**Source index terms:** Geometry Nodes; Curve to Mesh
Reference anchor: `bpy.types.GeometryNodeCurveToMesh`. ^rst-fbe7e5638915f530

# Curve to Mesh Node

Section anchor. ^rst-9dd16facb9688332

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_GeometryNodeCurveToMesh.webp).
> Figure option: :align: right
> Figure option: :alt: The Curve to Mesh node.
The *Curve to Mesh* node converts the splines of a curve into a mesh.
A profile curve can optionally be provided to define the cross-section of the
generated mesh. Without a profile, each spline is converted into a chain of edges.

Attributes from the input curves are transferred to the resulting mesh.
Attributes that are built-in on meshes but not curves, such as `sharp_face`,
are transferred to the appropriate mesh domain.

**Tip**
The output mesh can have [sharp edges](../../attributes_reference.md#^rst-3a6ae89b37bafd76)
generated automatically from the profile curve. If a spline in the profile
curve is a Bézier spline and any of its control points use *Free* or *Vector*
handles, the corresponding edges of the generated mesh are marked sharp.

## Inputs

Section anchor. ^rst-d333af2103d4d175

**Curve**
The curve geometry to convert to a mesh.
Non-curve components are ignored.

**Profile Curve**
The cross-section to extrude along each spline of the input *Curve*.

When no profile is provided, each spline is converted into a chain of edges.

**Scale**
Scales the profile at each point of the input curve.

**Fill Caps**
Fills the ends of the generated mesh with n-gons when the corresponding
profile spline is cyclic.

The resulting mesh is [Manifold](../../../../glossary/index.md#^rst-5d2b8ff9ecb7bb92), with each cap connected directly to
the existing boundary edges.

### Miter Scale

Section anchor. ^rst-362098455c1ba24d

Controls how the profile is scaled around sharp turns in the input curve.
The profile is stretched along the direction of the turn to maintain a more
consistent apparent width around corners.

**Limit**
Limits the amount of miter scaling at sharp corners. When the corner angle
reaches the specified limit, the scale stops increasing, preventing
excessively long geometry at very sharp turns.

## Outputs

Section anchor. ^rst-a76df83f5e9e73f0

**Mesh**
The generated mesh geometry.

---

[Reference library index](../../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/geometry_nodes/curve/operations/curve_to_mesh.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/geometry_nodes/curve/operations/curve_to_mesh.html)

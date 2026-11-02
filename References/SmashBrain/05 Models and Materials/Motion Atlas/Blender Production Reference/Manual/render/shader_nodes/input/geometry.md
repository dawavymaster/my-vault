---
title: "Geometry Node"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: render/shader_nodes/input/geometry.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/geometry.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/geometry.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../../README.md) and [full license](../../../../LICENSE.txt).

Reference anchor: `bpy.types.ShaderNodeNewGeometry`. ^rst-0b6442daaa42506c

# Geometry Node

Section anchor. ^rst-943431e62465d92b

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/node-types_ShaderNodeNewGeometry.webp).
> Figure option: :align: right
> Figure option: :alt: Geometry Node.
The *Geometry* node gives geometric information about the current shading point.
All vector coordinates are in *World Space*. For volume shaders,
only the position and incoming vector are available.

## Inputs

Section anchor. ^rst-063e38d98d6ffe50

This node has no inputs.

## Properties

Section anchor. ^rst-46f4fccb20c2a7dd

This node has no properties.

## Outputs

Section anchor. ^rst-0bd61353978ea2af

**Position**
Position of the shading point.
**Normal**
Shading normal at the surface (includes smooth normals and bump mapping).
**Tangent**
Tangent at the surface.
**True Normal**
Geometry or flat normal of the surface.
**Incoming**
Vector pointing towards the point the shading point is being viewed from.
**Parametric**
Parametric coordinates of the shading point on the surface.
To area lights it outputs its UV coordinates in planar mapping and
in spherical coordinates to point lights.
**Backfacing**
1.0 if the face is being viewed from the back side, 0.0 for the front side.
**Pointiness **Cycles Only****
An approximation of the curvature of the mesh per vertex.
Lighter values indicate convex angles, darker values indicate concave angles.
It allows you to do effects like dirt maps and wear-off effects.
**Random per Island **Cycles Only****
A random value for each connected component (island) of the mesh.
It is useful to add variations to meshes composed of separated units
like tree leaves, wood planks, or curves of multiple splines.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/render_shader-nodes_input_geometry_example-random-per-island.png).
Get a random value for each instance of the mesh when using an Array modifier.

---

[Reference library index](../../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/render/shader_nodes/input/geometry.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/render/shader_nodes/input/geometry.html)

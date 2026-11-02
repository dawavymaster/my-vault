---
title: "Remeshing"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/retopology.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/retopology.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/retopology.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Remeshing

Section anchor. ^rst-e43913b28b3e3ff2

Blender offers several tools for regenerating a mesh so that it has (approximately) the same
shape but fewer faces, more faces, or better topology.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_retopology_example.png).
Remeshing to clean up messy geometry.

Reference anchor: `bpy.types.Mesh.remesh`. ^rst-929a554500fb089b

Reference anchor: `bpy.ops.object.voxel_remesh`. ^rst-f5791061b61914d7

## Remeshing

Section anchor. ^rst-1ac3532bbf7470ac

**UI reference**
:Mode:      Object Mode, Sculpt Mode
:Panel:     **Properties → Data → Remesh**
Remeshing automatically rebuilds the mesh with a uniform topology.
You can run it with a high resolution to make a simple mesh denser, making it
more suitable for [sculpting](../../sculpt_paint/sculpting/index.md).
Alternatively, you can run it with a low resolution to simplify and clean up
overly dense or messy geometry, such as from a sculpt or a 3D scan.

**Note**
- Remeshing only works on the original mesh data -- it ignores
[modifiers](../modifiers/introduction.md),
[shape keys](../../animation/shape_keys/introduction.md) and so on.
- Remeshing is not possible on objects with a
[Multiresolution Modifier](../modifiers/generate/multiresolution.md).

The *Remesh* panel lets you choose between two different modes:

### Voxel

Section anchor. ^rst-cef472b648eecf37

The [Voxel](../../glossary/index.md#^rst-da3e71d13a500f68) remesher works by placing the mesh in a virtual 3D grid,
seeing which points of the grid are closest to the mesh's outer
surface, and generating a new mesh with vertices at those points.
This means the resulting mesh has uniform topology and has no inner
(self-intersecting) geometry.

It's useful for the following cases:

- Changing the resolution of, or generally cleaning up, a mesh that you
want to sculpt. Notably, by setting up the resolution before sculpting,
you can leave [Dyntopo](../../sculpt_paint/sculpting/introduction/adaptive.md#^rst-ae8086cd90aef38a) disabled and avoid
its performance impact.
- Cleaning up a mesh for 3D printing.
- Generating a simplified standin mesh for use with physics simulation.

However, because the topology is just a simple grid, the Voxel remesher
should *not* be used for the following:

- Creating topology for a mesh that will be deformed (e.g. a character
that will be animated). Such topology has to follow the flow of the
geometry, and no perfect automatic tools exist for this right now;
it has to be done manually. See [Retopology](retopology.md#^rst-bbfd7da583900723).
- Generating a mesh for applying the
[Subdivision Surface Modifier](../modifiers/generate/subdivision_surface.md)
or the [Multiresolution Modifier](../modifiers/generate/multiresolution.md).
It's better to use the [bpy.ops.object.quadriflow_remesh](retopology.md#^rst-fe048f0105ec06b4) mode for this.
- Reducing the face count of a mesh that otherwise has no problems with
its geometry. It's better to use [bpy.ops.mesh.decimate](editing/mesh/cleanup.md#^rst-b1b340ea6492f921) for this.

Voxel remesh has the following settings:

**Voxel Size**
The size of each voxel (3D grid cell). Use a low value to get a detailed
but dense mesh, or a high value for a light but coarse one.

**Adaptivity**
Reduces the final face count by simplifying geometry where detail is not needed.
A value greater than zero disables *Fix Poles* and can introduce triangulation.

**Fix Poles**
Tries to reduce the number of [Poles](../../glossary/index.md#^rst-bcc0477a2d5fcc46) at the cost of some performance,
to produce a better topological flow.

**Preserve**
**Volume**
Try to preserve the original volume of the mesh.
Enabling this could make the operator slower depending on the complexity of the mesh.
**Attributes**
Transfer attributes to the new mesh: the [paint mask](../../sculpt_paint/sculpting/editing/mask.md#^rst-5bb4aa651638113b),
any [face sets](../../sculpt_paint/sculpting/editing/face_sets.md#^rst-576df2af6857dab4),
[color attributes](properties/object_data.md#^rst-904ff75ba84da61f),
and so on.

**See also**
The [Remesh Modifier](../modifiers/generate/remesh.md) can perform this operation non-destructively
and offers more remeshing methods.

Reference anchor: `bpy.ops.object.quadriflow_remesh`. ^rst-fe048f0105ec06b4

### Quad

Section anchor. ^rst-b7b35eb65592711d

The [Quad](../../glossary/index.md#^rst-37c7933af22f0949) remesher uses the Quadriflow algorithm, which can produce better results
but is also slower. It's not a replacement for the Voxel remesher, however, because it
doesn't clean up intersecting geometry.

It's useful for the following cases:

- Generating a mesh for applying the [Subdivision Surface Modifier](../modifiers/generate/subdivision_surface.md)
or the [Multiresolution Modifier](../modifiers/generate/multiresolution.md).

However, it's not recommended for the following:

- Cleaning up a mesh for sculpting or 3D printing. The Voxel remesher is more suited for this.
- Creating final topology for a mesh that will be deformed (e.g. a character
that will be animated). Such topology has to follow the flow of the
geometry, and no perfect automatic tools exist for this right now;
it has to be done manually. See [Retopology](retopology.md#^rst-bbfd7da583900723).
- Reducing the face count of a mesh that otherwise has no problems with
its geometry. It's better to use [bpy.ops.mesh.decimate](editing/mesh/cleanup.md#^rst-b1b340ea6492f921) for this.

**Quadriflow Remesh**
Opens a pop-up to set parameters for the remesh operation.

**Use Mesh Symmetry**
Generates a symmetrical mesh using the [Mesh Symmetry](tools/tool_settings.md#^rst-74290481f9ca7bb2) options.

**Preserve Sharp**
Try to preserve sharp features of the mesh.
Enabling this could make the operator slower depending on the complexity of the mesh.

**Preserve Mesh Boundary**
Try to preserve the original volume of the mesh.
Enabling this could make the operator slower depending on the complexity of the mesh.

**Preserve Attributes**
Transfer attributes to the new mesh: the [paint mask](../../sculpt_paint/sculpting/editing/mask.md#^rst-5bb4aa651638113b),
any [face sets](../../sculpt_paint/sculpting/editing/face_sets.md#^rst-576df2af6857dab4),
[color attributes](properties/object_data.md#^rst-904ff75ba84da61f),
and so on.

**Smooth Normals**
Apply [bpy.ops.object.shade_smooth](../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6) to the new mesh.

**Mode**
How to specify the amount of detail for the new mesh.

- :Ratio: Specify target number of faces relative to the current mesh.
- :Edge Length: Specify target edge length in the new mesh.
- :Faces: Specify target number of faces in the new mesh.

**Seed**
Random [Seed](../../glossary/index.md#^rst-02891a3c4b9eeaf5) to use with the solver;
different seeds will cause the remesher to generate different quad layouts on the mesh.

Reference anchor: `modeling-meshes-remesh-retopology`. ^rst-a1a97ddaef07c99d

## Retopology

Section anchor. ^rst-bbfd7da583900723

The automatic remesh tools generally don't result in topology that lends itself to deformation.
Therefore, if you have sculpted a character and want to simplify it for animation,
you'll typically have to do this manually in a process known as retopologizing.

To do this, you typically create a new mesh that overlaps the original one,
then adjust it until it fully covers the original mesh and matches its shape.

- The [bpy.types.View3DOverlay.show_retopology](../../editors/3dview/display/overlays.md#^rst-1ec5c4546bd9b782) overlay of the 3D Viewport is useful here,
as it lets you see the original mesh through the retopologized one and vice versa --
without getting distracted by geometry on the other side as would be the case with
[X-Ray](../../editors/3dview/display/shading.md#^rst-57500da9323c6f80).
- You can use the [Poly Build](tools/poly_build.md) tool to quickly add, change,
and remove faces.
- Use [Snapping](../../editors/3dview/controls/snapping.md) to align new vertices to the original mesh.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/retopology.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/retopology.html)

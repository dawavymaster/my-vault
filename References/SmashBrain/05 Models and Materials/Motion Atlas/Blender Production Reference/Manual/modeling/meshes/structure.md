---
title: "Mesh Structure"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/structure.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/structure.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/structure.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Mesh Structure

Section anchor. ^rst-221be6a7c9e3c3db

With meshes, everything is built from three basic elements:
*vertices*, *edges* and *faces*.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_structure_example.svg).
> Figure option: :width: 600px
Example of mesh structure.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/structure.rst#L14).

## Vertices

Section anchor. ^rst-3633a3b7f4479423

The most elementary part of a mesh is the vertex (vertices plural) which is a single point or position in 3D space.
Vertices are represented in the 3D Viewport in Edit Mode as small dots.
The vertices of an object are stored as an array of coordinates.

**Tip**
Do not mistake the [object origin](../../scene_layout/object/origin.md) for a vertex.
It may look similar, but it is bigger and cannot be selected.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_structure_cube-example.png).
The vertex is labeled as "A"; the object's origin dot is labeled as "B".

## Edges

Section anchor. ^rst-3774667c308f4a9c

An edge always connects two vertices by a straight line.
The edges are the "wires" you see when you look at a mesh in wireframe view.
They are usually invisible on the rendered image. They are used to construct faces.

## Faces

Section anchor. ^rst-536c6025c3942d5f

Faces are used to build the actual surface of the object.
They are what you see when you render the mesh.
If this area does not contain a face,
it will simply be transparent or nonexistent in the rendered image.

A face is defined as the area between either three (triangles), four (quadrangles) or more (n-gons) vertices,
with an edge on every side. The faces are often abbreviated to *tris, quads & n-gons*.

Triangles are always flat and therefore easy to calculate. On the other hand,
quadrangles "deform well" and are therefore preferred for animation and subdivision modeling.

**See also**
- [Why should triangles be avoided for character animation? ](https://blender.stackexchange.com/questions/2931)
- [When should N-gons be used, and when shouldn't they? ](https://blender.stackexchange.com/questions/89)

Reference anchor: `modeling-meshes-structure-normals`. ^rst-fb1b94549a36d557

## Normals

Section anchor. ^rst-cf1cbfd75547bc9e

In geometry, a normal is a direction or line that is perpendicular to something,
typically a triangle or surface but can also be relative to a line,
a tangent line for a point on a curve, or a tangent plane for a point on a surface.

Normals help to determine the shading of the mesh among other things.

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_structure_viewport.png).
> Figure option: :width: 350px
A visualization of the face normals of a torus.

In the figure above, each blue line represents the normal for a face on the torus.
The lines are each perpendicular to the face on which they lie.
The visualization can be activated, in Edit Mode,
in the [Mesh Display Viewport Overlays panel](../../editors/3dview/display/overlays.md#^rst-332148b71b3613b2).

Reference anchor: `modeling-meshes-structure-normals-shading`. ^rst-eb74db47519453d6

### Shading

Section anchor. ^rst-58fd11c129674862

Surface normals play a fundamental role in determining how light interacts with 3D objects
and thus greatly influence the shading of those objects. Normals can be shaded smooth or flat.

When a mesh uses flat shading, the faces are rendered and displayed uniformly.
This is usually desirable for objects with flat surfaces such as a cube or pyramid.

When a mesh uses smooth shading, the normals are interpolated across the vertices of a polygonal mesh,
smooth transitions between adjacent polygons can be achieved, resulting in a more realistic appearance.

By default face normals have flat shading however, this can be adjusted either for the whole object or per face.

To adjust the shading of the whole object, use:

- [bpy.ops.object.shade_smooth](../../scene_layout/object/editing/shading.md#^rst-00db34d9826fe1c6) -- To mark the whole object as smooth.
- [bpy.ops.object.shade_auto_smooth](../../scene_layout/object/editing/shading.md#^rst-82ff2780319b5ab1) -- To mark portions of the object as smooth.

To revert to flat shading, use [bpy.ops.object.shade_flat](../../scene_layout/object/editing/shading.md#^rst-4307767059abc85e).

The shading of objects can also be adjusted per face, edge, or vertex.

Reference anchor: `modeling_meshes_normals_custom`. ^rst-16b24155fe7ed35b

### Custom Split Normals

Section anchor. ^rst-49c2b8e5716a57de

Custom split normals are a way to tweak/fake shading by pointing normals towards
other directions than the default, auto-computed ones. It is mostly used in game development,
where it helps counterbalance some issues generated by low-poly objects
(the most common examples are low-poly trees, bushes, grass, etc. and the 'rounded' corners).

Blender supports custom normals on a 'smooth fan' base, defined as a set of neighbor face corners
sharing the same vertex and 'linked' by smooth edges. This means you can have normals per face corners,
per a set of neighbor face corners, or per vertex.

Custom split normal data is stored as the `custom_normal`
[Attribute](../geometry_nodes/attributes_reference.md) on the face corner [Domain](../geometry_nodes/attributes_reference.md#^rst-61216617675fb2cb).

**Tip**
The computation of custom split normals can be disabled to improve performance.
This option can be found in the [Simplify Rendering Settings](../../render/cycles/render_settings/simplify.md#^rst-b19892d3b922c484).

#### Free Normals

Section anchor. ^rst-fbce3d8b43eea115

Free normals are a type of custom normal stored directly as direction vectors in object space.
Unlike traditional custom normals, which are defined relative to the surrounding geometry
(known as tangent or corner fan space),
free normals are independent of mesh topology and do not rely on smooth groups or edge connectivity.

Because they are simple vectors, free normals are:

- Efficient: Fast to evaluate, significantly improving viewport performance compared to tangent space normals.
- Lightweight: Require less memory, especially beneficial for dense or heavily instanced meshes.
- Static: They do not automatically update when the mesh is deformed (e.g. through modifiers or animations),
so they are best suited for static geometry or cases where performance is critical.

Free normals can be assigned using the [Set Mesh Normal Node](../geometry_nodes/mesh/write/set_mesh_normal.md) in Free mode,
and stored on the vertex, face, or face corner domain depending on the desired granularity.

#### Editing Custom Split Normals

Section anchor. ^rst-cee60519474795de

**UI reference**
:Mode:      Edit Mode
:Menu:      **Mesh → Normals**
:Shortcut:  **Alt-N**
There are a number of tools for editing custom split normals.
The custom normal mesh edit tools can affect all normals (the default), or only selected ones.
To select a custom normal associated with a particular vertex and face:

- Make the element selection mode both Vertex and Face (use **Shift-LMB** to enable the second one).
- Select one or more vertices, then select a face.
This can be repeated to select more vertices and a different face and so on.
It is easiest to see the effect of these tools if you turn on
the Edit Mode Overlays option *Display vertex-per-face normals as lines*.

**See also**
[Editing Normals](editing/mesh/normals.md).
### Importing Custom Split Normals

Section anchor. ^rst-9dfc855e77efa314

Some tools, particularly those used in CAD (Computer-Aided Design), tend to generate irregular geometry
when tessellating their objects into meshes (very thin and long triangles, etc.).
Auto-computed normals on such geometry often gives bad artifacts,
so it is important to be able to import and use the normals as generated by the CAD tool itself.

**Note**
Currently, only the [FBX Importer](../../files/import_export/fbx.md) and
[Alembic Importer](../../files/import_export/alembic.md) are capable of importing custom normals.

Reference anchor: `modeling_meshes_structure_topology`. ^rst-ee4c4d0138b49d7b

## Topology

Section anchor. ^rst-0e0492ba6fb1e61d

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/structure.rst#L194).

### Loops

Section anchor. ^rst-266403286c013f9d

Reference anchor: `fig-mesh-topo-loop`. ^rst-c59643dd7fbb060c

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_structure_edge-face-loops.png).
Edge and face loops.

*Edge* and *face* loops are sets of faces or edges that form continuous "loops" as shown in
Fig. [fig-mesh-topo-loop](structure.md#^rst-c59643dd7fbb060c).

In the image above, loops that do not end in poles are cyclic (1 and 3).
They start and end at the same vertex and divide the model into two partitions.
Loops can be a quick and powerful tool to work with specific,
continuous regions of a mesh and are a prerequisite for organic character animation.
For a detailed description of how to work with loops in Blender, see:
[bpy.ops.mesh.loop_multi_select](selecting/loops.md#^rst-2b3967af2981567f).

**Note**
Note that loops (2 and 4) do not go around the whole model.
Loops stop at so-called poles because there is no unique way to continue a loop from a pole.
Poles are vertices that are connected to either three, five, or more edges. Accordingly,
vertices connected to exactly one, two or four edges are not poles.

Reference anchor: `modeling-mesh-structure-edge-loops`. ^rst-d94ea50511b13b3f

### Edge Loops
Loops (1 and 2) in Fig. [fig-mesh-topo-loop](structure.md#^rst-c59643dd7fbb060c) are edge loops.
They connect vertices so that each one on the loop has exactly two neighbors that are not on
the loop and placed on both sides of the loop (except the start and end vertex in case of poles).

Edge loops are an important concept especially in organic (subsurface)
modeling and character animation. When used correctly, they allow you to build models with
relatively few vertices that look very natural when used as subdivision surfaces and
deform very well in animation.

Take Fig. [fig-mesh-topo-loop](structure.md#^rst-c59643dd7fbb060c) in organic modeling as an example: the edge loops follow
the natural contours and deformation lines of the skin and the underlying muscles.
The loops are denser in areas that deform more when the character moves, for example at the shoulders or knees.

Further details on working with edge loops can be found in [bpy.ops.mesh.loop_multi_select](selecting/loops.md#^rst-2b3967af2981567f).

### Face Loops
These are a logical extension of edge loops in that they consist of the faces between
two edge loops, as shown in loops (3 and 4) in Fig. [fig-mesh-topo-loop](structure.md#^rst-c59643dd7fbb060c).
Note that for non-circular loops (4)
the faces containing the poles are not included in a face loop.

Further details on working with face loops can be found in
[Face Loop Selection](selecting/loops.md#^rst-9b40dfd6adbc579e).

### Poles

Section anchor. ^rst-7e8f34a451e2a972

See [N-poles & E-poles ](https://blender.stackexchange.com/a/133676/55).

### Non-Manifold

Section anchor. ^rst-bda3c4965751dde1

See [Non-manifold](../../glossary/index.md#^rst-7e4ad345ea173bd9).

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/structure.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/structure.html)

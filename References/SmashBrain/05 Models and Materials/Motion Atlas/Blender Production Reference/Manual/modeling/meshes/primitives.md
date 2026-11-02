---
title: "Mesh Primitives"
source_type: imported-reference
review_status: imported-unreviewed
source_commit: e5c0c74ac812dbc0b3975a00b461c0ef6d953d74
source_path: modeling/meshes/primitives.rst
source_url: https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/primitives.rst
license: CC-BY-SA-4.0
rights_holder_attribution: Blender Documentation Team
tags: [blender, source-reference, imported-unreviewed]
---

> **Imported reference, not a new research study.** Blender Documentation Team, [Blender Manual](https://docs.blender.org/manual/en/dev/), pinned [source](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/primitives.rst). Main-development snapshot `e5c0c74ac812`; compatibility with the installed Blender version is unverified.
>
> Licensed prose and this format adaptation: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: RST converted to Markdown; source anchors/navigation adapted; figures/videos linked rather than copied; code/literal examples and non-rendered comments conservatively omitted with notices. Includes are linked rather than expanded; complex tables retain labeled rows. [Import notes](../../../README.md) and [full license](../../../LICENSE.txt).

# Mesh Primitives

Section anchor. ^rst-fa5cca8a7b9b170f

**UI reference**
:Mode:      Object Mode, Edit Mode
:Menu:      **Add → Mesh**
:Shortcut:  **Shift-A**
Meshes are the most common object type used in 3D scenes.
Blender provides a variety of built-in mesh primitives that serve as starting points for modeling.
These primitives can be added in both Object Mode and Edit Mode, where they appear at the location of the 3D Cursor.

> **Import omission — non-rendered-editorial-comment.** [Read the pinned original](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/primitives.rst#L16).

> **Source figure omitted from local archive.** [Open original figure reference](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/images/modeling_meshes_primitives_all.png).
Blender's standard mesh primitives.

**Tip**
Planar meshes like *Plane*, *Circle*, and *Grid* can become three-dimensional
by moving vertices out of their original plane.

**Note**
Additional primitives can be enabled through add-on extensions.
See [Get Extensions](../../editors/preferences/extensions.md) for more information.

## Common Options

Section anchor. ^rst-3374e284f03ddf74

These options can be specified in the [bpy.ops.screen.redo_last](../../interface/undo_redo.md#^rst-aef268894086f8e8) panel,
which appears when the object is created.
Options included in more than one primitive are:

**Generate UVs**
Generates a default UV unwrapping of new geometry.
This will be defined in the first UV layer (which will get added if needed).
**Align to View, Location, Rotation**
See [Common Object Options](../../scene_layout/object/types.md#^rst-8dbaad80df5c1a4c).

Reference anchor: `bpy.ops.mesh.primitive_plane_add`. ^rst-64b69a6cd74956e0

## Plane

Section anchor. ^rst-5285a7a0eae425ee

The standard plane is a single quad face composed of four vertices, four edges, and one face.
It lies flat and has no thickness, making it a purely two-dimensional object.

Planes are commonly used to represent surfaces such as floors, walls, tabletops, or mirrors.
They are also frequently used as emitter objects, camera backgrounds, or for projection mapping.

**Size**
Sets the width and height of the plane (the full extent from edge to edge).

**See also**
[Mesh Plane](import_images_as_planes.md#^rst-a5d2d4d538a5740c) allows importing an image as a textured plane.
The plane's dimensions are automatically scaled to match the image's aspect ratio.

**Tip**
Planes are useful as a starting point for modeling panels, ceilings, cloth simulations, or sculpting surfaces.
Apply modifiers like *Subdivision Surface* or *Displace* to turn a flat plane into complex geometry.

**Contents**
> Contents option: :hidden:
- [Mesh Plane](import_images_as_planes.md)
Reference anchor: `bpy.ops.mesh.primitive_cube_add`. ^rst-aa719dd9c8a3f87b

## Cube

Section anchor. ^rst-a3601bd0400dda70

Adds a standard cube mesh composed of six quad faces, eight vertices, and twelve edges.
This is one of the most basic and frequently used primitives in modeling,
serving as a starting point for creating boxes, crates, buildings, or sculpting bases.

**Size**
Sets the total width, height, and depth of the cube (i.e., the full diameter along each axis).
A size of 2 creates a cube that spans from -1 to +1 on all axes.

**Tip**
The cube is ideal for hard-surface modeling and is commonly used as a base for applying
modifiers such as *Subdivision Surface*, *Boolean*, or *Bevel*.

Reference anchor: `bpy.ops.mesh.primitive_circle_add`. ^rst-e44bd42368f99895

## Circle

Section anchor. ^rst-1972f1b21d8d989f

Adds a flat, 2D ring of vertices forming a polygonal approximation of a circle.
This primitive is useful as a starting point for cylindrical objects, holes, pipe ends,
or extrusion-based modeling workflows.

**Vertices**
Number of vertices used to define the perimeter of the circle.
Higher values result in a smoother shape.
**Fill Type**
Sets how the center of the circle is filled:

- :Triangle Fan: Fills the circle with triangular faces sharing a central vertex.
- :N-gon: Fills the center with a single N-gon face.
- :Nothing: Leaves the circle unfilled; only the perimeter vertices are created.
**Radius**
Distance from the center to the outer edge of the circle.

Reference anchor: `bpy.ops.mesh.primitive_quad_sphere_add`. ^rst-315d275620053193

## Quad Sphere

Section anchor. ^rst-1455dc556ebb5d39

A quad sphere is built by subdividing a cube and projecting the result onto a sphere,
so the surface is made entirely of quads.
The topology is close to uniform over the whole surface,
which makes it well suited to sculpting and [Subdivision Surface](../../glossary/index.md#^rst-9d0c6555f5036eac) modeling.

**Segments**
Number of faces along each edge of the underlying cube.
**Method**
The mapping used to project the cube onto the sphere:

**:Even Area:**
Distributes the area evenly between faces, giving the most uniform face sizes.
**:Even Angle:**
Places vertices at an even angle, so the profile along each axis forms an exact circle.
Useful when the sphere is halved and connected with other circular shapes such as cylinders.
**Radius**
Distance from the center to the outer surface of the sphere.

Reference anchor: `bpy.ops.mesh.primitive_uv_sphere_add`. ^rst-2ccce61494a33698

## UV Sphere

Section anchor. ^rst-9ebd1912ad40705a

A UV sphere is composed of quad faces arranged in horizontal rings and vertical segments,
with triangle fans at the poles. This structure mirrors how textures are typically mapped
in 2D (hence the name "UV" sphere), making it well-suited for texturing.

It resembles lines of latitude and longitude on a globe, which also makes it useful for
planetary models or spherical shapes with pole-to-pole UV seams.

**Segments**
Number of vertical segments (longitudinal divisions).
These are like meridians on a globe, running from the north to south pole.
**Rings**
Number of horizontal segments (latitudinal divisions).
These are like parallels on a globe, stacked from top to bottom.

**Note**
Rings correspond to face loops, not edge loops, so the actual number of visible edge loops is one less.

**Radius**
Distance from the center to the outer surface of the sphere.

**Tip**
For clean shading, enable *Smooth Shading* and apply a *Subdivision Surface* modifier.

Reference anchor: `bpy.ops.mesh.primitive_ico_sphere_add`. ^rst-772cde8c2393455f

## Icosphere

Section anchor. ^rst-6bfd2a15b33253d1

An icosphere is a sphere built from equilateral triangles
and has a more uniform distribution of vertices compared to a UV sphere.
This makes it ideal for sculpting, simulations, or applications where topological regularity is important.

It is created by recursively subdividing the faces of an icosahedron, which is a polyhedron with 20 triangular faces.

**Subdivisions**
Number of recursive subdivision steps.
Each step splits every triangle into four new triangles, increasing the mesh resolution exponentially.

  - Subdivision Level 1 creates the base icosahedron.
  - Higher levels smooth the surface and increase vertex count.

**Warning**
Subdividing an icosphere quickly increases the vertex count.
For example, 10 subdivisions generate over 5 million triangles and may crash Blender.
**Radius**
Distance from the center to the outer surface of the sphere.

**Tip**
Icospheres are often used in simulations, particle emitters,
and sculpting workflows where uniformity and triangle-only topology are beneficial.

Reference anchor: `bpy.ops.mesh.primitive_cylinder_add`. ^rst-dcbca082dc372e92

## Cylinder

Section anchor. ^rst-303f6b406d4d3172

Creates a cylindrical mesh composed of two circular ends and vertical faces.
This shape is commonly used to model objects like handles, rods, pillars, and barrels.

**Vertices**
Number of vertices used to define the circular ends.
Higher values result in a smoother circular profile.
**Radius**
Radius of the cylinder's circular ends, measured from the center to the perimeter.
**Depth**
Height of the cylinder along the Z axis.
**Cap Fill Type**
Determines how the top and bottom of the cylinder are filled:

**:Nothing:**
No end caps are added. Only the side faces are created, forming a tube.
Useful for modeling pipes or hollow containers.
**:N-gon:**
Each end is filled with a single N-gon face.
**:Triangle Fan:**
Each end is filled with triangular faces sharing a central vertex.

Reference anchor: `bpy.ops.mesh.primitive_cone_add`. ^rst-41d044f0cee9e5d3

## Cone

Section anchor. ^rst-f4ac27500040dd04

Creates a cone- or pyramid-shaped mesh. Useful for modeling objects like spikes, traffic cones, or wizard hats.
You can also create frustums (truncated cones) or simple pyramids by adjusting the top radius.

**Vertices**
Number of vertices used to define the circular base (or polygon base in the case of a pyramid).
Higher values produce smoother curves.
**Radius 1**
Radius of the base of the cone (bottom circle).
**Radius 2**
Radius of the tip (top circle). A value of 0 creates a standard cone with a pointed tip.
Non-zero values result in a frustum shape.
**Depth**
Height of the cone along the Z axis.
**Cap Fill Type**
Determines how the base of the cone is filled:

**:Nothing:**
No bottom cap is added. Only the side faces are created.
Useful for creating open containers or hollow cones.
- :N-gon: Fills the base with a single N-gon face.
- :Triangle Fan: Fills the base with triangular faces sharing a central vertex.

**Tip**
To create a pyramid, set *Vertices* to 4 and use *N-gon* or *Triangle Fan* as the cap type.
Adjust *Radius 2* to 0 to keep the top pointed.

Reference anchor: `bpy.ops.mesh.primitive_torus_add`. ^rst-18af8f39d6304de2

## Torus

Section anchor. ^rst-bc3d15d3546786fb

A doughnut-shaped primitive created by rotating a circle around an axis.
This shape is commonly used for rings, pipes, and stylized details.

**Operator Presets**
Saved torus settings that can be reused.
These are stored as Python scripts in the presets directory.
**Major Segments**
Number of segments that make up the main circular ring of the torus.
Think of this as the number of steps in the spin operation around the central axis.
**Minor Segments**
Number of segments making up the circular cross-section of the torus.
Each segment is rotated around the main ring.
**Dimensions Mode**
Selects the method used to define the shape and size of the torus:

**:Major/Minor:**
Define the torus using the radius of the main ring and the radius of the cross-sectional circle.
**:Exterior/Interior:**
Define the torus using the total outer radius and the radius of the central hole.

**Major Radius **Major/Minor****
Distance from the center of the torus to the center of the cross section.
**Minor Radius **Major/Minor****
Radius of the cross-sectional circle (thickness of the ring).
**Exterior Radius **Exterior/Interior****
Total radius from the center of the torus to its outer edge.
**Interior Radius **Exterior/Interior****
Radius of the hole at the center of the torus.

Reference anchor: `bpy.ops.mesh.primitive_grid_add`. ^rst-6d9f0d97bbd79c10

## Grid

Section anchor. ^rst-cc58e4af00e9e735

A regular grid composed of quadrilateral faces, useful as a base for landscapes, cloth, or organic surfaces.
You can increase the number of subdivisions to create a more detailed mesh suitable for sculpting or simulation.

**X Subdivisions**
Number of face spans along the X axis.
**Y Subdivisions**
Number of face spans along the Y axis.
**Size**
Sets the width and height of the plane (the full extent from edge to edge).

Reference anchor: `bpy.ops.mesh.primitive_monkey_add`. ^rst-01e24f184f35356e

## Monkey

Section anchor. ^rst-8e176aeb8ab83700

Adds a stylized monkey head mesh named "Suzanne".
Suzanne is a gift from old NaN to the community and
remains in Blender as a playful "Easter egg" and is widely recognized as Blender's mascot.

This primitive is commonly used for testing materials, lighting setups, and modifiers such as
[Subdivision Surface](../../glossary/index.md#^rst-9d0c6555f5036eac).

It serves a similar purpose to well-known test models like the
[Utah Teapot ](https://en.wikipedia.org/wiki/Utah_teapot) or the
[Stanford Bunny ](https://en.wikipedia.org/wiki/Stanford_Bunny).

**Size**
Controls the overall scale of the mesh.

---

[Reference library index](../../../INDEX.md) · [Pinned original RST](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/modeling/meshes/primitives.rst) · [Current upstream rendered page; may differ](https://docs.blender.org/manual/en/dev/modeling/meshes/primitives.html)

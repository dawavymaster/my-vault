---
title: "Godot 4.7 - Node type customization using name suffixes"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "assets-pipeline"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.rst) · [Unmodified local source](../../../../Source%20Files/tutorials/assets_pipeline/importing_3d_scenes/node_type_customization.rst) · [CC-BY-3.0 license](../../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Node type customization using name suffixes


Many times, when editing a scene, there are common tasks that need to be done
after exporting:

- Adding collision detection to objects.
- Setting objects as navigation meshes.
- Deleting nodes that are not used in the game engine (like specific lights used
  for modeling).

To simplify this workflow, Godot offers several suffixes that can be added to
the names of the objects in your 3D modeling software. When imported, Godot
will detect suffixes in object names and will perform actions automatically.


**Warning:** 


    All the suffixes described below can be used with `-`, `$`, and `_` and are
    **case-insensitive**.


## Opting out


If you do not want Godot to perform any of the actions described below, you
can set the `nodes/use_node_type_suffixes` import option to `false`.
This will disable all node type suffixes, which keeps nodes the same type
as the original file indicated. However, the `-noimp` suffix will still
be respected, as well as non-node suffixes like `-vcol` or `-loop`.

Alternatively, you can completely opt out of all name suffixes by setting
the `nodes/use_name_suffixes` import option to `false`. This will
completely stop the general scene import code from looking at name suffixes.
However, the format-specific import code may still look at name suffixes,
such as the glTF importer checking for the `-loop` suffix.

Disabling these options makes editor-imported files more similar to the
original files, and more similar to importing files at runtime.
For an import workflow that works at runtime, gives more predictable
results, and only has explicitly defined behavior, consider setting these
options to `false` and using [class_GLTFDocumentExtension](../../../classes/class_gltfdocumentextension.md) instead.


## Remove nodes and animations (-noimp)


Nodes and animations that have the `-noimp` suffix will be removed at
import time no matter what their type is. They will not appear in the
imported scene.

This is equivalent to enabling **Skip Import** for a node in the Advanced Import
Settings dialog.


## Create collisions (-col, -convcol, -colonly, -convcolonly)


The option `-col` will work only for Mesh objects. If it is detected, a child
static collision node will be added, using the same geometry as the mesh. This
will create a triangle mesh collision shape, which is a slow, but accurate
option for collision detection. This option is usually what you want for level
geometry (but see also `-colonly` below).

The option `-convcol` will create a [class_ConvexPolygonShape3D](../../../classes/class_convexpolygonshape3d.md) instead of
a [class_ConcavePolygonShape3D](../../../classes/class_concavepolygonshape3d.md). Unlike triangle meshes which can be concave,
a convex shape can only accurately represent a shape that doesn't have any
concave angles (a pyramid is convex, but a hollow box is concave). Due to this,
convex collision shapes are generally not suited for level geometry. When
representing simple enough meshes, convex collision shapes can result in better
performance compared to a triangle collision shape. This option is ideal for
simple or dynamic objects that require mostly-accurate collision detection.

However, in both cases, the visual geometry may be too complex or not smooth
enough for collisions. This can create physics glitches and slow down the engine
unnecessarily.

To solve this, the `-colonly` modifier exists. It will remove the mesh upon
importing and will create a [class_StaticBody3D](../../../classes/class_staticbody3d.md) collision instead.
This helps the visual mesh and actual collision to be separated.

The option `-convcolonly` works in a similar way, but will create a

With Collada files, the option `-colonly` can also be used with Blender's
empty objects. On import, it will create a [class_StaticBody3D](../../../classes/class_staticbody3d.md) with a
collision node as a child. The collision node will have one of a number of
predefined shapes, depending on Blender's empty draw type:


[Source figure: importing_3d_scenes_blender_empty_draw_types.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/assets_pipeline/importing_3d_scenes/img/importing_3d_scenes_blender_empty_draw_types.webp)


   Choosing a draw type for an Empty on creation in Blender

- Single arrow will create a [class_SeparationRayShape3D](https://docs.godotengine.org/en/4.7/classes/class_separationrayshape3d.html).
- Cube will create a [class_BoxShape3D](https://docs.godotengine.org/en/4.7/classes/class_boxshape3d.html).
- Image will create a [class_WorldBoundaryShape3D](https://docs.godotengine.org/en/4.7/classes/class_worldboundaryshape3d.html).
- Sphere (and the others not listed) will create a [class_SphereShape3D](https://docs.godotengine.org/en/4.7/classes/class_sphereshape3d.html).

When possible, **try to use a few primitive collision shapes** instead of triangle
mesh or convex shapes. Primitive shapes often have the best performance and
reliability.


**Note:** 


    For better visibility on Blender's editor, you can set the "X-Ray" option
    on collision empties and set some distinct color for them by changing
    **Edit > Preferences > Themes > 3D Viewport > Empty**.

    If using Blender 2.79 or older, follow these steps instead:
    **User Preferences > Themes > 3D View > Empty**.


**Seealso:** 


    See [doc_collision_shapes_3d](../../physics/collision_shapes_3d.md) for a comprehensive overview of collision
    shapes.


## Create Occluder (-occ, -occonly)


If a mesh is imported with the `-occ` suffix an [class_occluder3D](https://docs.godotengine.org/en/4.7/classes/class_occluder3d.html) node
will be created based on the geometry of the mesh, it does not replace the mesh.
A mesh node with the `-occonly` suffix will be converted to an


## Create navigation (-navmesh)


A mesh node with the `-navmesh` suffix will be converted to a navigation mesh.
The original Mesh object will be removed at import-time.


## Create a VehicleBody (-vehicle)


A mesh node with the `-vehicle` suffix will be imported as a child to a


## Create a VehicleWheel (-wheel)


A mesh node with the `-wheel` suffix will be imported as a child to a


## Rigid Body (-rigid)


A mesh node with the `-rigid` suffix will be imported as a [class_RigidBody3D](../../../classes/class_rigidbody3d.md).


## Animation loop (-loop, -cycle)


Animation clips in the source 3D file that start or end with the token `loop` or `cycle`
will be imported as a Godot [class_Animation](../../../classes/class_animation.md) with the loop flag set.
**Unlike the other suffixes described above, this does not require a hyphen.**

In Blender, this requires using the NLA Editor and naming the Action with the `loop` or
`cycle` prefix or suffix.


## Material alpha (-alpha)


A material with the `-alpha` suffix will be imported with the


## Material vertex color (-vcol)


A material with the `-vcol` suffix will be imported with the

Related: [Assets Pipeline hub](../../../../Topic%20Hubs/Assets%20Pipeline.md) · [Library index](../../../../INDEX.md) · [GLTFDocumentExtension](../../../classes/class_gltfdocumentextension.md) · [ConvexPolygonShape3D](../../../classes/class_convexpolygonshape3d.md) · [ConcavePolygonShape3D](../../../classes/class_concavepolygonshape3d.md) · [StaticBody3D](../../../classes/class_staticbody3d.md) · [Collision shapes (3D)](../../physics/collision_shapes_3d.md) · [VehicleBody3D](../../../classes/class_vehiclebody3d.md) · [VehicleWheel3D](../../../classes/class_vehiclewheel3d.md) · [RigidBody3D](../../../classes/class_rigidbody3d.md) · [Animation](../../../classes/class_animation.md) · [BaseMaterial3D](../../../classes/class_basematerial3d.md)

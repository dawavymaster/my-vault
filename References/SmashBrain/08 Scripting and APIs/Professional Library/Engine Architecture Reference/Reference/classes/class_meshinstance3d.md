---
title: "Godot 4.7 - MeshInstance3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_meshinstance3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_meshinstance3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_meshinstance3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MeshInstance3D


**Inherits:** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [SoftBody3D](class_softbody3d.md)

Node that instances meshes into a scenario.



## Description


MeshInstance3D is a node that takes a [Mesh](class_mesh.md) resource and adds it to the current scenario by creating an instance of it. This is the class most often used to render 3D geometry and can be used to instance a single [Mesh](class_mesh.md) in many places. This allows reusing geometry, which can save on resources. When a [Mesh](class_mesh.md) has to be instantiated more than thousands of times at close proximity, consider using a [MultiMesh](class_multimesh.md) in a [MultiMeshInstance3D](https://docs.godotengine.org/en/4.7/classes/class_multimeshinstance3d.html) instead.



## Tutorials


- [3D Material Testers Demo](https://godotengine.org/asset-library/asset/2742)

- [3D Kinematic Character Demo](https://godotengine.org/asset-library/asset/2739)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [Third Person Shooter (TPS) Demo](https://godotengine.org/asset-library/asset/2710)



## Properties




```text
+---------------------------------+---------------------------------------------------------+------------------+
| :ref:`Mesh<class_Mesh>`         | :ref:`mesh<class_MeshInstance3D_property_mesh>`         |                  |
+---------------------------------+---------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`skeleton<class_MeshInstance3D_property_skeleton>` | ``NodePath("")`` |
+---------------------------------+---------------------------------------------------------+------------------+
| :ref:`Skin<class_Skin>`         | :ref:`skin<class_MeshInstance3D_property_skin>`         |                  |
+---------------------------------+---------------------------------------------------------+------------------+
```




## Methods




```text
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ArrayMesh<class_ArrayMesh>`         | :ref:`bake_mesh_from_current_blend_shape_mix<class_MeshInstance3D_method_bake_mesh_from_current_blend_shape_mix>`\ (\ existing\: :ref:`ArrayMesh<class_ArrayMesh>` = null\ )                                   |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ArrayMesh<class_ArrayMesh>`         | :ref:`bake_mesh_from_current_skeleton_pose<class_MeshInstance3D_method_bake_mesh_from_current_skeleton_pose>`\ (\ existing\: :ref:`ArrayMesh<class_ArrayMesh>` = null\ )                                       |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`create_convex_collision<class_MeshInstance3D_method_create_convex_collision>`\ (\ clean\: :ref:`bool<class_bool>` = true, simplify\: :ref:`bool<class_bool>` = false\ )                                  |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`create_debug_tangents<class_MeshInstance3D_method_create_debug_tangents>`\ (\ )                                                                                                                          |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`create_multiple_convex_collisions<class_MeshInstance3D_method_create_multiple_convex_collisions>`\ (\ settings\: :ref:`MeshConvexDecompositionSettings<class_MeshConvexDecompositionSettings>` = null\ ) |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`create_trimesh_collision<class_MeshInstance3D_method_create_trimesh_collision>`\ (\ )                                                                                                                    |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                     | :ref:`find_blend_shape_by_name<class_MeshInstance3D_method_find_blend_shape_by_name>`\ (\ name\: :ref:`StringName<class_StringName>`\ )                                                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Material<class_Material>`           | :ref:`get_active_material<class_MeshInstance3D_method_get_active_material>`\ (\ surface\: :ref:`int<class_int>`\ ) |const|                                                                                     |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                     | :ref:`get_blend_shape_count<class_MeshInstance3D_method_get_blend_shape_count>`\ (\ ) |const|                                                                                                                  |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`                 | :ref:`get_blend_shape_value<class_MeshInstance3D_method_get_blend_shape_value>`\ (\ blend_shape_idx\: :ref:`int<class_int>`\ ) |const|                                                                         |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`SkinReference<class_SkinReference>` | :ref:`get_skin_reference<class_MeshInstance3D_method_get_skin_reference>`\ (\ ) |const|                                                                                                                        |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Material<class_Material>`           | :ref:`get_surface_override_material<class_MeshInstance3D_method_get_surface_override_material>`\ (\ surface\: :ref:`int<class_int>`\ ) |const|                                                                 |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                     | :ref:`get_surface_override_material_count<class_MeshInstance3D_method_get_surface_override_material_count>`\ (\ ) |const|                                                                                      |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`set_blend_shape_value<class_MeshInstance3D_method_set_blend_shape_value>`\ (\ blend_shape_idx\: :ref:`int<class_int>`, value\: :ref:`float<class_float>`\ )                                              |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`set_surface_override_material<class_MeshInstance3D_method_set_surface_override_material>`\ (\ surface\: :ref:`int<class_int>`, material\: :ref:`Material<class_Material>`\ )                             |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_mesh**\ (\ value\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_mesh**\ (\ )

The [Mesh](class_mesh.md) resource for the instance.


----





- |void| **set_skeleton_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_skeleton_path**\ (\ )


**Note:** The default value of this property has changed in Godot 4.6. Enable [ProjectSettings.animation/compatibility/default_parent_skeleton_in_mesh_instance_3d](class_projectsettings.md) if the old behavior is needed for compatibility.


----





- |void| **set_skin**\ (\ value\: [Skin](class_skin.md)\ )
- [Skin](class_skin.md) **get_skin**\ (\ )

The [Skin](class_skin.md) to be used by this instance.


----



## Method Descriptions





Takes a snapshot from the current [ArrayMesh](class_arraymesh.md) with all blend shapes applied according to their current weights and bakes it to the provided `existing` mesh. If no `existing` mesh is provided a new [ArrayMesh](class_arraymesh.md) is created, baked and returned. Mesh surface materials are not copied.

**Performance:** [Mesh](class_mesh.md) data needs to be received from the GPU, stalling the [RenderingServer](class_renderingserver.md) in the process.


----




Takes a snapshot of the current animated skeleton pose of the skinned mesh and bakes it to the provided `existing` mesh. If no `existing` mesh is provided a new [ArrayMesh](class_arraymesh.md) is created, baked, and returned. Requires a skeleton with a registered skin to work. Blendshapes are ignored. Mesh surface materials are not copied.

**Performance:** [Mesh](class_mesh.md) data needs to be retrieved from the GPU, stalling the [RenderingServer](class_renderingserver.md) in the process.


----



|void| **create_convex_collision**\ (\ clean\: [bool](class_bool.md) = true, simplify\: [bool](class_bool.md) = false\ ) `🔗`

This helper creates a [StaticBody3D](class_staticbody3d.md) child node with a [ConvexPolygonShape3D](class_convexpolygonshape3d.md) collision shape calculated from the mesh geometry. It's mainly used for testing.

If `clean` is `true` (default), duplicate and interior vertices are removed automatically. You can set it to `false` to make the process faster if not needed.

If `simplify` is `true`, the geometry can be further simplified to reduce the number of vertices. Disabled by default.


----



|void| **create_debug_tangents**\ (\ ) `🔗`

This helper creates a **MeshInstance3D** child node with gizmos at every vertex calculated from the mesh geometry. It's mainly used for testing.


----



|void| **create_multiple_convex_collisions**\ (\ settings\: [MeshConvexDecompositionSettings](class_meshconvexdecompositionsettings.md) = null\ ) `🔗`

This helper creates a [StaticBody3D](class_staticbody3d.md) child node with multiple [ConvexPolygonShape3D](class_convexpolygonshape3d.md) collision shapes calculated from the mesh geometry via convex decomposition. The convex decomposition operation can be controlled with parameters from the optional `settings`.


----



|void| **create_trimesh_collision**\ (\ ) `🔗`

This helper creates a [StaticBody3D](class_staticbody3d.md) child node with a [ConcavePolygonShape3D](class_concavepolygonshape3d.md) collision shape calculated from the mesh geometry. It's mainly used for testing.


----




Returns the index of the blend shape with the given `name`. Returns `-1` if no blend shape with this name exists, including when `mesh` is `null`.


----




Returns the [Material](class_material.md) that will be used by the [Mesh](class_mesh.md) when drawing. This can return the [GeometryInstance3D.material_override](class_geometryinstance3d.md), the surface override [Material](class_material.md) defined in this **MeshInstance3D**, or the surface [Material](class_material.md) defined in the `mesh`. For example, if [GeometryInstance3D.material_override](class_geometryinstance3d.md) is used, all surfaces will return the override material.

Returns `null` if no material is active, including when `mesh` is `null`.


----




Returns the number of blend shapes available. Produces an error if `mesh` is `null`.


----




Returns the value of the blend shape at the given `blend_shape_idx`. Returns `0.0` and produces an error if `mesh` is `null` or doesn't have a blend shape at that index.


----




Returns the internal [SkinReference](class_skinreference.md) containing the skeleton's [RID](class_rid.md) attached to this RID. See also [Resource.get_rid()](class_resource.md), [SkinReference.get_skeleton()](class_skinreference.md), and [RenderingServer.instance_attach_skeleton()](class_renderingserver.md).


----




Returns the override [Material](class_material.md) for the specified `surface` of the [Mesh](class_mesh.md) resource. See also `get_surface_override_material_count()`.

**Note:** This returns the [Material](class_material.md) associated to the **MeshInstance3D**'s Surface Material Override properties, not the material within the [Mesh](class_mesh.md) resource. To get the material within the [Mesh](class_mesh.md) resource, use [Mesh.surface_get_material()](class_mesh.md) instead.


----




Returns the number of surface override materials. This is equivalent to [Mesh.get_surface_count()](class_mesh.md). See also `get_surface_override_material()`.


----



|void| **set_blend_shape_value**\ (\ blend_shape_idx\: [int](class_int.md), value\: [float](class_float.md)\ ) `🔗`

Sets the value of the blend shape at `blend_shape_idx` to `value`. Produces an error if `mesh` is `null` or doesn't have a blend shape at that index.


----



|void| **set_surface_override_material**\ (\ surface\: [int](class_int.md), material\: [Material](class_material.md)\ ) `🔗`

Sets the override `material` for the specified `surface` of the [Mesh](class_mesh.md) resource. This material is associated with this **MeshInstance3D** rather than with `mesh`.

**Note:** This assigns the [Material](class_material.md) associated to the **MeshInstance3D**'s Surface Material Override properties, not the material within the [Mesh](class_mesh.md) resource. To set the material within the [Mesh](class_mesh.md) resource, use [Mesh.surface_set_material()](class_mesh.md) instead.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [SoftBody3D](class_softbody3d.md) · [Mesh](class_mesh.md) · [MultiMesh](class_multimesh.md) · [NodePath](class_nodepath.md) · [Skin](class_skin.md) · [ArrayMesh](class_arraymesh.md) · [bool](class_bool.md) · [MeshConvexDecompositionSettings](class_meshconvexdecompositionsettings.md) · [int](class_int.md) · [StringName](class_stringname.md) · [Material](class_material.md) · [float](class_float.md) · [SkinReference](class_skinreference.md) · [Skeleton3D](class_skeleton3d.md) · [ProjectSettings](class_projectsettings.md) · [RenderingServer](class_renderingserver.md) · [StaticBody3D](class_staticbody3d.md) · [ConvexPolygonShape3D](class_convexpolygonshape3d.md) · [ConcavePolygonShape3D](class_concavepolygonshape3d.md)

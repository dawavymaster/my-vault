---
title: "Godot 4.7 - CSGShape3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_csgshape3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_csgshape3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_csgshape3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CSGShape3D


**Inherits:** [GeometryInstance3D](class_geometryinstance3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [CSGCombiner3D](class_csgcombiner3d.md), [CSGPrimitive3D](https://docs.godotengine.org/en/4.7/classes/class_csgprimitive3d.html)

The CSG base class.



## Description


This is the CSG base class that provides CSG operation support to the various CSG nodes in Godot.

**Performance:** CSG nodes are only intended for prototyping as they have a significant CPU performance cost. Consider baking final CSG operation results into static geometry that replaces the CSG nodes.

Individual CSG root node results can be baked to nodes with static resources with the editor menu that appears when a CSG root node is selected.

Individual CSG root nodes can also be baked to static resources with scripts by calling `bake_static_mesh()` for the visual mesh or `bake_collision_shape()` for the physics collision.

Entire scenes of CSG nodes can be baked to static geometry and exported with the editor glTF scene exporter: **Scene > Export As... > glTF 2.0 Scene...**



## Tutorials


- [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)



## Properties




```text
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                     | :ref:`autosmooth<class_CSGShape3D_property_autosmooth>`                 | ``false`` |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                     | :ref:`calculate_tangents<class_CSGShape3D_property_calculate_tangents>` | ``true``  |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                       | :ref:`collision_layer<class_CSGShape3D_property_collision_layer>`       | ``1``     |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                       | :ref:`collision_mask<class_CSGShape3D_property_collision_mask>`         | ``1``     |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                   | :ref:`collision_priority<class_CSGShape3D_property_collision_priority>` | ``1.0``   |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`Operation<enum_CSGShape3D_Operation>` | :ref:`operation<class_CSGShape3D_property_operation>`                   | ``0``     |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                   | :ref:`smoothing_angle<class_CSGShape3D_property_smoothing_angle>`       | ``50.0``  |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                   | :ref:`snap<class_CSGShape3D_property_snap>`                             |           |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                     | :ref:`use_collision<class_CSGShape3D_property_use_collision>`           | ``false`` |
+---------------------------------------------+-------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ConcavePolygonShape3D<class_ConcavePolygonShape3D>` | :ref:`bake_collision_shape<class_CSGShape3D_method_bake_collision_shape>`\ (\ )                                                                                  |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`ArrayMesh<class_ArrayMesh>`                         | :ref:`bake_static_mesh<class_CSGShape3D_method_bake_static_mesh>`\ (\ )                                                                                          |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                   | :ref:`get_collision_layer_value<class_CSGShape3D_method_get_collision_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                   | :ref:`get_collision_mask_value<class_CSGShape3D_method_get_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                            |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`                                 | :ref:`get_meshes<class_CSGShape3D_method_get_meshes>`\ (\ ) |const|                                                                                              |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                   | :ref:`is_root_shape<class_CSGShape3D_method_is_root_shape>`\ (\ ) |const|                                                                                        |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_collision_layer_value<class_CSGShape3D_method_set_collision_layer_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                                    | :ref:`set_collision_mask_value<class_CSGShape3D_method_set_collision_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ )   |
+-----------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Operation**: `🔗`




Geometry of both primitives is merged, intersecting geometry is removed.




Only intersecting geometry remains, the rest is removed.




The second shape is subtracted from the first, leaving a dent with its shape.


----



## Property Descriptions






- |void| **set_autosmooth**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_autosmooth**\ (\ )

Enables automatic smoothing. This overrides any smoothing on the CSG node and instead uses `smoothing_angle` to calculate normals based on the angle between faces.

Children of a [CSGCombiner3D](class_csgcombiner3d.md) node will be treated as a single mesh.


----





- |void| **set_calculate_tangents**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_calculating_tangents**\ (\ )

Calculate tangents for the CSG shape which allows the use of normal and height maps. This is only applied on the root shape, this setting is ignored on any child. Setting this to `false` can speed up shape generation slightly.


----





- |void| **set_collision_layer**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_layer**\ (\ )

The physics layers this area is in.

Collidable objects can exist in any of 32 different layers. These layers work like a tagging system, and are not visual. A collidable can use these layers to select with which objects it can collide, using the collision_mask property.

A contact is detected if object A is in any of the layers that object B scans, or object B is in any layer scanned by object A. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The physics layers this CSG shape scans for collisions. Only effective if `use_collision` is `true`. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- |void| **set_collision_priority**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_collision_priority**\ (\ )

The priority used to solve colliding when occurring penetration. Only effective if `use_collision` is `true`. The higher the priority is, the lower the penetration into the object will be. This can for example be used to prevent the player from breaking through the boundaries of a level.


----





- |void| **set_operation**\ (\ value\: `Operation`\ )
- `Operation` **get_operation**\ (\ )

The operation that is performed on this shape. This is ignored for the first CSG child node as the operation is between this node and the previous child of this nodes parent.


----





- |void| **set_smoothing_angle**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_smoothing_angle**\ (\ )

When autosmooth is enabled, faces with an angle between them greater than this will be smoothed, while faces with a smaller angle will remain sharp.

Note: An angle lower than 0.1 will cause all smoothing to be disabled, this can be used to increase performance.


----





- |void| **set_snap**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_snap**\ (\ )

**Deprecated:** The CSG library no longer uses snapping.

This property does nothing.


----





- |void| **set_use_collision**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_collision**\ (\ )

Adds a collision shape to the physics engine for our CSG shape. This will always act like a static body. Note that the collision shape is still active even if the CSG shape itself is hidden. See also `collision_mask` and `collision_priority`.


----



## Method Descriptions





Returns a baked physics [ConcavePolygonShape3D](class_concavepolygonshape3d.md) of this node's CSG operation result. Returns an empty shape if the node is not a CSG root node or has no valid geometry.

**Performance:** If the CSG operation results in a very detailed geometry with many faces physics performance will be very slow. Concave shapes should in general only be used for static level geometry and not with dynamic objects that are moving.

**Note:** CSG mesh data updates are deferred, which means they are updated with a delay of one rendered frame. To avoid getting an empty shape or outdated mesh data, make sure to call `await get_tree().process_frame` before using `bake_collision_shape()` in [Node._ready()](class_node.md) or after changing properties on the **CSGShape3D**.


----




Returns a baked static [ArrayMesh](class_arraymesh.md) of this node's CSG operation result. Materials from involved CSG nodes are added as extra mesh surfaces. Returns an empty mesh if the node is not a CSG root node or has no valid geometry.

**Note:** CSG mesh data updates are deferred, which means they are updated with a delay of one rendered frame. To avoid getting an empty mesh or outdated mesh data, make sure to call `await get_tree().process_frame` before using `bake_static_mesh()` in [Node._ready()](class_node.md) or after changing properties on the **CSGShape3D**.


----




Returns whether or not the specified layer of the `collision_layer` is enabled, given a `layer_number` between 1 and 32.


----




Returns whether or not the specified layer of the `collision_mask` is enabled, given a `layer_number` between 1 and 32.


----




Returns an [Array](class_array.md) with two elements, the first is the [Transform3D](class_transform3d.md) of this node and the second is the root [Mesh](class_mesh.md) of this node. Only works when this node is the root shape.

**Note:** CSG mesh data updates are deferred, which means they are updated with a delay of one rendered frame. To avoid getting an empty shape or outdated mesh data, make sure to call `await get_tree().process_frame` before using `get_meshes()` in [Node._ready()](class_node.md) or after changing properties on the **CSGShape3D**.


----




Returns `true` if this is a root shape and is thus the object that is rendered.


----



|void| **set_collision_layer_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `collision_layer`, given a `layer_number` between 1 and 32.


----



|void| **set_collision_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `collision_mask`, given a `layer_number` between 1 and 32.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CSGCombiner3D](class_csgcombiner3d.md) · [bool](class_bool.md) · [int](class_int.md) · [float](class_float.md) · [ConcavePolygonShape3D](class_concavepolygonshape3d.md) · [ArrayMesh](class_arraymesh.md) · [Array](class_array.md) · [Transform3D](class_transform3d.md) · [Mesh](class_mesh.md) · [Prototyping levels with CSG](../tutorials/3d/csg_tools.md)

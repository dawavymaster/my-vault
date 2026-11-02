---
title: "Godot 4.7 - PhysicsShapeQueryParameters3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_physicsshapequeryparameters3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_physicsshapequeryparameters3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_physicsshapequeryparameters3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PhysicsShapeQueryParameters3D


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Provides parameters for [PhysicsDirectSpaceState3D](class_physicsdirectspacestate3d.md)'s methods.



## Description


By changing various properties of this object, such as the shape, you can configure the parameters for [PhysicsDirectSpaceState3D](class_physicsdirectspacestate3d.md)'s methods.



## Properties




```text
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                            | :ref:`collide_with_areas<class_PhysicsShapeQueryParameters3D_property_collide_with_areas>`   | ``false``                                           |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`bool<class_bool>`                            | :ref:`collide_with_bodies<class_PhysicsShapeQueryParameters3D_property_collide_with_bodies>` | ``true``                                            |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`int<class_int>`                              | :ref:`collision_mask<class_PhysicsShapeQueryParameters3D_property_collision_mask>`           | ``4294967295``                                      |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`RID<class_RID>`\] | :ref:`exclude<class_PhysicsShapeQueryParameters3D_property_exclude>`                         | ``[]``                                              |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`float<class_float>`                          | :ref:`margin<class_PhysicsShapeQueryParameters3D_property_margin>`                           | ``0.0``                                             |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Vector3<class_Vector3>`                      | :ref:`motion<class_PhysicsShapeQueryParameters3D_property_motion>`                           | ``Vector3(0, 0, 0)``                                |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Resource<class_Resource>`                    | :ref:`shape<class_PhysicsShapeQueryParameters3D_property_shape>`                             |                                                     |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`RID<class_RID>`                              | :ref:`shape_rid<class_PhysicsShapeQueryParameters3D_property_shape_rid>`                     | ``RID()``                                           |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>`              | :ref:`transform<class_PhysicsShapeQueryParameters3D_property_transform>`                     | ``Transform3D(1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)`` |
+----------------------------------------------------+----------------------------------------------------------------------------------------------+-----------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_collide_with_areas**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_areas_enabled**\ (\ )

If `true`, the query will take [Area3D](class_area3d.md)\ s into account.


----





- |void| **set_collide_with_bodies**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_collide_with_bodies_enabled**\ (\ )

If `true`, the query will take [PhysicsBody3D](class_physicsbody3d.md)\ s into account.


----





- |void| **set_collision_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_collision_mask**\ (\ )

The physics layers the query will detect (as a bitmask). By default, all collision layers are detected. See `Collision layers and masks <../tutorials/physics/physics_introduction.html#collision-layers-and-masks>`__ in the documentation for more information.


----





- |void| **set_exclude**\ (\ value\: [Array](class_array.md)\[[RID](class_rid.md)\]\ )
- [Array](class_array.md)\[[RID](class_rid.md)\] **get_exclude**\ (\ )

The list of object [RID](class_rid.md)\ s that will be excluded from collisions. Use [CollisionObject3D.get_rid()](class_collisionobject3d.md) to get the [RID](class_rid.md) associated with a [CollisionObject3D](class_collisionobject3d.md)-derived node.

**Note:** The returned array is copied and any changes to it will not update the original property value. To update the value you need to modify the returned array, and then assign it to the property again.


----





- |void| **set_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_margin**\ (\ )

The collision margin for the shape.


----





- |void| **set_motion**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_motion**\ (\ )

The motion of the shape being queried for.


----





- |void| **set_shape**\ (\ value\: [Resource](class_resource.md)\ )
- [Resource](class_resource.md) **get_shape**\ (\ )

The [Shape3D](class_shape3d.md) that will be used for collision/intersection queries. This stores the actual reference which avoids the shape to be released while being used for queries, so always prefer using this over `shape_rid`.


----





- |void| **set_shape_rid**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_shape_rid**\ (\ )

The queried shape's [RID](class_rid.md) that will be used for collision/intersection queries. Use this over `shape` if you want to optimize for performance using the Servers API:




```gdscript
var shape_rid = PhysicsServer3D.sphere_shape_create()
var radius = 2.0
PhysicsServer3D.shape_set_data(shape_rid, radius)

var params = PhysicsShapeQueryParameters3D.new()
params.shape_rid = shape_rid

# Execute physics queries here...

# Release the shape when done with physics queries.
PhysicsServer3D.free_rid(shape_rid)
```


```csharp
RID shapeRid = PhysicsServer3D.SphereShapeCreate();
float radius = 2.0f;
PhysicsServer3D.ShapeSetData(shapeRid, radius);

var params = new PhysicsShapeQueryParameters3D();
params.ShapeRid = shapeRid;

// Execute physics queries here...

// Release the shape when done with physics queries.
PhysicsServer3D.FreeRid(shapeRid);
```


----





- |void| **set_transform**\ (\ value\: [Transform3D](class_transform3d.md)\ )
- [Transform3D](class_transform3d.md) **get_transform**\ (\ )

The queried shape's transform matrix.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PhysicsDirectSpaceState3D](class_physicsdirectspacestate3d.md) · [bool](class_bool.md) · [int](class_int.md) · [Array](class_array.md) · [RID](class_rid.md) · [float](class_float.md) · [Vector3](class_vector3.md) · [Resource](class_resource.md) · [Transform3D](class_transform3d.md) · [Area3D](class_area3d.md) · [PhysicsBody3D](class_physicsbody3d.md) · [CollisionObject3D](class_collisionobject3d.md) · [Shape3D](class_shape3d.md)

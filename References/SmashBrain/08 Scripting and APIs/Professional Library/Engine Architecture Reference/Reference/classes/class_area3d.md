---
title: "Godot 4.7 - Area3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_area3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_area3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_area3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Area3D


**Inherits:** [CollisionObject3D](class_collisionobject3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A region of 3D space that detects other [CollisionObject3D](class_collisionobject3d.md)\ s entering or exiting it.



## Description


**Area3D** is a region of 3D space defined by one or multiple [CollisionShape3D](class_collisionshape3d.md) or [CollisionPolygon3D](class_collisionpolygon3d.md) child nodes. It detects when other [CollisionObject3D](class_collisionobject3d.md)\ s enter or exit it, and it also keeps track of which collision objects haven't exited it yet (i.e. which one are overlapping it).

This node can also locally alter or override physics parameters (gravity, damping) and route audio to custom audio buses.

**Note:** Areas and bodies created with [PhysicsServer3D](class_physicsserver3d.md) might not interact as expected with **Area3D**\ s, and might not emit signals or track objects correctly.

**Warning:** Using a [ConcavePolygonShape3D](class_concavepolygonshape3d.md) inside a [CollisionShape3D](class_collisionshape3d.md) child of this node (created e.g. by using the **Create Trimesh Collision Sibling** option in the **Mesh** menu that appears when selecting a [MeshInstance3D](class_meshinstance3d.md) node) may give unexpected results, since this collision shape is hollow. If this is not desired, it has to be split into multiple [ConvexPolygonShape3D](class_convexpolygonshape3d.md)\ s or primitive shapes like [BoxShape3D](https://docs.godotengine.org/en/4.7/classes/class_boxshape3d.html), or in some cases it may be replaceable by a [CollisionPolygon3D](class_collisionpolygon3d.md).



## Tutorials


- [Using Area2D](../tutorials/physics/using_area_2d.md)

- [3D Platformer Demo](https://godotengine.org/asset-library/asset/2748)

- [GUI in 3D Viewport Demo](https://godotengine.org/asset-library/asset/2807)



## Properties




```text
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`angular_damp<class_Area3D_property_angular_damp>`                               | ``0.1``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`SpaceOverride<enum_Area3D_SpaceOverride>` | :ref:`angular_damp_space_override<class_Area3D_property_angular_damp_space_override>` | ``0``                 |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`StringName<class_StringName>`             | :ref:`audio_bus_name<class_Area3D_property_audio_bus_name>`                           | ``&"Master"``         |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                         | :ref:`audio_bus_override<class_Area3D_property_audio_bus_override>`                   | ``false``             |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`gravity<class_Area3D_property_gravity>`                                         | ``9.8``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`gravity_direction<class_Area3D_property_gravity_direction>`                     | ``Vector3(0, -1, 0)`` |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                         | :ref:`gravity_point<class_Area3D_property_gravity_point>`                             | ``false``             |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector3<class_Vector3>`                   | :ref:`gravity_point_center<class_Area3D_property_gravity_point_center>`               | ``Vector3(0, -1, 0)`` |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`gravity_point_unit_distance<class_Area3D_property_gravity_point_unit_distance>` | ``0.0``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`SpaceOverride<enum_Area3D_SpaceOverride>` | :ref:`gravity_space_override<class_Area3D_property_gravity_space_override>`           | ``0``                 |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`linear_damp<class_Area3D_property_linear_damp>`                                 | ``0.1``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`SpaceOverride<enum_Area3D_SpaceOverride>` | :ref:`linear_damp_space_override<class_Area3D_property_linear_damp_space_override>`   | ``0``                 |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                         | :ref:`monitorable<class_Area3D_property_monitorable>`                                 | ``true``              |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                         | :ref:`monitoring<class_Area3D_property_monitoring>`                                   | ``true``              |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                           | :ref:`priority<class_Area3D_property_priority>`                                       | ``0``                 |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`reverb_bus_amount<class_Area3D_property_reverb_bus_amount>`                     | ``0.0``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                         | :ref:`reverb_bus_enabled<class_Area3D_property_reverb_bus_enabled>`                   | ``false``             |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`StringName<class_StringName>`             | :ref:`reverb_bus_name<class_Area3D_property_reverb_bus_name>`                         | ``&"Master"``         |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`reverb_bus_uniformity<class_Area3D_property_reverb_bus_uniformity>`             | ``0.0``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`wind_attenuation_factor<class_Area3D_property_wind_attenuation_factor>`         | ``0.0``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                       | :ref:`wind_force_magnitude<class_Area3D_property_wind_force_magnitude>`               | ``0.0``               |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
| :ref:`NodePath<class_NodePath>`                 | :ref:`wind_source_path<class_Area3D_property_wind_source_path>`                       | ``NodePath("")``      |
+-------------------------------------------------+---------------------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+----------------------------------------------------------+-------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Area3D<class_Area3D>`\] | :ref:`get_overlapping_areas<class_Area3D_method_get_overlapping_areas>`\ (\ ) |const|                 |
+----------------------------------------------------------+-------------------------------------------------------------------------------------------------------+
| :ref:`Array<class_Array>`\[:ref:`Node3D<class_Node3D>`\] | :ref:`get_overlapping_bodies<class_Area3D_method_get_overlapping_bodies>`\ (\ ) |const|               |
+----------------------------------------------------------+-------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`has_overlapping_areas<class_Area3D_method_has_overlapping_areas>`\ (\ ) |const|                 |
+----------------------------------------------------------+-------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`has_overlapping_bodies<class_Area3D_method_has_overlapping_bodies>`\ (\ ) |const|               |
+----------------------------------------------------------+-------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`overlaps_area<class_Area3D_method_overlaps_area>`\ (\ area\: :ref:`Node<class_Node>`\ ) |const| |
+----------------------------------------------------------+-------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                  | :ref:`overlaps_body<class_Area3D_method_overlaps_body>`\ (\ body\: :ref:`Node<class_Node>`\ ) |const| |
+----------------------------------------------------------+-------------------------------------------------------------------------------------------------------+
```



----



## Signals




**area_entered**\ (\ area\: `Area3D`\ ) `🔗`

Emitted when the received `area` enters this area. Requires `monitoring` to be set to `true`.


----



**area_exited**\ (\ area\: `Area3D`\ ) `🔗`

Emitted when the received `area` exits this area. Requires `monitoring` to be set to `true`.


----



**area_shape_entered**\ (\ area_rid\: [RID](class_rid.md), area\: `Area3D`, area_shape_index\: [int](class_int.md), local_shape_index\: [int](class_int.md)\ ) `🔗`

Emitted when a [Shape3D](class_shape3d.md) of the received `area` enters a shape of this area. Requires `monitoring` to be set to `true`.

\ `local_shape_index` and `area_shape_index` contain indices of the interacting shapes from this area and the other area, respectively. `area_rid` contains the [RID](class_rid.md) of the other area. These values can be used with the [PhysicsServer3D](class_physicsserver3d.md).

**Example:** Get the [CollisionShape3D](class_collisionshape3d.md) node from the shape index:




```gdscript
var other_shape_owner = area.shape_find_owner(area_shape_index)
var other_shape_node = area.shape_owner_get_owner(other_shape_owner)

var local_shape_owner = shape_find_owner(local_shape_index)
var local_shape_node = shape_owner_get_owner(local_shape_owner)
```


----



**area_shape_exited**\ (\ area_rid\: [RID](class_rid.md), area\: `Area3D`, area_shape_index\: [int](class_int.md), local_shape_index\: [int](class_int.md)\ ) `🔗`

Emitted when a [Shape3D](class_shape3d.md) of the received `area` exits a shape of this area. Requires `monitoring` to be set to `true`.

See also `area_shape_entered`.


----



**body_entered**\ (\ body\: [Node3D](class_node3d.md)\ ) `🔗`

Emitted when the received `body` enters this area. `body` can be a [PhysicsBody3D](class_physicsbody3d.md), [SoftBody3D](class_softbody3d.md) or [GridMap](class_gridmap.md). [GridMap](class_gridmap.md)\ s are detected if their [MeshLibrary](class_meshlibrary.md) has collision shapes configured. Requires `monitoring` to be set to `true`.

**Note:** Godot Physics does not support reporting overlaps with [SoftBody3D](class_softbody3d.md), so will not emit this signal in such cases.


----



**body_exited**\ (\ body\: [Node3D](class_node3d.md)\ ) `🔗`

Emitted when the received `body` exits this area. `body` can be a [PhysicsBody3D](class_physicsbody3d.md), [SoftBody3D](class_softbody3d.md) or [GridMap](class_gridmap.md). [GridMap](class_gridmap.md)\ s are detected if their [MeshLibrary](class_meshlibrary.md) has collision shapes configured. Requires `monitoring` to be set to `true`.

**Note:** Godot Physics does not support reporting overlaps with [SoftBody3D](class_softbody3d.md), so will not emit this signal in such cases.


----



**body_shape_entered**\ (\ body_rid\: [RID](class_rid.md), body\: [Node3D](class_node3d.md), body_shape_index\: [int](class_int.md), local_shape_index\: [int](class_int.md)\ ) `🔗`

Emitted when a [Shape3D](class_shape3d.md) of the received `body` enters a shape of this area. `body` can be a [PhysicsBody3D](class_physicsbody3d.md), [SoftBody3D](class_softbody3d.md) or [GridMap](class_gridmap.md). [GridMap](class_gridmap.md)\ s are detected if their [MeshLibrary](class_meshlibrary.md) has collision shapes configured. Requires `monitoring` to be set to `true`.

\ `local_shape_index` and `body_shape_index` contain indices of the interacting shapes from this area and the interacting body, respectively. `body_rid` contains the [RID](class_rid.md) of the body. These values can be used with the [PhysicsServer3D](class_physicsserver3d.md).

**Note:** Godot Physics does not support reporting overlaps with [SoftBody3D](class_softbody3d.md), so will not emit this signal in such cases.

**Example:** Get the [CollisionShape3D](class_collisionshape3d.md) node from the shape index:




```gdscript
var body_shape_owner = body.shape_find_owner(body_shape_index)
var body_shape_node = body.shape_owner_get_owner(body_shape_owner)

var local_shape_owner = shape_find_owner(local_shape_index)
var local_shape_node = shape_owner_get_owner(local_shape_owner)
```


----



**body_shape_exited**\ (\ body_rid\: [RID](class_rid.md), body\: [Node3D](class_node3d.md), body_shape_index\: [int](class_int.md), local_shape_index\: [int](class_int.md)\ ) `🔗`

Emitted when a [Shape3D](class_shape3d.md) of the received `body` exits a shape of this area. `body` can be a [PhysicsBody3D](class_physicsbody3d.md), [SoftBody3D](class_softbody3d.md) or [GridMap](class_gridmap.md). [GridMap](class_gridmap.md)\ s are detected if their [MeshLibrary](class_meshlibrary.md) has collision shapes configured. Requires `monitoring` to be set to `true`.

See also `body_shape_entered`.

**Note:** Godot Physics does not support reporting overlaps with [SoftBody3D](class_softbody3d.md), so will not emit this signal in such cases.


----



## Enumerations




enum **SpaceOverride**: `🔗`




This area does not affect gravity/damping.




This area adds its gravity/damping values to whatever has been calculated so far (in `priority` order).




This area adds its gravity/damping values to whatever has been calculated so far (in `priority` order), ignoring any lower priority areas.




This area replaces any gravity/damping, even the defaults, ignoring any lower priority areas.




This area replaces any gravity/damping calculated so far (in `priority` order), but keeps calculating the rest of the areas.


----



## Property Descriptions






- |void| **set_angular_damp**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_angular_damp**\ (\ )

The rate at which objects stop spinning in this area. Represents the angular velocity lost per second.

See [ProjectSettings.physics/3d/default_angular_damp](class_projectsettings.md) for more details about damping.


----





- |void| **set_angular_damp_space_override_mode**\ (\ value\: `SpaceOverride`\ )
- `SpaceOverride` **get_angular_damp_space_override_mode**\ (\ )

Override mode for angular damping calculations within this area.


----





- |void| **set_audio_bus_name**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_audio_bus_name**\ (\ )

The name of the area's audio bus.


----





- |void| **set_audio_bus_override**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_overriding_audio_bus**\ (\ )

If `true`, the area's audio bus overrides the default audio bus.


----





- |void| **set_gravity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_gravity**\ (\ )

The area's gravity intensity (in meters per second squared). This value multiplies the gravity direction. This is useful to alter the force of gravity without altering its direction.


----





- |void| **set_gravity_direction**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_gravity_direction**\ (\ )

The area's gravity vector (not normalized).


----





- |void| **set_gravity_is_point**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_gravity_a_point**\ (\ )

If `true`, gravity is calculated from a point (set via `gravity_point_center`). See also `gravity_space_override`.


----





- |void| **set_gravity_point_center**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_gravity_point_center**\ (\ )

If gravity is a point (see `gravity_point`), this will be the point of attraction.


----





- |void| **set_gravity_point_unit_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_gravity_point_unit_distance**\ (\ )

The distance at which the gravity strength is equal to `gravity`. For example, on a planet 100 meters in radius with a surface gravity of 4.0 m/s², set the `gravity` to 4.0 and the unit distance to 100.0. The gravity will have falloff according to the inverse square law, so in the example, at 200 meters from the center the gravity will be 1.0 m/s² (twice the distance, 1/4th the gravity), at 50 meters it will be 16.0 m/s² (half the distance, 4x the gravity), and so on.

The above is true only when the unit distance is a positive number. When this is set to 0.0, the gravity will be constant regardless of distance.


----





- |void| **set_gravity_space_override_mode**\ (\ value\: `SpaceOverride`\ )
- `SpaceOverride` **get_gravity_space_override_mode**\ (\ )

Override mode for gravity calculations within this area.


----





- |void| **set_linear_damp**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_linear_damp**\ (\ )

The rate at which objects stop moving in this area. Represents the linear velocity lost per second.

See [ProjectSettings.physics/3d/default_linear_damp](class_projectsettings.md) for more details about damping.


----





- |void| **set_linear_damp_space_override_mode**\ (\ value\: `SpaceOverride`\ )
- `SpaceOverride` **get_linear_damp_space_override_mode**\ (\ )

Override mode for linear damping calculations within this area.


----





- |void| **set_monitorable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_monitorable**\ (\ )

If `true`, other monitoring areas can detect this area.


----





- |void| **set_monitoring**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_monitoring**\ (\ )

If `true`, the area detects bodies or areas entering and exiting it.


----





- |void| **set_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_priority**\ (\ )

The area's priority. Higher priority areas are processed first. The [World3D](https://docs.godotengine.org/en/4.7/classes/class_world3d.html)'s physics is always processed last, after all areas.


----





- |void| **set_reverb_amount**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_reverb_amount**\ (\ )

The degree to which this area applies reverb to its associated audio. Ranges from `0` to `1` with `0.1` precision.


----





- |void| **set_use_reverb_bus**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_reverb_bus**\ (\ )

If `true`, the area applies reverb to its associated audio.


----





- |void| **set_reverb_bus_name**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_reverb_bus_name**\ (\ )

The name of the reverb bus to use for this area's associated audio.


----





- |void| **set_reverb_uniformity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_reverb_uniformity**\ (\ )

The degree to which this area's reverb is a uniform effect. Ranges from `0` to `1` with `0.1` precision.


----





- |void| **set_wind_attenuation_factor**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_wind_attenuation_factor**\ (\ )

The exponential rate at which wind force decreases with distance from its origin.

**Note:** This wind force only applies to [SoftBody3D](class_softbody3d.md) nodes. Other physics bodies are currently not affected by wind.


----





- |void| **set_wind_force_magnitude**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_wind_force_magnitude**\ (\ )

The magnitude of area-specific wind force.

**Note:** This wind force only applies to [SoftBody3D](class_softbody3d.md) nodes. Other physics bodies are currently not affected by wind.


----





- |void| **set_wind_source_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_wind_source_path**\ (\ )

The [Node3D](class_node3d.md) which is used to specify the direction and origin of an area-specific wind force. The direction is opposite to the z-axis of the [Node3D](class_node3d.md)'s local transform, and its origin is the origin of the [Node3D](class_node3d.md)'s local transform.

**Note:** This wind force only applies to [SoftBody3D](class_softbody3d.md) nodes. Other physics bodies are currently not affected by wind.


----



## Method Descriptions





Returns a list of intersecting **Area3D**\ s. The overlapping area's [CollisionObject3D.collision_layer](class_collisionobject3d.md) must be part of this area's [CollisionObject3D.collision_mask](class_collisionobject3d.md) in order to be detected.

For performance reasons (collisions are all processed at the same time) this list is modified once during the physics step, not immediately after objects are moved. Consider using signals instead.


----




Returns a list of intersecting [PhysicsBody3D](class_physicsbody3d.md)\ s, [SoftBody3D](class_softbody3d.md)\ s, and [GridMap](class_gridmap.md)\ s. The overlapping body's [CollisionObject3D.collision_layer](class_collisionobject3d.md) must be part of this area's [CollisionObject3D.collision_mask](class_collisionobject3d.md) in order to be detected.

For performance reasons (collisions are all processed at the same time) this list is modified once during the physics step, not immediately after objects are moved. Consider using signals instead.

**Note:** Godot Physics does not support reporting overlaps with [SoftBody3D](class_softbody3d.md), so will not return any such bodies.


----




Returns `true` if intersecting any **Area3D**\ s, otherwise returns `false`. The overlapping area's [CollisionObject3D.collision_layer](class_collisionobject3d.md) must be part of this area's [CollisionObject3D.collision_mask](class_collisionobject3d.md) in order to be detected.

For performance reasons (collisions are all processed at the same time) the list of overlapping areas is modified once during the physics step, not immediately after objects are moved. Consider using signals instead.


----




Returns `true` if intersecting any [PhysicsBody3D](class_physicsbody3d.md)\ s, [SoftBody3D](class_softbody3d.md)\ s, or [GridMap](class_gridmap.md)\ s, otherwise returns `false`. The overlapping body's [CollisionObject3D.collision_layer](class_collisionobject3d.md) must be part of this area's [CollisionObject3D.collision_mask](class_collisionobject3d.md) in order to be detected.

For performance reasons (collisions are all processed at the same time) the list of overlapping bodies is modified once during the physics step, not immediately after objects are moved. Consider using signals instead.

**Note:** Godot Physics does not support reporting overlaps with [SoftBody3D](class_softbody3d.md), so will not consider such bodies.


----




Returns `true` if the given **Area3D** intersects or overlaps this **Area3D**, `false` otherwise.

**Note:** The result of this test is not immediate after moving objects. For performance, list of overlaps is updated once per frame and before the physics step. Consider using signals instead.


----




Returns `true` if the given physics body intersects or overlaps this **Area3D**, `false` otherwise.

\ `body` argument can either be a [PhysicsBody3D](class_physicsbody3d.md), [SoftBody3D](class_softbody3d.md), or a [GridMap](class_gridmap.md) instance. While GridMaps are not physics body themselves, they register their tiles with collision shapes as a virtual physics body.

**Note:** The result of this test is not immediate after moving objects. For performance, list of overlaps is updated once per frame and before the physics step. Consider using signals instead.

**Note:** Godot Physics does not support reporting overlaps with [SoftBody3D](class_softbody3d.md), so will return `false` in such cases.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [CollisionObject3D](class_collisionobject3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CollisionShape3D](class_collisionshape3d.md) · [CollisionPolygon3D](class_collisionpolygon3d.md) · [PhysicsServer3D](class_physicsserver3d.md) · [ConcavePolygonShape3D](class_concavepolygonshape3d.md) · [MeshInstance3D](class_meshinstance3d.md) · [ConvexPolygonShape3D](class_convexpolygonshape3d.md) · [float](class_float.md) · [StringName](class_stringname.md) · [bool](class_bool.md) · [Vector3](class_vector3.md) · [int](class_int.md) · [NodePath](class_nodepath.md) · [Array](class_array.md) · [RID](class_rid.md) · [Shape3D](class_shape3d.md) · [PhysicsBody3D](class_physicsbody3d.md) · [SoftBody3D](class_softbody3d.md) · [GridMap](class_gridmap.md) · [MeshLibrary](class_meshlibrary.md) · [ProjectSettings](class_projectsettings.md)

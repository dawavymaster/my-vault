---
title: "Godot 4.7 - SpringBoneCollision3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "animation"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_springbonecollision3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_springbonecollision3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_springbonecollision3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SpringBoneCollision3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [SpringBoneCollisionCapsule3D](class_springbonecollisioncapsule3d.md), [SpringBoneCollisionPlane3D](https://docs.godotengine.org/en/4.7/classes/class_springbonecollisionplane3d.html), [SpringBoneCollisionSphere3D](https://docs.godotengine.org/en/4.7/classes/class_springbonecollisionsphere3d.html)

A base class of the collision that interacts with [SpringBoneSimulator3D](class_springbonesimulator3d.md).



## Description


A collision can be a child of [SpringBoneSimulator3D](class_springbonesimulator3d.md). If it is not a child of [SpringBoneSimulator3D](class_springbonesimulator3d.md), it has no effect.

The colliding and sliding are done in the [SpringBoneSimulator3D](class_springbonesimulator3d.md)'s modification process in order of its collision list which is set by [SpringBoneSimulator3D.set_collision_path()](class_springbonesimulator3d.md). If [SpringBoneSimulator3D.are_all_child_collisions_enabled()](class_springbonesimulator3d.md) is `true`, the order matches [SceneTree](class_scenetree.md).

If `bone` is set, it synchronizes with the bone pose of the ancestor [Skeleton3D](class_skeleton3d.md), which is done in before the [SpringBoneSimulator3D](class_springbonesimulator3d.md)'s modification process as the pre-process.

**Warning:** A scaled **SpringBoneCollision3D** will likely not behave as expected. Make sure that the parent [Skeleton3D](class_skeleton3d.md) and its bones are not scaled.



## Properties




```text
+-------------------------------------+------------------------------------------------------------------------------+--------+
| :ref:`int<class_int>`               | :ref:`bone<class_SpringBoneCollision3D_property_bone>`                       | ``-1`` |
+-------------------------------------+------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`         | :ref:`bone_name<class_SpringBoneCollision3D_property_bone_name>`             | ``""`` |
+-------------------------------------+------------------------------------------------------------------------------+--------+
| :ref:`Vector3<class_Vector3>`       | :ref:`position_offset<class_SpringBoneCollision3D_property_position_offset>` |        |
+-------------------------------------+------------------------------------------------------------------------------+--------+
| :ref:`Quaternion<class_Quaternion>` | :ref:`rotation_offset<class_SpringBoneCollision3D_property_rotation_offset>` |        |
+-------------------------------------+------------------------------------------------------------------------------+--------+
```




## Methods




```text
+-------------------------------------+------------------------------------------------------------------------------------+
| :ref:`Skeleton3D<class_Skeleton3D>` | :ref:`get_skeleton<class_SpringBoneCollision3D_method_get_skeleton>`\ (\ ) |const| |
+-------------------------------------+------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_bone**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bone**\ (\ )

The index of the attached bone.


----





- |void| **set_bone_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_bone_name**\ (\ )

The name of the attached bone.


----





- |void| **set_position_offset**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_position_offset**\ (\ )

The offset of the position from [Skeleton3D](class_skeleton3d.md)'s `bone` pose position.


----





- |void| **set_rotation_offset**\ (\ value\: [Quaternion](class_quaternion.md)\ )
- [Quaternion](class_quaternion.md) **get_rotation_offset**\ (\ )

The offset of the rotation from [Skeleton3D](class_skeleton3d.md)'s `bone` pose rotation.


----



## Method Descriptions





Get parent [Skeleton3D](class_skeleton3d.md) node of the parent [SpringBoneSimulator3D](class_springbonesimulator3d.md) if found.

Related: [Animation hub](../../Topic%20Hubs/Animation.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [SpringBoneCollisionCapsule3D](class_springbonecollisioncapsule3d.md) · [SpringBoneSimulator3D](class_springbonesimulator3d.md) · [SceneTree](class_scenetree.md) · [Skeleton3D](class_skeleton3d.md) · [int](class_int.md) · [String](class_string.md) · [Vector3](class_vector3.md) · [Quaternion](class_quaternion.md)

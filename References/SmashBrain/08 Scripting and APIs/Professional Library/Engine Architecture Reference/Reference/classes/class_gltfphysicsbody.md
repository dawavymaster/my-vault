---
title: "Godot 4.7 - GLTFPhysicsBody"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfphysicsbody.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfphysicsbody.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfphysicsbody.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFPhysicsBody


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a glTF physics body.



## Description


Represents a physics body as an intermediary between the `OMI_physics_body` glTF data and Godot's nodes, and it's abstracted in a way that allows adding support for different glTF physics extensions in the future.



## Tutorials


- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

- [OMI_physics_body glTF extension](https://github.com/omigroup/gltf-extensions/tree/main/extensions/2.0/OMI_physics_body)



## Properties




```text
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`Vector3<class_Vector3>`       | :ref:`angular_velocity<class_GLTFPhysicsBody_property_angular_velocity>`       | ``Vector3(0, 0, 0)``                 |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`String<class_String>`         | :ref:`body_type<class_GLTFPhysicsBody_property_body_type>`                     | ``"rigid"``                          |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`Vector3<class_Vector3>`       | :ref:`center_of_mass<class_GLTFPhysicsBody_property_center_of_mass>`           | ``Vector3(0, 0, 0)``                 |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`Vector3<class_Vector3>`       | :ref:`inertia_diagonal<class_GLTFPhysicsBody_property_inertia_diagonal>`       | ``Vector3(0, 0, 0)``                 |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`Quaternion<class_Quaternion>` | :ref:`inertia_orientation<class_GLTFPhysicsBody_property_inertia_orientation>` | ``Quaternion(0, 0, 0, 1)``           |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`Basis<class_Basis>`           | :ref:`inertia_tensor<class_GLTFPhysicsBody_property_inertia_tensor>`           | ``Basis(0, 0, 0, 0, 0, 0, 0, 0, 0)`` |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`Vector3<class_Vector3>`       | :ref:`linear_velocity<class_GLTFPhysicsBody_property_linear_velocity>`         | ``Vector3(0, 0, 0)``                 |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
| :ref:`float<class_float>`           | :ref:`mass<class_GLTFPhysicsBody_property_mass>`                               | ``1.0``                              |
+-------------------------------------+--------------------------------------------------------------------------------+--------------------------------------+
```




## Methods




```text
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFPhysicsBody<class_GLTFPhysicsBody>`     | :ref:`from_dictionary<class_GLTFPhysicsBody_method_from_dictionary>`\ (\ dictionary\: :ref:`Dictionary<class_Dictionary>`\ ) |static|  |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFPhysicsBody<class_GLTFPhysicsBody>`     | :ref:`from_node<class_GLTFPhysicsBody_method_from_node>`\ (\ body_node\: :ref:`CollisionObject3D<class_CollisionObject3D>`\ ) |static| |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`               | :ref:`to_dictionary<class_GLTFPhysicsBody_method_to_dictionary>`\ (\ ) |const|                                                         |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`CollisionObject3D<class_CollisionObject3D>` | :ref:`to_node<class_GLTFPhysicsBody_method_to_node>`\ (\ ) |const|                                                                     |
+---------------------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_angular_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_angular_velocity**\ (\ )

The angular velocity of the physics body, in radians per second. This is only used when the body type is "rigid" or "vehicle".


----





- |void| **set_body_type**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_body_type**\ (\ )

The type of the body.

When importing, this controls what type of [CollisionObject3D](class_collisionobject3d.md) node Godot should generate. Valid values are `"static"`, `"animatable"`, `"character"`, `"rigid"`, `"vehicle"`, and `"trigger"`.

When exporting, this will be squashed down to one of `"static"`, `"kinematic"`, or `"dynamic"` motion types, or the `"trigger"` property.


----





- |void| **set_center_of_mass**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_center_of_mass**\ (\ )

The center of mass of the body, in meters. This is in local space relative to the body. By default, the center of the mass is the body's origin.


----





- |void| **set_inertia_diagonal**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_inertia_diagonal**\ (\ )

The inertia strength of the physics body, in kilogram meter squared (kg⋅m²). This represents the inertia around the principle axes, the diagonal of the inertia tensor matrix. This is only used when the body type is "rigid" or "vehicle".

When converted to a Godot [RigidBody3D](class_rigidbody3d.md) node, if this value is zero, then the inertia will be calculated automatically.


----





- |void| **set_inertia_orientation**\ (\ value\: [Quaternion](class_quaternion.md)\ )
- [Quaternion](class_quaternion.md) **get_inertia_orientation**\ (\ )

The inertia orientation of the physics body. This defines the rotation of the inertia's principle axes relative to the object's local axes. This is only used when the body type is "rigid" or "vehicle" and `inertia_diagonal` is set to a non-zero value.


----





- |void| **set_inertia_tensor**\ (\ value\: [Basis](class_basis.md)\ )
- [Basis](class_basis.md) **get_inertia_tensor**\ (\ )

**Deprecated:** This property may be changed or removed in future versions.

The inertia tensor of the physics body, in kilogram meter squared (kg⋅m²). This is only used when the body type is "rigid" or "vehicle".

When converted to a Godot [RigidBody3D](class_rigidbody3d.md) node, if this value is zero, then the inertia will be calculated automatically.


----





- |void| **set_linear_velocity**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_linear_velocity**\ (\ )

The linear velocity of the physics body, in meters per second. This is only used when the body type is "rigid" or "vehicle".


----





- |void| **set_mass**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mass**\ (\ )

The mass of the physics body, in kilograms. This is only used when the body type is "rigid" or "vehicle".


----



## Method Descriptions





Creates a new GLTFPhysicsBody instance by parsing the given [Dictionary](class_dictionary.md) in the `OMI_physics_body` glTF extension format.


----




Creates a new GLTFPhysicsBody instance from the given Godot [CollisionObject3D](class_collisionobject3d.md) node.


----




Serializes this GLTFPhysicsBody instance into a [Dictionary](class_dictionary.md). It will be in the format expected by the `OMI_physics_body` glTF extension.


----




Converts this GLTFPhysicsBody instance into a Godot [CollisionObject3D](class_collisionobject3d.md) node.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Vector3](class_vector3.md) · [String](class_string.md) · [Quaternion](class_quaternion.md) · [Basis](class_basis.md) · [float](class_float.md) · [Dictionary](class_dictionary.md) · [CollisionObject3D](class_collisionobject3d.md) · [RigidBody3D](class_rigidbody3d.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

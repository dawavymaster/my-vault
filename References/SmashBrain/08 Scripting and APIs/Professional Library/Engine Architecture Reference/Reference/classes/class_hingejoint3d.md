---
title: "Godot 4.7 - HingeJoint3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_hingejoint3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_hingejoint3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_hingejoint3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# HingeJoint3D


**Inherits:** [Joint3D](class_joint3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A physics joint that restricts the rotation of a 3D physics body around an axis relative to another physics body.



## Description


A physics joint that restricts the rotation of a 3D physics body around an axis relative to another physics body. For example, Body A can be a [StaticBody3D](class_staticbody3d.md) representing a door hinge that a [RigidBody3D](class_rigidbody3d.md) rotates around.



## Properties




```text
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`angular_limit/bias<class_HingeJoint3D_property_angular_limit/bias>`             | ``0.3``        |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`bool<class_bool>`   | :ref:`angular_limit/enable<class_HingeJoint3D_property_angular_limit/enable>`         | ``false``      |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`angular_limit/lower<class_HingeJoint3D_property_angular_limit/lower>`           | ``-1.5707964`` |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`angular_limit/relaxation<class_HingeJoint3D_property_angular_limit/relaxation>` | ``1.0``        |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`angular_limit/softness<class_HingeJoint3D_property_angular_limit/softness>`     | ``0.9``        |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`angular_limit/upper<class_HingeJoint3D_property_angular_limit/upper>`           | ``1.5707964``  |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`bool<class_bool>`   | :ref:`motor/enable<class_HingeJoint3D_property_motor/enable>`                         | ``false``      |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`motor/max_impulse<class_HingeJoint3D_property_motor/max_impulse>`               | ``1.0``        |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`motor/target_velocity<class_HingeJoint3D_property_motor/target_velocity>`       | ``1.0``        |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>` | :ref:`params/bias<class_HingeJoint3D_property_params/bias>`                           | ``0.3``        |
+---------------------------+---------------------------------------------------------------------------------------+----------------+
```




## Methods




```text
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`get_flag<class_HingeJoint3D_method_get_flag>`\ (\ flag\: :ref:`Flag<enum_HingeJoint3D_Flag>`\ ) |const|                                 |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param<class_HingeJoint3D_method_get_param>`\ (\ param\: :ref:`Param<enum_HingeJoint3D_Param>`\ ) |const|                            |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_flag<class_HingeJoint3D_method_set_flag>`\ (\ flag\: :ref:`Flag<enum_HingeJoint3D_Flag>`, enabled\: :ref:`bool<class_bool>`\ )      |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param<class_HingeJoint3D_method_set_param>`\ (\ param\: :ref:`Param<enum_HingeJoint3D_Param>`, value\: :ref:`float<class_float>`\ ) |
+---------------------------+-----------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Param**: `🔗`




The speed with which the two bodies get pulled together when they move in different directions.




The maximum rotation. Only active if `angular_limit/enable` is `true`.




The minimum rotation. Only active if `angular_limit/enable` is `true`.




The speed with which the rotation across the axis perpendicular to the hinge gets corrected.




**Deprecated:** This property is never used by the engine and is kept for compatibility purpose.






The lower this value, the more the rotation gets slowed down.




Target speed for the motor.




Maximum acceleration for the motor.




Represents the size of the `Param` enum.


----



enum **Flag**: `🔗`




If `true`, the hinges maximum and minimum rotation, defined by `angular_limit/lower` and `angular_limit/upper` has effects.




When activated, a motor turns the hinge.




Represents the size of the `Flag` enum.


----



## Property Descriptions






- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The speed with which the rotation across the axis perpendicular to the hinge gets corrected.


----





- |void| **set_flag**\ (\ flag\: `Flag`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag**\ (\ flag\: `Flag`\ ) |const|

If `true`, the hinges maximum and minimum rotation, defined by `angular_limit/lower` and `angular_limit/upper` has effects.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The minimum rotation. Only active if `angular_limit/enable` is `true`.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The lower this value, the more the rotation gets slowed down.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

**Deprecated:** This property is never set by the engine and is kept for compatibility purposes.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The maximum rotation. Only active if `angular_limit/enable` is `true`.


----





- |void| **set_flag**\ (\ flag\: `Flag`, enabled\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag**\ (\ flag\: `Flag`\ ) |const|

When activated, a motor turns the hinge.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

Maximum acceleration for the motor.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

Target speed for the motor.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The speed with which the two bodies get pulled together when they move in different directions.


----



## Method Descriptions





Returns the value of the specified flag.


----




Returns the value of the specified parameter.


----



|void| **set_flag**\ (\ flag\: `Flag`, enabled\: [bool](class_bool.md)\ ) `🔗`

If `true`, enables the specified flag.


----



|void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ ) `🔗`

Sets the value of the specified parameter.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Joint3D](class_joint3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [StaticBody3D](class_staticbody3d.md) · [RigidBody3D](class_rigidbody3d.md) · [float](class_float.md) · [bool](class_bool.md)

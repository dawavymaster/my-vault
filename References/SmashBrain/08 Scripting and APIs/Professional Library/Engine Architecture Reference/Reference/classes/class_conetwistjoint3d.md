---
title: "Godot 4.7 - ConeTwistJoint3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_conetwistjoint3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_conetwistjoint3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_conetwistjoint3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ConeTwistJoint3D


**Inherits:** [Joint3D](class_joint3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A physics joint that connects two 3D physics bodies in a way that simulates a ball-and-socket joint.



## Description


A physics joint that connects two 3D physics bodies in a way that simulates a ball-and-socket joint. The twist axis is initiated as the X axis of the **ConeTwistJoint3D**. Once the physics bodies swing, the twist axis is calculated as the middle of the X axes of the joint in the local space of the two physics bodies. Useful for limbs like shoulders and hips, lamps hanging off a ceiling, etc.



## Properties




```text
+---------------------------+---------------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`bias<class_ConeTwistJoint3D_property_bias>`             | ``0.3``       |
+---------------------------+---------------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`relaxation<class_ConeTwistJoint3D_property_relaxation>` | ``1.0``       |
+---------------------------+---------------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`softness<class_ConeTwistJoint3D_property_softness>`     | ``0.8``       |
+---------------------------+---------------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`swing_span<class_ConeTwistJoint3D_property_swing_span>` | ``0.7853982`` |
+---------------------------+---------------------------------------------------------------+---------------+
| :ref:`float<class_float>` | :ref:`twist_span<class_ConeTwistJoint3D_property_twist_span>` | ``3.1415927`` |
+---------------------------+---------------------------------------------------------------+---------------+
```




## Methods




```text
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param<class_ConeTwistJoint3D_method_get_param>`\ (\ param\: :ref:`Param<enum_ConeTwistJoint3D_Param>`\ ) |const|                            |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param<class_ConeTwistJoint3D_method_set_param>`\ (\ param\: :ref:`Param<enum_ConeTwistJoint3D_Param>`, value\: :ref:`float<class_float>`\ ) |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Param**: `🔗`




Swing is rotation from side to side, around the axis perpendicular to the twist axis.

The swing span defines, how much rotation will not get corrected along the swing axis.

Could be defined as looseness in the **ConeTwistJoint3D**.

If below 0.05, this behavior is locked.




Twist is the rotation around the twist axis, this value defined how far the joint can twist.

Twist is locked if below 0.05.




The speed with which the swing or twist will take place.

The higher, the faster.




The ease with which the joint starts to twist. If it's too low, it takes more force to start twisting the joint.




Defines, how fast the swing- and twist-speed-difference on both sides gets synced.




Represents the size of the `Param` enum.


----



## Property Descriptions






- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The speed with which the swing or twist will take place.

The higher, the faster.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

Defines, how fast the swing- and twist-speed-difference on both sides gets synced.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The ease with which the joint starts to twist. If it's too low, it takes more force to start twisting the joint.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

Swing is rotation from side to side, around the axis perpendicular to the twist axis.

The swing span defines, how much rotation will not get corrected along the swing axis.

Could be defined as looseness in the **ConeTwistJoint3D**.

If below 0.05, this behavior is locked.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

Twist is the rotation around the twist axis, this value defined how far the joint can twist.

Twist is locked if below 0.05.


----



## Method Descriptions





Returns the value of the specified parameter.


----



|void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ ) `🔗`

Sets the value of the specified parameter.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Joint3D](class_joint3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [float](class_float.md)

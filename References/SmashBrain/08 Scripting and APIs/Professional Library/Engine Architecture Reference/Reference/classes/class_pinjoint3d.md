---
title: "Godot 4.7 - PinJoint3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_pinjoint3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_pinjoint3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_pinjoint3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PinJoint3D


**Inherits:** [Joint3D](class_joint3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A physics joint that attaches two 3D physics bodies at a single point, allowing them to freely rotate.



## Description


A physics joint that attaches two 3D physics bodies at a single point, allowing them to freely rotate. For example, a [RigidBody3D](class_rigidbody3d.md) can be attached to a [StaticBody3D](class_staticbody3d.md) to create a pendulum or a seesaw.



## Properties




```text
+---------------------------+-----------------------------------------------------------------------------+---------+
| :ref:`float<class_float>` | :ref:`params/bias<class_PinJoint3D_property_params/bias>`                   | ``0.3`` |
+---------------------------+-----------------------------------------------------------------------------+---------+
| :ref:`float<class_float>` | :ref:`params/damping<class_PinJoint3D_property_params/damping>`             | ``1.0`` |
+---------------------------+-----------------------------------------------------------------------------+---------+
| :ref:`float<class_float>` | :ref:`params/impulse_clamp<class_PinJoint3D_property_params/impulse_clamp>` | ``0.0`` |
+---------------------------+-----------------------------------------------------------------------------+---------+
```




## Methods




```text
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param<class_PinJoint3D_method_get_param>`\ (\ param\: :ref:`Param<enum_PinJoint3D_Param>`\ ) |const|                            |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param<class_PinJoint3D_method_set_param>`\ (\ param\: :ref:`Param<enum_PinJoint3D_Param>`, value\: :ref:`float<class_float>`\ ) |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Param**: `🔗`




The force with which the pinned objects stay in positional relation to each other. The higher, the stronger.




The force with which the pinned objects stay in velocity relation to each other. The higher, the stronger.




If above 0, this value is the maximum value for an impulse that this Joint3D produces.


----



## Property Descriptions






- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The force with which the pinned objects stay in positional relation to each other. The higher, the stronger.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The force with which the pinned objects stay in velocity relation to each other. The higher, the stronger.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

If above 0, this value is the maximum value for an impulse that this Joint3D produces.


----



## Method Descriptions





Returns the value of the specified parameter.


----



|void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ ) `🔗`

Sets the value of the specified parameter.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Joint3D](class_joint3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [RigidBody3D](class_rigidbody3d.md) · [StaticBody3D](class_staticbody3d.md) · [float](class_float.md)

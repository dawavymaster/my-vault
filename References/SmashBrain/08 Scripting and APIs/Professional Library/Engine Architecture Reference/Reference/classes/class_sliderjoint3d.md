---
title: "Godot 4.7 - SliderJoint3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_sliderjoint3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_sliderjoint3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_sliderjoint3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SliderJoint3D


**Inherits:** [Joint3D](class_joint3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A physics joint that restricts the movement of a 3D physics body along an axis relative to another physics body.



## Description


A physics joint that restricts the movement of a 3D physics body along an axis relative to another physics body. For example, Body A could be a [StaticBody3D](class_staticbody3d.md) representing a piston base, while Body B could be a [RigidBody3D](class_rigidbody3d.md) representing the piston head, moving up and down.



## Properties




```text
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_limit/damping<class_SliderJoint3D_property_angular_limit/damping>`             | ``0.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_limit/lower_angle<class_SliderJoint3D_property_angular_limit/lower_angle>`     | ``0.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_limit/restitution<class_SliderJoint3D_property_angular_limit/restitution>`     | ``0.7``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_limit/softness<class_SliderJoint3D_property_angular_limit/softness>`           | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_limit/upper_angle<class_SliderJoint3D_property_angular_limit/upper_angle>`     | ``0.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_motion/damping<class_SliderJoint3D_property_angular_motion/damping>`           | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_motion/restitution<class_SliderJoint3D_property_angular_motion/restitution>`   | ``0.7``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_motion/softness<class_SliderJoint3D_property_angular_motion/softness>`         | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_ortho/damping<class_SliderJoint3D_property_angular_ortho/damping>`             | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_ortho/restitution<class_SliderJoint3D_property_angular_ortho/restitution>`     | ``0.7``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`angular_ortho/softness<class_SliderJoint3D_property_angular_ortho/softness>`           | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_limit/damping<class_SliderJoint3D_property_linear_limit/damping>`               | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_limit/lower_distance<class_SliderJoint3D_property_linear_limit/lower_distance>` | ``-1.0`` |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_limit/restitution<class_SliderJoint3D_property_linear_limit/restitution>`       | ``0.7``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_limit/softness<class_SliderJoint3D_property_linear_limit/softness>`             | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_limit/upper_distance<class_SliderJoint3D_property_linear_limit/upper_distance>` | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_motion/damping<class_SliderJoint3D_property_linear_motion/damping>`             | ``0.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_motion/restitution<class_SliderJoint3D_property_linear_motion/restitution>`     | ``0.7``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_motion/softness<class_SliderJoint3D_property_linear_motion/softness>`           | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_ortho/damping<class_SliderJoint3D_property_linear_ortho/damping>`               | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_ortho/restitution<class_SliderJoint3D_property_linear_ortho/restitution>`       | ``0.7``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`linear_ortho/softness<class_SliderJoint3D_property_linear_ortho/softness>`             | ``1.0``  |
+---------------------------+----------------------------------------------------------------------------------------------+----------+
```




## Methods




```text
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param<class_SliderJoint3D_method_get_param>`\ (\ param\: :ref:`Param<enum_SliderJoint3D_Param>`\ ) |const|                            |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param<class_SliderJoint3D_method_set_param>`\ (\ param\: :ref:`Param<enum_SliderJoint3D_Param>`, value\: :ref:`float<class_float>`\ ) |
+---------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Param**: `🔗`




Constant for accessing `linear_limit/upper_distance`. The maximum difference between the pivot points on their X axis before damping happens.




Constant for accessing `linear_limit/lower_distance`. The minimum difference between the pivot points on their X axis before damping happens.




Constant for accessing `linear_limit/softness`. A factor applied to the movement across the slider axis once the limits get surpassed. The lower, the slower the movement.




Constant for accessing `linear_limit/restitution`. The amount of restitution once the limits are surpassed. The lower, the more velocity-energy gets lost.




Constant for accessing `linear_limit/damping`. The amount of damping once the slider limits are surpassed.




Constant for accessing `linear_motion/softness`. A factor applied to the movement across the slider axis as long as the slider is in the limits. The lower, the slower the movement.




Constant for accessing `linear_motion/restitution`. The amount of restitution inside the slider limits.




Constant for accessing `linear_motion/damping`. The amount of damping inside the slider limits.




Constant for accessing `linear_ortho/softness`. A factor applied to the movement across axes orthogonal to the slider.




Constant for accessing `linear_motion/restitution`. The amount of restitution when movement is across axes orthogonal to the slider.




Constant for accessing `linear_motion/damping`. The amount of damping when movement is across axes orthogonal to the slider.




Constant for accessing `angular_limit/upper_angle`. The upper limit of rotation in the slider.




Constant for accessing `angular_limit/lower_angle`. The lower limit of rotation in the slider.




Constant for accessing `angular_limit/softness`. A factor applied to the all rotation once the limit is surpassed.




Constant for accessing `angular_limit/restitution`. The amount of restitution of the rotation when the limit is surpassed.




Constant for accessing `angular_limit/damping`. The amount of damping of the rotation when the limit is surpassed.




Constant for accessing `angular_motion/softness`. A factor applied to the all rotation in the limits.




Constant for accessing `angular_motion/restitution`. The amount of restitution of the rotation in the limits.




Constant for accessing `angular_motion/damping`. The amount of damping of the rotation in the limits.




Constant for accessing `angular_ortho/softness`. A factor applied to the all rotation across axes orthogonal to the slider.




Constant for accessing `angular_ortho/restitution`. The amount of restitution of the rotation across axes orthogonal to the slider.




Constant for accessing `angular_ortho/damping`. The amount of damping of the rotation across axes orthogonal to the slider.




Represents the size of the `Param` enum.


----



## Property Descriptions






- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of damping of the rotation when the limit is surpassed.

A lower damping value allows a rotation initiated by body A to travel to body B slower.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The lower limit of rotation in the slider.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of restitution of the rotation when the limit is surpassed.

Does not affect damping.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

A factor applied to the all rotation once the limit is surpassed.

Makes all rotation slower when between 0 and 1.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The upper limit of rotation in the slider.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of damping of the rotation in the limits.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of restitution of the rotation in the limits.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

A factor applied to the all rotation in the limits.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of damping of the rotation across axes orthogonal to the slider.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of restitution of the rotation across axes orthogonal to the slider.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

A factor applied to the all rotation across axes orthogonal to the slider.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of damping that happens once the limit defined by `linear_limit/lower_distance` and `linear_limit/upper_distance` is surpassed.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The minimum difference between the pivot points on their X axis before damping happens.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of restitution once the limits are surpassed. The lower, the more velocity-energy gets lost.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

A factor applied to the movement across the slider axis once the limits get surpassed. The lower, the slower the movement.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The maximum difference between the pivot points on their X axis before damping happens.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of damping inside the slider limits.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of restitution inside the slider limits.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

A factor applied to the movement across the slider axis as long as the slider is in the limits. The lower, the slower the movement.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of damping when movement is across axes orthogonal to the slider.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

The amount of restitution when movement is across axes orthogonal to the slider.


----





- |void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ param\: `Param`\ ) |const|

A factor applied to the movement across axes orthogonal to the slider.


----



## Method Descriptions





Returns the value of the given parameter.


----



|void| **set_param**\ (\ param\: `Param`, value\: [float](class_float.md)\ ) `🔗`

Assigns `value` to the given parameter.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Joint3D](class_joint3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [StaticBody3D](class_staticbody3d.md) · [RigidBody3D](class_rigidbody3d.md) · [float](class_float.md)

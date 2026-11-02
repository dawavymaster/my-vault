---
title: "Godot 4.7 - Generic6DOFJoint3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_generic6dofjoint3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_generic6dofjoint3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_generic6dofjoint3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Generic6DOFJoint3D


**Inherits:** [Joint3D](class_joint3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A physics joint that allows for complex movement and rotation between two 3D physics bodies.



## Description


The **Generic6DOFJoint3D** (6 Degrees Of Freedom) joint allows for implementing custom types of joints by locking the rotation and translation of certain axes.

The first 3 DOF represent the linear motion of the physics bodies and the last 3 DOF represent the angular motion of the physics bodies. Each axis can be either locked, or limited.



## Properties




```text
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_x/damping<class_Generic6DOFJoint3D_property_angular_limit_x/damping>`                       | ``1.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_limit_x/enabled<class_Generic6DOFJoint3D_property_angular_limit_x/enabled>`                       | ``true``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_x/erp<class_Generic6DOFJoint3D_property_angular_limit_x/erp>`                               | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_x/force_limit<class_Generic6DOFJoint3D_property_angular_limit_x/force_limit>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_x/lower_angle<class_Generic6DOFJoint3D_property_angular_limit_x/lower_angle>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_x/restitution<class_Generic6DOFJoint3D_property_angular_limit_x/restitution>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_x/softness<class_Generic6DOFJoint3D_property_angular_limit_x/softness>`                     | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_x/upper_angle<class_Generic6DOFJoint3D_property_angular_limit_x/upper_angle>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_y/damping<class_Generic6DOFJoint3D_property_angular_limit_y/damping>`                       | ``1.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_limit_y/enabled<class_Generic6DOFJoint3D_property_angular_limit_y/enabled>`                       | ``true``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_y/erp<class_Generic6DOFJoint3D_property_angular_limit_y/erp>`                               | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_y/force_limit<class_Generic6DOFJoint3D_property_angular_limit_y/force_limit>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_y/lower_angle<class_Generic6DOFJoint3D_property_angular_limit_y/lower_angle>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_y/restitution<class_Generic6DOFJoint3D_property_angular_limit_y/restitution>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_y/softness<class_Generic6DOFJoint3D_property_angular_limit_y/softness>`                     | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_y/upper_angle<class_Generic6DOFJoint3D_property_angular_limit_y/upper_angle>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_z/damping<class_Generic6DOFJoint3D_property_angular_limit_z/damping>`                       | ``1.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_limit_z/enabled<class_Generic6DOFJoint3D_property_angular_limit_z/enabled>`                       | ``true``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_z/erp<class_Generic6DOFJoint3D_property_angular_limit_z/erp>`                               | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_z/force_limit<class_Generic6DOFJoint3D_property_angular_limit_z/force_limit>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_z/lower_angle<class_Generic6DOFJoint3D_property_angular_limit_z/lower_angle>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_z/restitution<class_Generic6DOFJoint3D_property_angular_limit_z/restitution>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_z/softness<class_Generic6DOFJoint3D_property_angular_limit_z/softness>`                     | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_limit_z/upper_angle<class_Generic6DOFJoint3D_property_angular_limit_z/upper_angle>`               | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_motor_x/enabled<class_Generic6DOFJoint3D_property_angular_motor_x/enabled>`                       | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_motor_x/force_limit<class_Generic6DOFJoint3D_property_angular_motor_x/force_limit>`               | ``300.0`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_motor_x/target_velocity<class_Generic6DOFJoint3D_property_angular_motor_x/target_velocity>`       | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_motor_y/enabled<class_Generic6DOFJoint3D_property_angular_motor_y/enabled>`                       | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_motor_y/force_limit<class_Generic6DOFJoint3D_property_angular_motor_y/force_limit>`               | ``300.0`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_motor_y/target_velocity<class_Generic6DOFJoint3D_property_angular_motor_y/target_velocity>`       | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_motor_z/enabled<class_Generic6DOFJoint3D_property_angular_motor_z/enabled>`                       | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_motor_z/force_limit<class_Generic6DOFJoint3D_property_angular_motor_z/force_limit>`               | ``300.0`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_motor_z/target_velocity<class_Generic6DOFJoint3D_property_angular_motor_z/target_velocity>`       | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_x/damping<class_Generic6DOFJoint3D_property_angular_spring_x/damping>`                     | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_spring_x/enabled<class_Generic6DOFJoint3D_property_angular_spring_x/enabled>`                     | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_x/equilibrium_point<class_Generic6DOFJoint3D_property_angular_spring_x/equilibrium_point>` | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_x/stiffness<class_Generic6DOFJoint3D_property_angular_spring_x/stiffness>`                 | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_y/damping<class_Generic6DOFJoint3D_property_angular_spring_y/damping>`                     | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_spring_y/enabled<class_Generic6DOFJoint3D_property_angular_spring_y/enabled>`                     | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_y/equilibrium_point<class_Generic6DOFJoint3D_property_angular_spring_y/equilibrium_point>` | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_y/stiffness<class_Generic6DOFJoint3D_property_angular_spring_y/stiffness>`                 | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_z/damping<class_Generic6DOFJoint3D_property_angular_spring_z/damping>`                     | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`angular_spring_z/enabled<class_Generic6DOFJoint3D_property_angular_spring_z/enabled>`                     | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_z/equilibrium_point<class_Generic6DOFJoint3D_property_angular_spring_z/equilibrium_point>` | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`angular_spring_z/stiffness<class_Generic6DOFJoint3D_property_angular_spring_z/stiffness>`                 | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_x/damping<class_Generic6DOFJoint3D_property_linear_limit_x/damping>`                         | ``1.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_limit_x/enabled<class_Generic6DOFJoint3D_property_linear_limit_x/enabled>`                         | ``true``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_x/lower_distance<class_Generic6DOFJoint3D_property_linear_limit_x/lower_distance>`           | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_x/restitution<class_Generic6DOFJoint3D_property_linear_limit_x/restitution>`                 | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_x/softness<class_Generic6DOFJoint3D_property_linear_limit_x/softness>`                       | ``0.7``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_x/upper_distance<class_Generic6DOFJoint3D_property_linear_limit_x/upper_distance>`           | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_y/damping<class_Generic6DOFJoint3D_property_linear_limit_y/damping>`                         | ``1.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_limit_y/enabled<class_Generic6DOFJoint3D_property_linear_limit_y/enabled>`                         | ``true``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_y/lower_distance<class_Generic6DOFJoint3D_property_linear_limit_y/lower_distance>`           | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_y/restitution<class_Generic6DOFJoint3D_property_linear_limit_y/restitution>`                 | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_y/softness<class_Generic6DOFJoint3D_property_linear_limit_y/softness>`                       | ``0.7``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_y/upper_distance<class_Generic6DOFJoint3D_property_linear_limit_y/upper_distance>`           | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_z/damping<class_Generic6DOFJoint3D_property_linear_limit_z/damping>`                         | ``1.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_limit_z/enabled<class_Generic6DOFJoint3D_property_linear_limit_z/enabled>`                         | ``true``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_z/lower_distance<class_Generic6DOFJoint3D_property_linear_limit_z/lower_distance>`           | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_z/restitution<class_Generic6DOFJoint3D_property_linear_limit_z/restitution>`                 | ``0.5``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_z/softness<class_Generic6DOFJoint3D_property_linear_limit_z/softness>`                       | ``0.7``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_limit_z/upper_distance<class_Generic6DOFJoint3D_property_linear_limit_z/upper_distance>`           | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_motor_x/enabled<class_Generic6DOFJoint3D_property_linear_motor_x/enabled>`                         | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_motor_x/force_limit<class_Generic6DOFJoint3D_property_linear_motor_x/force_limit>`                 | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_motor_x/target_velocity<class_Generic6DOFJoint3D_property_linear_motor_x/target_velocity>`         | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_motor_y/enabled<class_Generic6DOFJoint3D_property_linear_motor_y/enabled>`                         | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_motor_y/force_limit<class_Generic6DOFJoint3D_property_linear_motor_y/force_limit>`                 | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_motor_y/target_velocity<class_Generic6DOFJoint3D_property_linear_motor_y/target_velocity>`         | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_motor_z/enabled<class_Generic6DOFJoint3D_property_linear_motor_z/enabled>`                         | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_motor_z/force_limit<class_Generic6DOFJoint3D_property_linear_motor_z/force_limit>`                 | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_motor_z/target_velocity<class_Generic6DOFJoint3D_property_linear_motor_z/target_velocity>`         | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_x/damping<class_Generic6DOFJoint3D_property_linear_spring_x/damping>`                       | ``0.01``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_spring_x/enabled<class_Generic6DOFJoint3D_property_linear_spring_x/enabled>`                       | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_x/equilibrium_point<class_Generic6DOFJoint3D_property_linear_spring_x/equilibrium_point>`   | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_x/stiffness<class_Generic6DOFJoint3D_property_linear_spring_x/stiffness>`                   | ``0.01``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_y/damping<class_Generic6DOFJoint3D_property_linear_spring_y/damping>`                       | ``0.01``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_spring_y/enabled<class_Generic6DOFJoint3D_property_linear_spring_y/enabled>`                       | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_y/equilibrium_point<class_Generic6DOFJoint3D_property_linear_spring_y/equilibrium_point>`   | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_y/stiffness<class_Generic6DOFJoint3D_property_linear_spring_y/stiffness>`                   | ``0.01``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_z/damping<class_Generic6DOFJoint3D_property_linear_spring_z/damping>`                       | ``0.01``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`linear_spring_z/enabled<class_Generic6DOFJoint3D_property_linear_spring_z/enabled>`                       | ``false`` |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_z/equilibrium_point<class_Generic6DOFJoint3D_property_linear_spring_z/equilibrium_point>`   | ``0.0``   |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`linear_spring_z/stiffness<class_Generic6DOFJoint3D_property_linear_spring_z/stiffness>`                   | ``0.01``  |
+---------------------------+-----------------------------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`get_flag_x<class_Generic6DOFJoint3D_method_get_flag_x>`\ (\ flag\: :ref:`Flag<enum_Generic6DOFJoint3D_Flag>`\ ) |const|                                 |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`get_flag_y<class_Generic6DOFJoint3D_method_get_flag_y>`\ (\ flag\: :ref:`Flag<enum_Generic6DOFJoint3D_Flag>`\ ) |const|                                 |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`   | :ref:`get_flag_z<class_Generic6DOFJoint3D_method_get_flag_z>`\ (\ flag\: :ref:`Flag<enum_Generic6DOFJoint3D_Flag>`\ ) |const|                                 |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param_x<class_Generic6DOFJoint3D_method_get_param_x>`\ (\ param\: :ref:`Param<enum_Generic6DOFJoint3D_Param>`\ ) |const|                            |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param_y<class_Generic6DOFJoint3D_method_get_param_y>`\ (\ param\: :ref:`Param<enum_Generic6DOFJoint3D_Param>`\ ) |const|                            |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_param_z<class_Generic6DOFJoint3D_method_get_param_z>`\ (\ param\: :ref:`Param<enum_Generic6DOFJoint3D_Param>`\ ) |const|                            |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_flag_x<class_Generic6DOFJoint3D_method_set_flag_x>`\ (\ flag\: :ref:`Flag<enum_Generic6DOFJoint3D_Flag>`, value\: :ref:`bool<class_bool>`\ )        |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_flag_y<class_Generic6DOFJoint3D_method_set_flag_y>`\ (\ flag\: :ref:`Flag<enum_Generic6DOFJoint3D_Flag>`, value\: :ref:`bool<class_bool>`\ )        |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_flag_z<class_Generic6DOFJoint3D_method_set_flag_z>`\ (\ flag\: :ref:`Flag<enum_Generic6DOFJoint3D_Flag>`, value\: :ref:`bool<class_bool>`\ )        |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param_x<class_Generic6DOFJoint3D_method_set_param_x>`\ (\ param\: :ref:`Param<enum_Generic6DOFJoint3D_Param>`, value\: :ref:`float<class_float>`\ ) |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param_y<class_Generic6DOFJoint3D_method_set_param_y>`\ (\ param\: :ref:`Param<enum_Generic6DOFJoint3D_Param>`, value\: :ref:`float<class_float>`\ ) |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_param_z<class_Generic6DOFJoint3D_method_set_param_z>`\ (\ param\: :ref:`Param<enum_Generic6DOFJoint3D_Param>`, value\: :ref:`float<class_float>`\ ) |
+---------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Param**: `🔗`




The minimum difference between the pivot points' axes.




The maximum difference between the pivot points' axes.




A factor applied to the movement across the axes. The lower, the slower the movement.




The amount of restitution on the axes' movement. The lower, the more momentum gets lost.




The amount of damping that happens at the linear motion across the axes.




The velocity the linear motor will try to reach.




The maximum force the linear motor will apply while trying to reach the velocity target.





	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!







	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!







	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!






The minimum rotation in negative direction to break loose and rotate around the axes.




The minimum rotation in positive direction to break loose and rotate around the axes.




The speed of all rotations across the axes.




The amount of rotational damping across the axes. The lower, the more damping occurs.




The amount of rotational restitution across the axes. The lower, the more restitution occurs.




The maximum amount of force that can occur, when rotating around the axes.




When rotating across the axes, this error tolerance factor defines how much the correction gets slowed down. The lower, the slower.




Target speed for the motor at the axes.




Maximum acceleration for the motor at the axes.





	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!







	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!







	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!






Represents the size of the `Param` enum.


----



enum **Flag**: `🔗`




If enabled, linear motion is possible within the given limits.




If enabled, rotational motion is possible within the given limits.





	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!







	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!






If enabled, there is a rotational motor across these axes.




If enabled, there is a linear motor across these axes.




Represents the size of the `Flag` enum.


----



## Property Descriptions






- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The amount of rotational damping across the X axis.

The lower, the longer an impulse from one side takes to travel to the other side.


----





- |void| **set_flag_x**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_x**\ (\ flag\: `Flag`\ ) |const|

If `true`, rotation across the X axis is limited.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

When rotating across the X axis, this error tolerance factor defines how much the correction gets slowed down. The lower, the slower.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The maximum amount of force that can occur, when rotating around the X axis.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The minimum rotation in negative direction to break loose and rotate around the X axis.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The amount of rotational restitution across the X axis. The lower, the more restitution occurs.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The speed of all rotations across the X axis.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The minimum rotation in positive direction to break loose and rotate around the X axis.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The amount of rotational damping across the Y axis. The lower, the more damping occurs.


----





- |void| **set_flag_y**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_y**\ (\ flag\: `Flag`\ ) |const|

If `true`, rotation across the Y axis is limited.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

When rotating across the Y axis, this error tolerance factor defines how much the correction gets slowed down. The lower, the slower.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The maximum amount of force that can occur, when rotating around the Y axis.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The minimum rotation in negative direction to break loose and rotate around the Y axis.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The amount of rotational restitution across the Y axis. The lower, the more restitution occurs.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The speed of all rotations across the Y axis.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The minimum rotation in positive direction to break loose and rotate around the Y axis.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The amount of rotational damping across the Z axis. The lower, the more damping occurs.


----





- |void| **set_flag_z**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_z**\ (\ flag\: `Flag`\ ) |const|

If `true`, rotation across the Z axis is limited.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

When rotating across the Z axis, this error tolerance factor defines how much the correction gets slowed down. The lower, the slower.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The maximum amount of force that can occur, when rotating around the Z axis.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The minimum rotation in negative direction to break loose and rotate around the Z axis.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The amount of rotational restitution across the Z axis. The lower, the more restitution occurs.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The speed of all rotations across the Z axis.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The minimum rotation in positive direction to break loose and rotate around the Z axis.


----





- |void| **set_flag_x**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_x**\ (\ flag\: `Flag`\ ) |const|

If `true`, a rotating motor at the X axis is enabled.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

Maximum acceleration for the motor at the X axis.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

Target speed for the motor at the X axis.


----





- |void| **set_flag_y**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_y**\ (\ flag\: `Flag`\ ) |const|

If `true`, a rotating motor at the Y axis is enabled.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

Maximum acceleration for the motor at the Y axis.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

Target speed for the motor at the Y axis.


----





- |void| **set_flag_z**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_z**\ (\ flag\: `Flag`\ ) |const|

If `true`, a rotating motor at the Z axis is enabled.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

Maximum acceleration for the motor at the Z axis.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

Target speed for the motor at the Z axis.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_flag_x**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_x**\ (\ flag\: `Flag`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_flag_y**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_y**\ (\ flag\: `Flag`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_flag_z**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_z**\ (\ flag\: `Flag`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The amount of damping that happens at the X motion.


----





- |void| **set_flag_x**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_x**\ (\ flag\: `Flag`\ ) |const|

If `true`, the linear motion across the X axis is limited.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The minimum difference between the pivot points' X axis.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The amount of restitution on the X axis movement. The lower, the more momentum gets lost.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

A factor applied to the movement across the X axis. The lower, the slower the movement.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The maximum difference between the pivot points' X axis.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The amount of damping that happens at the Y motion.


----





- |void| **set_flag_y**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_y**\ (\ flag\: `Flag`\ ) |const|

If `true`, the linear motion across the Y axis is limited.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The minimum difference between the pivot points' Y axis.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The amount of restitution on the Y axis movement. The lower, the more momentum gets lost.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

A factor applied to the movement across the Y axis. The lower, the slower the movement.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The maximum difference between the pivot points' Y axis.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The amount of damping that happens at the Z motion.


----





- |void| **set_flag_z**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_z**\ (\ flag\: `Flag`\ ) |const|

If `true`, the linear motion across the Z axis is limited.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The minimum difference between the pivot points' Z axis.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The amount of restitution on the Z axis movement. The lower, the more momentum gets lost.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

A factor applied to the movement across the Z axis. The lower, the slower the movement.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The maximum difference between the pivot points' Z axis.


----





- |void| **set_flag_x**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_x**\ (\ flag\: `Flag`\ ) |const|

If `true`, then there is a linear motor on the X axis. It will attempt to reach the target velocity while staying within the force limits.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The maximum force the linear motor can apply on the X axis while trying to reach the target velocity.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|

The speed that the linear motor will attempt to reach on the X axis.


----





- |void| **set_flag_y**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_y**\ (\ flag\: `Flag`\ ) |const|

If `true`, then there is a linear motor on the Y axis. It will attempt to reach the target velocity while staying within the force limits.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The maximum force the linear motor can apply on the Y axis while trying to reach the target velocity.


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|

The speed that the linear motor will attempt to reach on the Y axis.


----





- |void| **set_flag_z**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_z**\ (\ flag\: `Flag`\ ) |const|

If `true`, then there is a linear motor on the Z axis. It will attempt to reach the target velocity while staying within the force limits.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The maximum force the linear motor can apply on the Z axis while trying to reach the target velocity.


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|

The speed that the linear motor will attempt to reach on the Z axis.


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_flag_x**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_x**\ (\ flag\: `Flag`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_x**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_flag_y**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_y**\ (\ flag\: `Flag`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_y**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_flag_z**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_flag_z**\ (\ flag\: `Flag`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param_z**\ (\ param\: `Param`\ ) |const|


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



## Method Descriptions






	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_flag_x**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_flag_y**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_flag_z**\ (\ flag\: `Flag`, value\: [bool](class_bool.md)\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_param_x**\ (\ param\: `Param`, value\: [float](class_float.md)\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_param_y**\ (\ param\: `Param`, value\: [float](class_float.md)\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----



|void| **set_param_z**\ (\ param\: `Param`, value\: [float](class_float.md)\ ) `🔗`


	There is currently no description for this method. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Joint3D](class_joint3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [float](class_float.md) · [bool](class_bool.md)

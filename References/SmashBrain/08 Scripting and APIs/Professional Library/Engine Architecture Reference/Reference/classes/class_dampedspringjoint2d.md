---
title: "Godot 4.7 - DampedSpringJoint2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_dampedspringjoint2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_dampedspringjoint2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_dampedspringjoint2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# DampedSpringJoint2D


**Inherits:** [Joint2D](class_joint2d.md) **<** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A physics joint that connects two 2D physics bodies with a spring-like force.



## Description


A physics joint that connects two 2D physics bodies with a spring-like force. This behaves like a spring that always wants to stretch to a given length.



## Properties




```text
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`damping<class_DampedSpringJoint2D_property_damping>`         | ``1.0``  |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`length<class_DampedSpringJoint2D_property_length>`           | ``50.0`` |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`rest_length<class_DampedSpringJoint2D_property_rest_length>` | ``0.0``  |
+---------------------------+--------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`stiffness<class_DampedSpringJoint2D_property_stiffness>`     | ``20.0`` |
+---------------------------+--------------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_damping**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_damping**\ (\ )

The spring joint's damping ratio. A value between `0` and `1`. When the two bodies move into different directions the system tries to align them to the spring axis again. A high `damping` value forces the attached bodies to align faster.


----





- |void| **set_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_length**\ (\ )

The spring joint's maximum length. The two attached bodies cannot stretch it past this value.


----





- |void| **set_rest_length**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_rest_length**\ (\ )

When the bodies attached to the spring joint move they stretch or squash it. The joint always tries to resize towards this length.


----





- |void| **set_stiffness**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_stiffness**\ (\ )

The higher the value, the less the bodies attached to the joint will deform it. The joint applies an opposing force to the bodies, the product of the stiffness multiplied by the size difference from its resting length.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Joint2D](class_joint2d.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [float](class_float.md)

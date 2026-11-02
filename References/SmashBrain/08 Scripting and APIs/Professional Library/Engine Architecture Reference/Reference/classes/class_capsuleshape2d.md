---
title: "Godot 4.7 - CapsuleShape2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_capsuleshape2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_capsuleshape2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_capsuleshape2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CapsuleShape2D


**Inherits:** [Shape2D](class_shape2d.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A 2D capsule shape used for physics collision.



## Description


A 2D capsule shape, intended for use in physics. Usually used to provide a shape for a [CollisionShape2D](class_collisionshape2d.md).

**Performance:** **CapsuleShape2D** is fast to check collisions against, but it is slower than [RectangleShape2D](https://docs.godotengine.org/en/4.7/classes/class_rectangleshape2d.html) and [CircleShape2D](https://docs.godotengine.org/en/4.7/classes/class_circleshape2d.html).



## Properties




```text
+---------------------------+-------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`height<class_CapsuleShape2D_property_height>`         | ``30.0`` |
+---------------------------+-------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`mid_height<class_CapsuleShape2D_property_mid_height>` |          |
+---------------------------+-------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`radius<class_CapsuleShape2D_property_radius>`         | ``10.0`` |
+---------------------------+-------------------------------------------------------------+----------+
```



----



## Property Descriptions






- |void| **set_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_height**\ (\ )

The capsule's full height, including the semicircles.

**Note:** The `height` of a capsule must be at least twice its `radius`. Otherwise, the capsule becomes a circle. If the `height` is less than twice the `radius`, the properties adjust to a valid value.


----





- |void| **set_mid_height**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mid_height**\ (\ )

The capsule's height, excluding the semicircles. This is the height of the central rectangular part in the middle of the capsule, and is the distance between the centers of the two semicircles. This is a wrapper for `height`.


----





- |void| **set_radius**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_radius**\ (\ )

The capsule's radius.

**Note:** The `radius` of a capsule cannot be greater than half of its `height`. Otherwise, the capsule becomes a circle. If the `radius` is greater than half of the `height`, the properties adjust to a valid value.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Shape2D](class_shape2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CollisionShape2D](class_collisionshape2d.md) · [float](class_float.md)

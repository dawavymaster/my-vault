---
title: "Godot 4.7 - CollisionPolygon3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_collisionpolygon3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_collisionpolygon3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_collisionpolygon3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CollisionPolygon3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A node that provides a thickened polygon shape (a prism) to a [CollisionObject3D](class_collisionobject3d.md) parent.



## Description


A node that provides a thickened polygon shape (a prism) to a [CollisionObject3D](class_collisionobject3d.md) parent and allows it to be edited. The polygon can be concave or convex. This can give a detection shape to an [Area3D](class_area3d.md) or turn a [PhysicsBody3D](class_physicsbody3d.md) into a solid object.

**Warning:** A non-uniformly scaled [CollisionShape3D](class_collisionshape3d.md) will likely not behave as expected. Make sure to keep its scale the same on all axes and adjust its shape resource instead.



## Properties




```text
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------+
| :ref:`Color<class_Color>`                           | :ref:`debug_color<class_CollisionPolygon3D_property_debug_color>` | ``Color(0, 0, 0, 0)``    |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`debug_fill<class_CollisionPolygon3D_property_debug_fill>`   | ``true``                 |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`depth<class_CollisionPolygon3D_property_depth>`             | ``1.0``                  |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                             | :ref:`disabled<class_CollisionPolygon3D_property_disabled>`       | ``false``                |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                           | :ref:`margin<class_CollisionPolygon3D_property_margin>`           | ``0.04``                 |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`polygon<class_CollisionPolygon3D_property_polygon>`         | ``PackedVector2Array()`` |
+-----------------------------------------------------+-------------------------------------------------------------------+--------------------------+
```



----



## Property Descriptions






- |void| **set_debug_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_debug_color**\ (\ )

The collision shape color that is displayed in the editor, or in the running project if **Debug > Visible Collision Shapes** is checked at the top of the editor.

**Note:** The default value is [ProjectSettings.debug/shapes/collision/shape_color](class_projectsettings.md). The `Color(0, 0, 0, 0)` value documented here is a placeholder, and not the actual default debug color.


----





- |void| **set_enable_debug_fill**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_debug_fill**\ (\ )

If `true`, when the shape is displayed, it will show a solid fill color in addition to its wireframe.


----





- |void| **set_depth**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth**\ (\ )

Length that the resulting collision extends in either direction perpendicular to its 2D polygon.


----





- |void| **set_disabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_disabled**\ (\ )

If `true`, no collision will be produced. This property should be changed with [Object.set_deferred()](class_object.md).


----





- |void| **set_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_margin**\ (\ )

The collision margin for the generated [Shape3D](class_shape3d.md). See [Shape3D.margin](class_shape3d.md) for more details.


----





- |void| **set_polygon**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_polygon**\ (\ )

Array of vertices which define the 2D polygon in the local XY plane.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [CollisionObject3D](class_collisionobject3d.md) · [Area3D](class_area3d.md) · [PhysicsBody3D](class_physicsbody3d.md) · [CollisionShape3D](class_collisionshape3d.md) · [Color](class_color.md) · [bool](class_bool.md) · [float](class_float.md) · [PackedVector2Array](class_packedvector2array.md) · [ProjectSettings](class_projectsettings.md) · [Shape3D](class_shape3d.md)

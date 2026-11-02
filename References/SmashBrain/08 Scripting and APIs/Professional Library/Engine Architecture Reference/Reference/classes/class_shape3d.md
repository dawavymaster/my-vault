---
title: "Godot 4.7 - Shape3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "physics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_shape3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_shape3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_shape3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Shape3D


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [BoxShape3D](https://docs.godotengine.org/en/4.7/classes/class_boxshape3d.html), [CapsuleShape3D](class_capsuleshape3d.md), [ConcavePolygonShape3D](class_concavepolygonshape3d.md), [ConvexPolygonShape3D](class_convexpolygonshape3d.md), [CylinderShape3D](https://docs.godotengine.org/en/4.7/classes/class_cylindershape3d.html), [HeightMapShape3D](class_heightmapshape3d.md), [SeparationRayShape3D](https://docs.godotengine.org/en/4.7/classes/class_separationrayshape3d.html), [SphereShape3D](https://docs.godotengine.org/en/4.7/classes/class_sphereshape3d.html), [WorldBoundaryShape3D](https://docs.godotengine.org/en/4.7/classes/class_worldboundaryshape3d.html)

Abstract base class for 3D shapes used for physics collision.



## Description


Abstract base class for all 3D shapes, intended for use in physics.

**Performance:** Primitive shapes, especially [SphereShape3D](https://docs.godotengine.org/en/4.7/classes/class_sphereshape3d.html), are fast to check collisions against. [ConvexPolygonShape3D](class_convexpolygonshape3d.md) and [HeightMapShape3D](class_heightmapshape3d.md) are slower, and [ConcavePolygonShape3D](class_concavepolygonshape3d.md) is the slowest.



## Tutorials


- [Physics introduction](../tutorials/physics/physics_introduction.md)



## Properties




```text
+---------------------------+----------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`custom_solver_bias<class_Shape3D_property_custom_solver_bias>` | ``0.0``  |
+---------------------------+----------------------------------------------------------------------+----------+
| :ref:`float<class_float>` | :ref:`margin<class_Shape3D_property_margin>`                         | ``0.04`` |
+---------------------------+----------------------------------------------------------------------+----------+
```




## Methods




```text
+-----------------------------------+------------------------------------------------------------------+
| :ref:`ArrayMesh<class_ArrayMesh>` | :ref:`get_debug_mesh<class_Shape3D_method_get_debug_mesh>`\ (\ ) |
+-----------------------------------+------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_custom_solver_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_custom_solver_bias**\ (\ )

The shape's custom solver bias. Defines how much bodies react to enforce contact separation when this shape is involved.

When set to `0`, the default value from [ProjectSettings.physics/3d/solver/default_contact_bias](class_projectsettings.md) is used.

**Note:** `custom_solver_bias` is only effective when using GodotPhysics3D. It has no effect when using Jolt Physics.


----





- |void| **set_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_margin**\ (\ )

The collision margin for the shape. This is not used in Godot Physics.

Collision margins allow collision detection to be more efficient by adding an extra shell around shapes. Collision algorithms are more expensive when objects overlap by more than their margin, so a higher value for margins is better for performance, at the cost of accuracy around edges as it makes them less sharp.


----



## Method Descriptions





Returns the [ArrayMesh](class_arraymesh.md) used to draw the debug collision for this **Shape3D**.

Related: [Physics hub](../../Topic%20Hubs/Physics.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [CapsuleShape3D](class_capsuleshape3d.md) · [ConcavePolygonShape3D](class_concavepolygonshape3d.md) · [ConvexPolygonShape3D](class_convexpolygonshape3d.md) · [HeightMapShape3D](class_heightmapshape3d.md) · [float](class_float.md) · [ArrayMesh](class_arraymesh.md) · [ProjectSettings](class_projectsettings.md) · [Physics introduction](../tutorials/physics/physics_introduction.md)

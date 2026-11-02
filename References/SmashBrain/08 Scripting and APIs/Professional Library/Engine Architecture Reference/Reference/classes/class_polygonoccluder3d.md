---
title: "Godot 4.7 - PolygonOccluder3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_polygonoccluder3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_polygonoccluder3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_polygonoccluder3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PolygonOccluder3D


**Inherits:** [Occluder3D](https://docs.godotengine.org/en/4.7/classes/class_occluder3d.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Flat 2D polygon shape for use with occlusion culling in [OccluderInstance3D](class_occluderinstance3d.md).



## Description


**PolygonOccluder3D** stores a polygon shape that can be used by the engine's occlusion culling system. When an [OccluderInstance3D](class_occluderinstance3d.md) with a **PolygonOccluder3D** is selected in the editor, an editor will appear at the top of the 3D viewport so you can add/remove points. All points must be placed on the same 2D plane, which means it is not possible to create arbitrary 3D shapes with a single **PolygonOccluder3D**. To use arbitrary 3D shapes as occluders, use [ArrayOccluder3D](class_arrayoccluder3d.md) or [OccluderInstance3D](class_occluderinstance3d.md)'s baking feature instead.

See [OccluderInstance3D](class_occluderinstance3d.md)'s documentation for instructions on setting up occlusion culling.



## Tutorials


- [Occlusion culling](../tutorials/3d/occlusion_culling.md)



## Properties




```text
+-----------------------------------------------------+----------------------------------------------------------+--------------------------+
| :ref:`PackedVector2Array<class_PackedVector2Array>` | :ref:`polygon<class_PolygonOccluder3D_property_polygon>` | ``PackedVector2Array()`` |
+-----------------------------------------------------+----------------------------------------------------------+--------------------------+
```



----



## Property Descriptions






- |void| **set_polygon**\ (\ value\: [PackedVector2Array](class_packedvector2array.md)\ )
- [PackedVector2Array](class_packedvector2array.md) **get_polygon**\ (\ )

The polygon to use for occlusion culling. The polygon can be convex or concave, but it should have as few points as possible to maximize performance.

The polygon must *not* have intersecting lines. Otherwise, triangulation will fail (with an error message printed).

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector2Array](class_packedvector2array.md) for more details.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OccluderInstance3D](class_occluderinstance3d.md) · [ArrayOccluder3D](class_arrayoccluder3d.md) · [PackedVector2Array](class_packedvector2array.md) · [Occlusion culling](../tutorials/3d/occlusion_culling.md)

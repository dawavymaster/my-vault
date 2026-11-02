---
title: "Godot 4.7 - ArrayOccluder3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_arrayoccluder3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_arrayoccluder3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_arrayoccluder3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ArrayOccluder3D


**Inherits:** [Occluder3D](https://docs.godotengine.org/en/4.7/classes/class_occluder3d.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

3D polygon shape for use with occlusion culling in [OccluderInstance3D](class_occluderinstance3d.md).



## Description


**ArrayOccluder3D** stores an arbitrary 3D polygon shape that can be used by the engine's occlusion culling system. This is analogous to [ArrayMesh](class_arraymesh.md), but for occluders.

See [OccluderInstance3D](class_occluderinstance3d.md)'s documentation for instructions on setting up occlusion culling.



## Tutorials


- [Occlusion culling](../tutorials/3d/occlusion_culling.md)



## Properties




```text
+-----------------------------------------------------+----------------------------------------------------------+--------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>`     | :ref:`indices<class_ArrayOccluder3D_property_indices>`   | ``PackedInt32Array()``   |
+-----------------------------------------------------+----------------------------------------------------------+--------------------------+
| :ref:`PackedVector3Array<class_PackedVector3Array>` | :ref:`vertices<class_ArrayOccluder3D_property_vertices>` | ``PackedVector3Array()`` |
+-----------------------------------------------------+----------------------------------------------------------+--------------------------+
```




## Methods




```text
+--------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`set_arrays<class_ArrayOccluder3D_method_set_arrays>`\ (\ vertices\: :ref:`PackedVector3Array<class_PackedVector3Array>`, indices\: :ref:`PackedInt32Array<class_PackedInt32Array>`\ ) |
+--------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_indices**\ (\ value\: [PackedInt32Array](class_packedint32array.md)\ )
- [PackedInt32Array](class_packedint32array.md) **get_indices**\ (\ )

The occluder's index position. Indices determine which points from the `vertices` array should be drawn, and in which order.

**Note:** The occluder is always updated after setting this value. If creating occluders procedurally, consider using `set_arrays()` instead to avoid updating the occluder twice when it's created.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedInt32Array](class_packedint32array.md) for more details.


----





- |void| **set_vertices**\ (\ value\: [PackedVector3Array](class_packedvector3array.md)\ )
- [PackedVector3Array](class_packedvector3array.md) **get_vertices**\ (\ )

The occluder's vertex positions in local 3D coordinates.

**Note:** The occluder is always updated after setting this value. If creating occluders procedurally, consider using `set_arrays()` instead to avoid updating the occluder twice when it's created.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedVector3Array](class_packedvector3array.md) for more details.


----



## Method Descriptions




|void| **set_arrays**\ (\ vertices\: [PackedVector3Array](class_packedvector3array.md), indices\: [PackedInt32Array](class_packedint32array.md)\ ) `🔗`

Sets `indices` and `vertices`, while updating the final occluder only once after both values are set.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OccluderInstance3D](class_occluderinstance3d.md) · [ArrayMesh](class_arraymesh.md) · [PackedInt32Array](class_packedint32array.md) · [PackedVector3Array](class_packedvector3array.md) · [Occlusion culling](../tutorials/3d/occlusion_culling.md)

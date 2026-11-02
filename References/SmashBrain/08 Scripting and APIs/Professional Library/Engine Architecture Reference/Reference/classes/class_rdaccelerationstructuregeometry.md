---
title: "Godot 4.7 - RDAccelerationStructureGeometry"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdaccelerationstructuregeometry.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdaccelerationstructuregeometry.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdaccelerationstructuregeometry.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDAccelerationStructureGeometry


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Acceleration structure geometry (used by [RenderingDevice](class_renderingdevice.md)).



## Description


**RDAccelerationStructureGeometry** describes a set of triangles used as raytracing geometry in the [RenderingDevice.blas_create()](class_renderingdevice.md) method.

The geometry is always in triangle list form, either indexed or non-indexed. Triangle strips are not supported.



## Properties




```text
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| |bitfield|\[:ref:`AccelerationStructureGeometryFlagBits<enum_RenderingDevice_AccelerationStructureGeometryFlagBits>`\] | :ref:`flags<class_RDAccelerationStructureGeometry_property_flags>`                 | ``0``     |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`RID<class_RID>`                                                                                                  | :ref:`index_buffer<class_RDAccelerationStructureGeometry_property_index_buffer>`   | ``RID()`` |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                                                                  | :ref:`index_count<class_RDAccelerationStructureGeometry_property_index_count>`     | ``0``     |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                                                                  | :ref:`index_offset<class_RDAccelerationStructureGeometry_property_index_offset>`   | ``0``     |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`RID<class_RID>`                                                                                                  | :ref:`vertex_buffer<class_RDAccelerationStructureGeometry_property_vertex_buffer>` | ``RID()`` |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                                                                  | :ref:`vertex_count<class_RDAccelerationStructureGeometry_property_vertex_count>`   | ``0``     |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`DataFormat<enum_RenderingDevice_DataFormat>`                                                                     | :ref:`vertex_format<class_RDAccelerationStructureGeometry_property_vertex_format>` | ``232``   |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                                                                  | :ref:`vertex_offset<class_RDAccelerationStructureGeometry_property_vertex_offset>` | ``0``     |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                                                                                  | :ref:`vertex_stride<class_RDAccelerationStructureGeometry_property_vertex_stride>` | ``0``     |
+------------------------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions




|bitfield|\[[AccelerationStructureGeometryFlagBits](class_renderingdevice.md)\] **flags** = `0` `🔗`


- |void| **set_flags**\ (\ value\: |bitfield|\[[AccelerationStructureGeometryFlagBits](class_renderingdevice.md)\]\ )
- |bitfield|\[[AccelerationStructureGeometryFlagBits](class_renderingdevice.md)\] **get_flags**\ (\ )

Flags for the geometry.


----





- |void| **set_index_buffer**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_index_buffer**\ (\ )

Buffer containing vertex indices. If `null`, triangles are non-indexed.


----





- |void| **set_index_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_index_count**\ (\ )

Number of indices used by this geometry in `index_buffer`.


----





- |void| **set_index_offset**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_index_offset**\ (\ )

Byte offset of the first index in `index_buffer`.


----





- |void| **set_vertex_buffer**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_vertex_buffer**\ (\ )

Buffer containing vertices.


----





- |void| **set_vertex_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_vertex_count**\ (\ )

Number of vertices used by this geometry in `vertex_buffer`.


----





- |void| **set_vertex_format**\ (\ value\: [DataFormat](class_renderingdevice.md)\ )
- [DataFormat](class_renderingdevice.md) **get_vertex_format**\ (\ )

Format of the vertices in `vertex_buffer`.


----





- |void| **set_vertex_offset**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_vertex_offset**\ (\ )

Byte offset of the first vertex in `vertex_buffer`.


----





- |void| **set_vertex_stride**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_vertex_stride**\ (\ )

Number of bytes between each vertex in `vertex_buffer`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [RID](class_rid.md) · [int](class_int.md)

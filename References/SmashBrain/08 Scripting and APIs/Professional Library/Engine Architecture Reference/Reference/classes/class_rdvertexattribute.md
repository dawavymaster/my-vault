---
title: "Godot 4.7 - RDVertexAttribute"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdvertexattribute.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdvertexattribute.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdvertexattribute.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDVertexAttribute


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Vertex attribute (used by [RenderingDevice](class_renderingdevice.md)).



## Description


This object is used by [RenderingDevice](class_renderingdevice.md).



## Properties




```text
+--------------------------------------------------------------+--------------------------------------------------------------+----------------+
| :ref:`int<class_int>`                                        | :ref:`binding<class_RDVertexAttribute_property_binding>`     | ``4294967295`` |
+--------------------------------------------------------------+--------------------------------------------------------------+----------------+
| :ref:`DataFormat<enum_RenderingDevice_DataFormat>`           | :ref:`format<class_RDVertexAttribute_property_format>`       | ``232``        |
+--------------------------------------------------------------+--------------------------------------------------------------+----------------+
| :ref:`VertexFrequency<enum_RenderingDevice_VertexFrequency>` | :ref:`frequency<class_RDVertexAttribute_property_frequency>` | ``0``          |
+--------------------------------------------------------------+--------------------------------------------------------------+----------------+
| :ref:`int<class_int>`                                        | :ref:`location<class_RDVertexAttribute_property_location>`   | ``0``          |
+--------------------------------------------------------------+--------------------------------------------------------------+----------------+
| :ref:`int<class_int>`                                        | :ref:`offset<class_RDVertexAttribute_property_offset>`       | ``0``          |
+--------------------------------------------------------------+--------------------------------------------------------------+----------------+
| :ref:`int<class_int>`                                        | :ref:`stride<class_RDVertexAttribute_property_stride>`       | ``0``          |
+--------------------------------------------------------------+--------------------------------------------------------------+----------------+
```



----



## Property Descriptions






- |void| **set_binding**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_binding**\ (\ )

The index of the buffer in the vertex buffer array to bind this vertex attribute. When set to `-1`, it defaults to the index of the attribute.

**Note:** You cannot mix binding explicitly assigned attributes with implicitly assigned ones (i.e. `-1`). Either all attributes must have their binding set to `-1`, or all must have explicit bindings.


----





- |void| **set_format**\ (\ value\: [DataFormat](class_renderingdevice.md)\ )
- [DataFormat](class_renderingdevice.md) **get_format**\ (\ )

The way that this attribute's data is interpreted when sent to a shader.


----





- |void| **set_frequency**\ (\ value\: [VertexFrequency](class_renderingdevice.md)\ )
- [VertexFrequency](class_renderingdevice.md) **get_frequency**\ (\ )

The rate at which this attribute is pulled from its vertex buffer.


----





- |void| **set_location**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_location**\ (\ )

The location in the shader that this attribute is bound to.


----





- |void| **set_offset**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_offset**\ (\ )

The number of bytes between the start of the vertex buffer and the first instance of this attribute.


----





- |void| **set_stride**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stride**\ (\ )

The number of bytes between the starts of consecutive instances of this attribute.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [int](class_int.md)

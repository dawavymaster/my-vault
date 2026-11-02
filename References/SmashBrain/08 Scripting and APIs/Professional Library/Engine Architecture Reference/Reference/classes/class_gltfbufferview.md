---
title: "Godot 4.7 - GLTFBufferView"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_gltfbufferview.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_gltfbufferview.rst) · [Unmodified local source](../../Source%20Files/classes/class_gltfbufferview.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GLTFBufferView


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a glTF buffer view.



## Description


GLTFBufferView is a data structure representing a glTF `bufferView` that would be found in the `"bufferViews"` array. A buffer is a blob of binary data. A buffer view is a slice of a buffer that can be used to identify and extract data from the buffer.

Most custom uses of buffers only need to use the `buffer`, `byte_length`, and `byte_offset`. The `byte_stride` and `indices` properties are for more advanced use cases such as interleaved mesh data encoded for the GPU.



## Tutorials


- [Buffers, BufferViews, and Accessors in Khronos glTF specification](https://github.com/KhronosGroup/glTF-Tutorials/blob/master/gltfTutorial/gltfTutorial_005_BuffersBufferViewsAccessors.md)

- [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)



## Properties




```text
+-------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`   | :ref:`buffer<class_GLTFBufferView_property_buffer>`                       | ``-1``    |
+-------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`   | :ref:`byte_length<class_GLTFBufferView_property_byte_length>`             | ``0``     |
+-------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`   | :ref:`byte_offset<class_GLTFBufferView_property_byte_offset>`             | ``0``     |
+-------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`   | :ref:`byte_stride<class_GLTFBufferView_property_byte_stride>`             | ``-1``    |
+-------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`indices<class_GLTFBufferView_property_indices>`                     | ``false`` |
+-------------------------+---------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>` | :ref:`vertex_attributes<class_GLTFBufferView_property_vertex_attributes>` | ``false`` |
+-------------------------+---------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-----------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`GLTFBufferView<class_GLTFBufferView>`   | :ref:`from_dictionary<class_GLTFBufferView_method_from_dictionary>`\ (\ dictionary\: :ref:`Dictionary<class_Dictionary>`\ ) |static|     |
+-----------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedByteArray<class_PackedByteArray>` | :ref:`load_buffer_view_data<class_GLTFBufferView_method_load_buffer_view_data>`\ (\ state\: :ref:`GLTFState<class_GLTFState>`\ ) |const| |
+-----------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>`           | :ref:`to_dictionary<class_GLTFBufferView_method_to_dictionary>`\ (\ ) |const|                                                            |
+-----------------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_buffer**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_buffer**\ (\ )

The index of the buffer this buffer view is referencing. If `-1`, this buffer view is not referencing any buffer.


----





- |void| **set_byte_length**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_byte_length**\ (\ )

The length, in bytes, of this buffer view. If `0`, this buffer view is empty.


----





- |void| **set_byte_offset**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_byte_offset**\ (\ )

The offset, in bytes, from the start of the buffer to the start of this buffer view.


----





- |void| **set_byte_stride**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_byte_stride**\ (\ )

The stride, in bytes, between interleaved data. If `-1`, this buffer view is not interleaved.


----





- |void| **set_indices**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_indices**\ (\ )

`true` if the GLTFBufferView's OpenGL GPU buffer type is an `ELEMENT_ARRAY_BUFFER` used for vertex indices (integer constant `34963`). `false` if the buffer type is any other value. See [Buffers, BufferViews, and Accessors](https://github.com/KhronosGroup/glTF-Tutorials/blob/master/gltfTutorial/gltfTutorial_005_BuffersBufferViewsAccessors.md) for possible values. This property is set on import and used on export.


----





- |void| **set_vertex_attributes**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_vertex_attributes**\ (\ )

`true` if the GLTFBufferView's OpenGL GPU buffer type is an `ARRAY_BUFFER` used for vertex attributes (integer constant `34962`). `false` if the buffer type is any other value. See [Buffers, BufferViews, and Accessors](https://github.com/KhronosGroup/glTF-Tutorials/blob/master/gltfTutorial/gltfTutorial_005_BuffersBufferViewsAccessors.md) for possible values. This property is set on import and used on export.


----



## Method Descriptions





Creates a new GLTFBufferView instance by parsing the given [Dictionary](class_dictionary.md).


----




Loads the buffer view data from the buffer referenced by this buffer view in the given [GLTFState](class_gltfstate.md). Interleaved data with a byte stride is not yet supported by this method. The data is returned as a [PackedByteArray](class_packedbytearray.md).


----




Serializes this GLTFBufferView instance into a [Dictionary](class_dictionary.md).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [int](class_int.md) · [bool](class_bool.md) · [Dictionary](class_dictionary.md) · [PackedByteArray](class_packedbytearray.md) · [GLTFState](class_gltfstate.md) · [Runtime file loading and saving](../tutorials/io/runtime_file_loading_and_saving.md)

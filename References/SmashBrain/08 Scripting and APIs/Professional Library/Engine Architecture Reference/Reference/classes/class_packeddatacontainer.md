---
title: "Godot 4.7 - PackedDataContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_packeddatacontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_packeddatacontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_packeddatacontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# PackedDataContainer


**Deprecated:** Use [@GlobalScope.var_to_bytes()](class_@globalscope.md) or [FileAccess.store_var()](class_fileaccess.md) instead. To enable data compression, use [PackedByteArray.compress()](class_packedbytearray.md) or [FileAccess.open_compressed()](class_fileaccess.md).

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Efficiently packs and serializes [Array](class_array.md) or [Dictionary](class_dictionary.md).



## Description


**PackedDataContainer** can be used to efficiently store data from untyped containers. The data is packed into raw bytes and can be saved to file. Only [Array](class_array.md) and [Dictionary](class_dictionary.md) can be stored this way.

You can retrieve the data by iterating on the container, which will work as if iterating on the packed data itself. If the packed container is a [Dictionary](class_dictionary.md), the data can be retrieved by key names ([String](class_string.md)/[StringName](class_stringname.md) only).


```text
var data = { "key": "value", "another_key": 123, "lock": Vector2() }
var packed = PackedDataContainer.new()
packed.pack(data)
ResourceSaver.save(packed, "packed_data.res")
```


```text
var container = load("packed_data.res")
for key in container:
    prints(key, container[key])
```

Prints:


```text
key value
lock (0, 0)
another_key 123
```

Nested containers will be packed recursively. While iterating, they will be returned as [PackedDataContainerRef](https://docs.godotengine.org/en/4.7/classes/class_packeddatacontainerref.html).



## Methods




```text
+---------------------------------------+-------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>` | :ref:`pack<class_PackedDataContainer_method_pack>`\ (\ value\: :ref:`Variant<class_Variant>`\ ) |
+---------------------------------------+-------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`size<class_PackedDataContainer_method_size>`\ (\ ) |const|                                |
+---------------------------------------+-------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Packs the given container into a binary representation. The `value` must be either [Array](class_array.md) or [Dictionary](class_dictionary.md), any other type will result in invalid data error.

**Note:** Subsequent calls to this method will overwrite the existing data.


----




Returns the size of the packed container (see [Array.size()](class_array.md) and [Dictionary.size()](class_dictionary.md)).

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [@GlobalScope](class_@globalscope.md) · [FileAccess](class_fileaccess.md) · [PackedByteArray](class_packedbytearray.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Array](class_array.md) · [Dictionary](class_dictionary.md) · [String](class_string.md) · [StringName](class_stringname.md) · [Variant](class_variant.md) · [int](class_int.md)

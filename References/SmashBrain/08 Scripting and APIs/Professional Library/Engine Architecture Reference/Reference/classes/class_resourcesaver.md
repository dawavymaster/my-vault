---
title: "Godot 4.7 - ResourceSaver"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourcesaver.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourcesaver.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourcesaver.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceSaver


**Inherits:** [Object](class_object.md)

A singleton for saving [Resource](class_resource.md)\ s to the filesystem.



## Description


A singleton for saving resource types to the filesystem.

It uses the many [ResourceFormatSaver](class_resourceformatsaver.md) classes registered in the engine (either built-in or from a plugin) to save resource data to text-based (e.g. `.tres` or `.tscn`) or binary files (e.g. `.res` or `.scn`).



## Methods




```text
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_resource_format_saver<class_ResourceSaver_method_add_resource_format_saver>`\ (\ format_saver\: :ref:`ResourceFormatSaver<class_ResourceFormatSaver>`, at_front\: :ref:`bool<class_bool>` = false\ )      |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`get_recognized_extensions<class_ResourceSaver_method_get_recognized_extensions>`\ (\ type\: :ref:`Resource<class_Resource>`\ )                                                                                |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                             | :ref:`get_resource_id_for_path<class_ResourceSaver_method_get_resource_id_for_path>`\ (\ path\: :ref:`String<class_String>`, generate\: :ref:`bool<class_bool>` = false\ )                                          |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`remove_resource_format_saver<class_ResourceSaver_method_remove_resource_format_saver>`\ (\ format_saver\: :ref:`ResourceFormatSaver<class_ResourceFormatSaver>`\ )                                            |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`             | :ref:`save<class_ResourceSaver_method_save>`\ (\ resource\: :ref:`Resource<class_Resource>`, path\: :ref:`String<class_String>` = "", flags\: |bitfield|\[:ref:`SaverFlags<enum_ResourceSaver_SaverFlags>`\] = 0\ ) |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Error<enum_@GlobalScope_Error>`             | :ref:`set_uid<class_ResourceSaver_method_set_uid>`\ (\ resource\: :ref:`String<class_String>`, uid\: :ref:`int<class_int>`\ )                                                                                       |
+---------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




flags **SaverFlags**: `🔗`




No resource saving option.




Save the resource with a path relative to the scene which uses it.




Bundles external resources.




Changes the [Resource.resource_path](class_resource.md) of the saved resource to match its new location.




Do not save editor-specific metadata (identified by their `__editor` prefix).




Save as big endian (see [FileAccess.big_endian](class_fileaccess.md)).




Compress the resource on save using [FileAccess.COMPRESSION_ZSTD](class_fileaccess.md). Only available for binary resource types.




Take over the paths of the saved subresources (see [Resource.take_over_path()](class_resource.md)).


----



## Method Descriptions




|void| **add_resource_format_saver**\ (\ format_saver\: [ResourceFormatSaver](class_resourceformatsaver.md), at_front\: [bool](class_bool.md) = false\ ) `🔗`

Registers a new [ResourceFormatSaver](class_resourceformatsaver.md). The ResourceSaver will use the ResourceFormatSaver as described in `save()`.

This method is performed implicitly for ResourceFormatSavers written in GDScript (see [ResourceFormatSaver](class_resourceformatsaver.md) for more information).


----




Returns the list of extensions available for saving a resource of a given type.


----




Returns the resource ID for the given path. If `generate` is `true`, a new resource ID will be generated if one for the path is not found. If `generate` is `false` and the path is not found, [ResourceUID.INVALID_ID](class_resourceuid.md) is returned.


----



|void| **remove_resource_format_saver**\ (\ format_saver\: [ResourceFormatSaver](class_resourceformatsaver.md)\ ) `🔗`

Unregisters the given [ResourceFormatSaver](class_resourceformatsaver.md).


----




Saves a resource to disk to the given path, using a [ResourceFormatSaver](class_resourceformatsaver.md) that recognizes the resource object. If `path` is empty, **ResourceSaver** will try to use [Resource.resource_path](class_resource.md).

The `flags` bitmask can be specified to customize the save behavior.

Returns [@GlobalScope.OK](class_@globalscope.md) on success.

**Note:** When the project is running, any generated UID associated with the resource will not be saved as the required code is only executed in editor mode.


----




Sets the UID of the given `resource` path to `uid`. You can generate a new UID using [ResourceUID.create_id()](class_resourceuid.md).

Since resources will normally get a UID automatically, this method is only useful in very specific cases.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [Resource](class_resource.md) · [ResourceFormatSaver](class_resourceformatsaver.md) · [bool](class_bool.md) · [PackedStringArray](class_packedstringarray.md) · [int](class_int.md) · [String](class_string.md) · [@GlobalScope](class_@globalscope.md) · [FileAccess](class_fileaccess.md) · [ResourceUID](class_resourceuid.md)

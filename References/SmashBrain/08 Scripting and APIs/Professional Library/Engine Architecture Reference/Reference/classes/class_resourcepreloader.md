---
title: "Godot 4.7 - ResourcePreloader"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourcepreloader.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourcepreloader.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourcepreloader.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourcePreloader


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

A node used to preload sub-resources inside a scene.



## Description


This node is used to preload sub-resources inside a scene, so when the scene is loaded, all the resources are ready to use and can be retrieved from the preloader. You can add the resources using the ResourcePreloader tab when the node is selected.

GDScript has a simplified [@GDScript.preload()](class_@gdscript.md) built-in method which can be used in most situations, leaving the use of **ResourcePreloader** for more advanced scenarios.



## Methods




```text
+---------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`add_resource<class_ResourcePreloader_method_add_resource>`\ (\ name\: :ref:`StringName<class_StringName>`, resource\: :ref:`Resource<class_Resource>`\ )          |
+---------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Resource<class_Resource>`                   | :ref:`get_resource<class_ResourcePreloader_method_get_resource>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                              |
+---------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`get_resource_list<class_ResourcePreloader_method_get_resource_list>`\ (\ ) |const|                                                                                |
+---------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                           | :ref:`has_resource<class_ResourcePreloader_method_has_resource>`\ (\ name\: :ref:`StringName<class_StringName>`\ ) |const|                                              |
+---------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`remove_resource<class_ResourcePreloader_method_remove_resource>`\ (\ name\: :ref:`StringName<class_StringName>`\ )                                                |
+---------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                            | :ref:`rename_resource<class_ResourcePreloader_method_rename_resource>`\ (\ name\: :ref:`StringName<class_StringName>`, newname\: :ref:`StringName<class_StringName>`\ ) |
+---------------------------------------------------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions




|void| **add_resource**\ (\ name\: [StringName](class_stringname.md), resource\: [Resource](class_resource.md)\ ) `🔗`

Adds a resource to the preloader with the given `name`. If a resource with the given `name` already exists, the new resource will be renamed to "`name` N" where N is an incrementing number starting from 2.


----




Returns the resource associated to `name`.


----




Returns the list of resources inside the preloader.


----




Returns `true` if the preloader contains a resource associated to `name`.


----



|void| **remove_resource**\ (\ name\: [StringName](class_stringname.md)\ ) `🔗`

Removes the resource associated to `name` from the preloader.


----



|void| **rename_resource**\ (\ name\: [StringName](class_stringname.md), newname\: [StringName](class_stringname.md)\ ) `🔗`

Renames a resource inside the preloader from `name` to `newname`.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [@GDScript](class_@gdscript.md) · [StringName](class_stringname.md) · [Resource](class_resource.md) · [PackedStringArray](class_packedstringarray.md) · [bool](class_bool.md)

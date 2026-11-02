---
title: "Godot 4.7 - ResourceUID"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceuid.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceuid.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceuid.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceUID


**Inherits:** [Object](class_object.md)

A singleton that manages the unique identifiers of all resources within a project.



## Description


Resource UIDs (Unique IDentifiers) allow the engine to keep references between resources intact, even if files are renamed or moved. They can be accessed with `uid://`.

**ResourceUID** keeps track of all registered resource UIDs in a project, generates new UIDs, and converts between their string and integer representations.



## Methods




```text
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`add_id<class_ResourceUID_method_add_id>`\ (\ id\: :ref:`int<class_int>`, path\: :ref:`String<class_String>`\ ) |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`create_id<class_ResourceUID_method_create_id>`\ (\ )                                                           |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`create_id_for_path<class_ResourceUID_method_create_id_for_path>`\ (\ path\: :ref:`String<class_String>`\ )     |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`ensure_path<class_ResourceUID_method_ensure_path>`\ (\ path_or_uid\: :ref:`String<class_String>`\ ) |static|   |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_id_path<class_ResourceUID_method_get_id_path>`\ (\ id\: :ref:`int<class_int>`\ ) |const|                   |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`has_id<class_ResourceUID_method_has_id>`\ (\ id\: :ref:`int<class_int>`\ ) |const|                             |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`id_to_text<class_ResourceUID_method_id_to_text>`\ (\ id\: :ref:`int<class_int>`\ ) |const|                     |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`path_to_uid<class_ResourceUID_method_path_to_uid>`\ (\ path\: :ref:`String<class_String>`\ ) |static|          |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`remove_id<class_ResourceUID_method_remove_id>`\ (\ id\: :ref:`int<class_int>`\ )                               |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| |void|                      | :ref:`set_id<class_ResourceUID_method_set_id>`\ (\ id\: :ref:`int<class_int>`, path\: :ref:`String<class_String>`\ ) |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`text_to_id<class_ResourceUID_method_text_to_id>`\ (\ text_id\: :ref:`String<class_String>`\ ) |const|          |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`uid_to_path<class_ResourceUID_method_uid_to_path>`\ (\ uid\: :ref:`String<class_String>`\ ) |static|           |
+-----------------------------+----------------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**INVALID_ID** = `-1` `🔗`

The value to use for an invalid UID, for example if the resource could not be loaded.

Its text representation is `uid://<invalid>`.


----



## Method Descriptions




|void| **add_id**\ (\ id\: [int](class_int.md), path\: [String](class_string.md)\ ) `🔗`

Adds a new UID value which is mapped to the given resource path.

Fails with an error if the UID already exists, so be sure to check `has_id()` beforehand, or use `set_id()` instead.


----




Generates a random resource UID which is guaranteed to be unique within the list of currently loaded UIDs.

In order for this UID to be registered, you must call `add_id()` or `set_id()`.


----




Like `create_id()`, but the UID is seeded with the provided `path` and project name. UIDs generated for that path will be always the same within the current project.


----




Returns a path, converting `path_or_uid` if necessary. Fails and returns an empty string if an invalid UID is provided.


----




Returns the path that the given UID value refers to.

Fails with an error if the UID does not exist, so be sure to check `has_id()` beforehand.


----




Returns whether the given UID value is known to the cache.


----




Converts the given UID to a `uid://` string value.


----




Converts the provided resource `path` to a UID. Returns the unchanged path if it has no associated UID.


----



|void| **remove_id**\ (\ id\: [int](class_int.md)\ ) `🔗`

Removes a loaded UID value from the cache.

Fails with an error if the UID does not exist, so be sure to check `has_id()` beforehand.


----



|void| **set_id**\ (\ id\: [int](class_int.md), path\: [String](class_string.md)\ ) `🔗`

Updates the resource path of an existing UID.

Fails with an error if the UID does not exist, so be sure to check `has_id()` beforehand, or use `add_id()` instead.


----




Extracts the UID value from the given `uid://` string.


----




Converts the provided `uid` to a path. Prints an error if the UID is invalid.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [int](class_int.md) · [String](class_string.md) · [bool](class_bool.md)

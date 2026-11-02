---
title: "Godot 4.7 - RegExMatch"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_regexmatch.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_regexmatch.rst) · [Unmodified local source](../../Source%20Files/classes/class_regexmatch.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RegExMatch


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Contains the results of a [RegEx](class_regex.md) search.



## Description


Contains the results of a single [RegEx](class_regex.md) match returned by [RegEx.search()](class_regex.md) and [RegEx.search_all()](class_regex.md). It can be used to find the position and range of the match and its capturing groups, and it can extract its substring for you.



## Properties




```text
+---------------------------------------------------+---------------------------------------------------+-------------------------+
| :ref:`Dictionary<class_Dictionary>`               | :ref:`names<class_RegExMatch_property_names>`     | ``{}``                  |
+---------------------------------------------------+---------------------------------------------------+-------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`strings<class_RegExMatch_property_strings>` | ``PackedStringArray()`` |
+---------------------------------------------------+---------------------------------------------------+-------------------------+
| :ref:`String<class_String>`                       | :ref:`subject<class_RegExMatch_property_subject>` | ``""``                  |
+---------------------------------------------------+---------------------------------------------------+-------------------------+
```




## Methods




```text
+-----------------------------+---------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_end<class_RegExMatch_method_get_end>`\ (\ name\: :ref:`Variant<class_Variant>` = 0\ ) |const|       |
+-----------------------------+---------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_group_count<class_RegExMatch_method_get_group_count>`\ (\ ) |const|                                 |
+-----------------------------+---------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`       | :ref:`get_start<class_RegExMatch_method_get_start>`\ (\ name\: :ref:`Variant<class_Variant>` = 0\ ) |const|   |
+-----------------------------+---------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_string<class_RegExMatch_method_get_string>`\ (\ name\: :ref:`Variant<class_Variant>` = 0\ ) |const| |
+-----------------------------+---------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- [Dictionary](class_dictionary.md) **get_names**\ (\ )

A dictionary of named groups and its corresponding group number. Only groups that were matched are included. If multiple groups have the same name, that name would refer to the first matching one.


----





- [PackedStringArray](class_packedstringarray.md) **get_strings**\ (\ )

An [Array](class_array.md) of the match and its capturing groups.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedStringArray](class_packedstringarray.md) for more details.


----





- [String](class_string.md) **get_subject**\ (\ )

The source string used with the search pattern to find this matching result.


----



## Method Descriptions





Returns the end position of the match within the source string. The end position of capturing groups can be retrieved by providing its group number as an integer or its string name (if it's a named group). The default value of 0 refers to the whole pattern.

Returns -1 if the group did not match or doesn't exist.


----




Returns the number of capturing groups.


----




Returns the starting position of the match within the source string. The starting position of capturing groups can be retrieved by providing its group number as an integer or its string name (if it's a named group). The default value of 0 refers to the whole pattern.

Returns -1 if the group did not match or doesn't exist.


----




Returns the substring of the match from the source string. Capturing groups can be retrieved by providing its group number as an integer or its string name (if it's a named group). The default value of 0 refers to the whole pattern.

Returns an empty string if the group did not match or doesn't exist.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RegEx](class_regex.md) · [Dictionary](class_dictionary.md) · [PackedStringArray](class_packedstringarray.md) · [String](class_string.md) · [int](class_int.md) · [Variant](class_variant.md) · [Array](class_array.md)

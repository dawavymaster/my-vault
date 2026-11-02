---
title: "Godot 4.7 - MissingNode"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_missingnode.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_missingnode.rst) · [Unmodified local source](../../Source%20Files/classes/class_missingnode.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MissingNode


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

An internal editor class intended for keeping the data of unrecognized nodes.



## Description


This is an internal editor class intended for keeping data of nodes of unknown type (most likely this type was supplied by an extension that is no longer loaded). It can't be manually instantiated or placed in a scene.

**Warning:** Ignore missing nodes unless you know what you are doing. Existing properties on a missing node can be freely modified in code, regardless of the type they are intended to be.



## Properties




```text
+-----------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`original_class<class_MissingNode_property_original_class>`             |
+-----------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`original_scene<class_MissingNode_property_original_scene>`             |
+-----------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`recording_properties<class_MissingNode_property_recording_properties>` |
+-----------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`     | :ref:`recording_signals<class_MissingNode_property_recording_signals>`       |
+-----------------------------+------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_original_class**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_original_class**\ (\ )

The name of the class this node was supposed to be (see [Object.get_class()](class_object.md)).


----





- |void| **set_original_scene**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_original_scene**\ (\ )

Returns the path of the scene this node was instance of originally.


----





- |void| **set_recording_properties**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_recording_properties**\ (\ )

If `true`, allows new properties to be set along with existing ones. If `false`, only existing properties' values can be set, and new properties cannot be added.


----





- |void| **set_recording_signals**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_recording_signals**\ (\ )

If `true`, allows new signals to be connected to along with existing ones. If `false`, only existing signals can be connected to, and new signals cannot be added.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [String](class_string.md) · [bool](class_bool.md)

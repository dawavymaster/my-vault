---
title: "Godot 4.7 - OpenXRActionSet"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxractionset.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxractionset.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxractionset.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRActionSet


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Collection of [OpenXRAction](class_openxraction.md) resources that make up an action set.



## Description


Action sets in OpenXR define a collection of actions that can be activated in unison. This allows games to easily change between different states that require different inputs or need to reinterpret inputs. For instance we could have an action set that is active when a menu is open, an action set that is active when the player is freely walking around and an action set that is active when the player is controlling a vehicle.

Action sets can contain the same action with the same name, if such action sets are active at the same time the action set with the highest priority defines which binding is active.



## Properties




```text
+-----------------------------+----------------------------------------------------------------------+--------+
| :ref:`Array<class_Array>`   | :ref:`actions<class_OpenXRActionSet_property_actions>`               | ``[]`` |
+-----------------------------+----------------------------------------------------------------------+--------+
| :ref:`String<class_String>` | :ref:`localized_name<class_OpenXRActionSet_property_localized_name>` | ``""`` |
+-----------------------------+----------------------------------------------------------------------+--------+
| :ref:`int<class_int>`       | :ref:`priority<class_OpenXRActionSet_property_priority>`             | ``0``  |
+-----------------------------+----------------------------------------------------------------------+--------+
```




## Methods




```text
+-----------------------+--------------------------------------------------------------------------------------------------------------------------+
| |void|                | :ref:`add_action<class_OpenXRActionSet_method_add_action>`\ (\ action\: :ref:`OpenXRAction<class_OpenXRAction>`\ )       |
+-----------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>` | :ref:`get_action_count<class_OpenXRActionSet_method_get_action_count>`\ (\ ) |const|                                     |
+-----------------------+--------------------------------------------------------------------------------------------------------------------------+
| |void|                | :ref:`remove_action<class_OpenXRActionSet_method_remove_action>`\ (\ action\: :ref:`OpenXRAction<class_OpenXRAction>`\ ) |
+-----------------------+--------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_actions**\ (\ value\: [Array](class_array.md)\ )
- [Array](class_array.md) **get_actions**\ (\ )

Collection of actions for this action set.


----





- |void| **set_localized_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_localized_name**\ (\ )

The localized name of this action set.


----





- |void| **set_priority**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_priority**\ (\ )

The priority for this action set.


----



## Method Descriptions




|void| **add_action**\ (\ action\: [OpenXRAction](class_openxraction.md)\ ) `🔗`

Add an action to this action set.


----




Retrieve the number of actions in our action set.


----



|void| **remove_action**\ (\ action\: [OpenXRAction](class_openxraction.md)\ ) `🔗`

Remove an action from this action set.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [OpenXRAction](class_openxraction.md) · [Array](class_array.md) · [String](class_string.md) · [int](class_int.md)

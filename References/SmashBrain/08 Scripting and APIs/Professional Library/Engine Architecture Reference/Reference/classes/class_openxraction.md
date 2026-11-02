---
title: "Godot 4.7 - OpenXRAction"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxraction.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxraction.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxraction.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRAction


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An OpenXR action.



## Description


This resource defines an OpenXR action. Actions can be used both for inputs (buttons, joysticks, triggers, etc.) and outputs (haptics).

OpenXR performs automatic conversion between action type and input type whenever possible. An analog trigger bound to a boolean action will thus return `false` if the trigger is depressed and `true` if pressed fully.

Actions are not directly bound to specific devices, instead OpenXR recognizes a limited number of top level paths that identify devices by usage. We can restrict which devices an action can be bound to by these top level paths. For instance an action that should only be used for hand held controllers can have the top level paths "/user/hand/left" and "/user/hand/right" associated with them. See the [reserved path section in the OpenXR specification](https://www.khronos.org/registry/OpenXR/specs/1.0/html/xrspec.html#semantic-path-reserved) for more info on the top level paths.

Note that the name of the resource is used to register the action with.



## Properties




```text
+---------------------------------------------------+-------------------------------------------------------------------+-------------------------+
| :ref:`ActionType<enum_OpenXRAction_ActionType>`   | :ref:`action_type<class_OpenXRAction_property_action_type>`       | ``1``                   |
+---------------------------------------------------+-------------------------------------------------------------------+-------------------------+
| :ref:`String<class_String>`                       | :ref:`localized_name<class_OpenXRAction_property_localized_name>` | ``""``                  |
+---------------------------------------------------+-------------------------------------------------------------------+-------------------------+
| :ref:`PackedStringArray<class_PackedStringArray>` | :ref:`toplevel_paths<class_OpenXRAction_property_toplevel_paths>` | ``PackedStringArray()`` |
+---------------------------------------------------+-------------------------------------------------------------------+-------------------------+
```



----



## Enumerations




enum **ActionType**: `🔗`




This action provides a boolean value.




This action provides a float value between `0.0` and `1.0` for any analog input such as triggers.




This action provides a [Vector2](class_vector2.md) value and can be bound to embedded trackpads and joysticks.





	There is currently no description for this enum. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!




----



## Property Descriptions






- |void| **set_action_type**\ (\ value\: `ActionType`\ )
- `ActionType` **get_action_type**\ (\ )

The type of action.


----





- |void| **set_localized_name**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_localized_name**\ (\ )

The localized description of this action.


----





- |void| **set_toplevel_paths**\ (\ value\: [PackedStringArray](class_packedstringarray.md)\ )
- [PackedStringArray](class_packedstringarray.md) **get_toplevel_paths**\ (\ )

A collections of toplevel paths to which this action can be bound.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedStringArray](class_packedstringarray.md) for more details.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [String](class_string.md) · [PackedStringArray](class_packedstringarray.md) · [Vector2](class_vector2.md)

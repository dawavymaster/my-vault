---
title: "Godot 4.7 - InputEventAction"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputeventaction.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputeventaction.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputeventaction.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputEventAction


**Inherits:** [InputEvent](class_inputevent.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

An input event type for actions.



## Description


Contains a generic action which can be targeted from several types of inputs. Actions and their events can be set in the **Input Map** tab in **Project > Project Settings**, or with the [InputMap](class_inputmap.md) class.

**Note:** Unlike the other [InputEvent](class_inputevent.md) subclasses which map to unique physical events, this virtual one is not emitted by the engine. This class is useful to emit actions manually with [Input.parse_input_event()](class_input.md), which are then received in [Node._input()](class_node.md). To check if a physical event matches an action from the Input Map, use [InputEvent.is_action()](class_inputevent.md) and [InputEvent.is_action_pressed()](class_inputevent.md).



## Tutorials


- `Using InputEvent: Actions <../tutorials/inputs/inputevent.html#actions>`__

- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)

- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)



## Properties




```text
+-------------------------------------+-----------------------------------------------------------------+-----------+
| :ref:`StringName<class_StringName>` | :ref:`action<class_InputEventAction_property_action>`           | ``&""``   |
+-------------------------------------+-----------------------------------------------------------------+-----------+
| :ref:`int<class_int>`               | :ref:`event_index<class_InputEventAction_property_event_index>` | ``-1``    |
+-------------------------------------+-----------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`pressed<class_InputEventAction_property_pressed>`         | ``false`` |
+-------------------------------------+-----------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`strength<class_InputEventAction_property_strength>`       | ``1.0``   |
+-------------------------------------+-----------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_action**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_action**\ (\ )

The action's name. This is usually the name of an existing action in the [InputMap](class_inputmap.md) which you want this custom event to match.


----





- |void| **set_event_index**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_event_index**\ (\ )

The real event index in action this event corresponds to (from events defined for this action in the [InputMap](class_inputmap.md)). If `-1`, a unique ID will be used and actions pressed with this ID will need to be released with another **InputEventAction**.


----





- |void| **set_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_pressed**\ (\ )

If `true`, the action's state is pressed. If `false`, the action's state is released.


----





- |void| **set_strength**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_strength**\ (\ )

The action's strength between 0 and 1. This value is considered as equal to 0 if pressed is `false`. The event strength allows faking analog joypad motion events, by specifying how strongly the joypad axis is bent or pressed.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [InputEvent](class_inputevent.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [InputMap](class_inputmap.md) · [Input](class_input.md) · [Node](class_node.md) · [StringName](class_stringname.md) · [int](class_int.md) · [bool](class_bool.md) · [float](class_float.md)

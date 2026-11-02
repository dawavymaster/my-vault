---
title: "Godot 4.7 - InputEvent"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputevent.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputevent.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputevent.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputEvent


**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [InputEventAction](class_inputeventaction.md), [InputEventFromWindow](https://docs.godotengine.org/en/4.7/classes/class_inputeventfromwindow.html), [InputEventJoypadButton](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadbutton.html), [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html), [InputEventMIDI](class_inputeventmidi.md), [InputEventShortcut](https://docs.godotengine.org/en/4.7/classes/class_inputeventshortcut.html)

Abstract base class for input events.



## Description


Abstract base class of all types of input events. See [Node._input()](class_node.md).



## Tutorials


- [Using InputEvent](../tutorials/inputs/inputevent.md)

- [Viewport and canvas transforms](../tutorials/2d/2d_transforms.md)

- [2D Dodge The Creeps Demo](https://godotengine.org/asset-library/asset/2712)

- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)



## Properties




```text
+-----------------------+-------------------------------------------------+-------+
| :ref:`int<class_int>` | :ref:`device<class_InputEvent_property_device>` | ``0`` |
+-----------------------+-------------------------------------------------+-------+
```




## Methods




```text
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`accumulate<class_InputEvent_method_accumulate>`\ (\ with_event\: :ref:`InputEvent<class_InputEvent>`\ )                                                                                                                |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`         | :ref:`as_text<class_InputEvent_method_as_text>`\ (\ ) |const|                                                                                                                                                                |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`float<class_float>`           | :ref:`get_action_strength<class_InputEvent_method_get_action_strength>`\ (\ action\: :ref:`StringName<class_StringName>`, exact_match\: :ref:`bool<class_bool>` = false\ ) |const|                                           |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_action<class_InputEvent_method_is_action>`\ (\ action\: :ref:`StringName<class_StringName>`, exact_match\: :ref:`bool<class_bool>` = false\ ) |const|                                                               |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_action_pressed<class_InputEvent_method_is_action_pressed>`\ (\ action\: :ref:`StringName<class_StringName>`, allow_echo\: :ref:`bool<class_bool>` = false, exact_match\: :ref:`bool<class_bool>` = false\ ) |const| |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_action_released<class_InputEvent_method_is_action_released>`\ (\ action\: :ref:`StringName<class_StringName>`, exact_match\: :ref:`bool<class_bool>` = false\ ) |const|                                             |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_action_type<class_InputEvent_method_is_action_type>`\ (\ ) |const|                                                                                                                                                  |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_canceled<class_InputEvent_method_is_canceled>`\ (\ ) |const|                                                                                                                                                        |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_echo<class_InputEvent_method_is_echo>`\ (\ ) |const|                                                                                                                                                                |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_match<class_InputEvent_method_is_match>`\ (\ event\: :ref:`InputEvent<class_InputEvent>`, exact_match\: :ref:`bool<class_bool>` = true\ ) |const|                                                                   |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_pressed<class_InputEvent_method_is_pressed>`\ (\ ) |const|                                                                                                                                                          |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_released<class_InputEvent_method_is_released>`\ (\ ) |const|                                                                                                                                                        |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`InputEvent<class_InputEvent>` | :ref:`xformed_by<class_InputEvent_method_xformed_by>`\ (\ xform\: :ref:`Transform2D<class_Transform2D>`, local_ofs\: :ref:`Vector2<class_Vector2>` = Vector2(0, 0)\ ) |const|                                                |
+-------------------------------------+------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Constants




**DEVICE_ID_EMULATION** = `-1` `🔗`

Device ID used for emulated mouse input from a touchscreen, or for emulated touch input from a mouse. This can be used to distinguish emulated mouse input from physical mouse input, or emulated touch input from physical touch input.



**DEVICE_ID_KEYBOARD** = `16` `🔗`

Device ID used for input from a keyboard. This can be used to distinguish keyboard input events from joypad input events.



**DEVICE_ID_MOUSE** = `32` `🔗`

Device ID used for input from a mouse. This can be used to distinguish mouse input events from joypad input events.


----



## Property Descriptions






- |void| **set_device**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_device**\ (\ )

The event's device ID.

**Note:** `device` can be negative for special use cases that don't refer to devices physically present on the system. See `DEVICE_ID_EMULATION`.


----



## Method Descriptions





Returns `true` if the given input event and this input event can be added together (only for events of type [InputEventMouseMotion](class_inputeventmousemotion.md)).

The given input event's position, global position and speed will be copied. The resulting `relative` is a sum of both events. Both events' modifiers have to be identical.


----




Returns a [String](class_string.md) representation of the event.


----




Returns a value between 0.0 and 1.0 depending on the given actions' state. Useful for getting the value of events of type [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html).

If `exact_match` is `false`, it ignores additional input modifiers for [InputEventKey](class_inputeventkey.md) and [InputEventMouseButton](class_inputeventmousebutton.md) events, and the direction for [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html) events.


----




Returns `true` if this input event matches a pre-defined action of any type.

If `exact_match` is `false`, it ignores additional input modifiers for [InputEventKey](class_inputeventkey.md) and [InputEventMouseButton](class_inputeventmousebutton.md) events, and the direction for [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html) events.


----




Returns `true` if the given action matches this event and is being pressed (and is not an echo event for [InputEventKey](class_inputeventkey.md) events, unless `allow_echo` is `true`). Not relevant for events of type [InputEventMouseMotion](class_inputeventmousemotion.md) or [InputEventScreenDrag](class_inputeventscreendrag.md).

If `exact_match` is `false`, it ignores additional input modifiers for [InputEventKey](class_inputeventkey.md) and [InputEventMouseButton](class_inputeventmousebutton.md) events, and the direction for [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html) events.

**Note:** Due to keyboard ghosting, `is_action_pressed()` may return `false` even if one of the action's keys is pressed. See `Input examples <../tutorials/inputs/input_examples.html#keyboard-events>`__ in the documentation for more information.


----




Returns `true` if the given action matches this event and is released (i.e. not pressed). Not relevant for events of type [InputEventMouseMotion](class_inputeventmousemotion.md) or [InputEventScreenDrag](class_inputeventscreendrag.md).

If `exact_match` is `false`, it ignores additional input modifiers for [InputEventKey](class_inputeventkey.md) and [InputEventMouseButton](class_inputeventmousebutton.md) events, and the direction for [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html) events.


----




Returns `true` if this input event's type is one that can be assigned to an input action: [InputEventKey](class_inputeventkey.md), [InputEventMouseButton](class_inputeventmousebutton.md), [InputEventJoypadButton](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadbutton.html), [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html), [InputEventAction](class_inputeventaction.md). Returns `false` for all other input event types.


----




Returns `true` if this input event has been canceled.


----




Returns `true` if this input event is an echo event (only for events of type [InputEventKey](class_inputeventkey.md)). An echo event is a repeated key event sent when the user is holding down the key. Any other event type returns `false`.

**Note:** The rate at which echo events are sent is typically around 20 events per second (after holding down the key for roughly half a second). However, the key repeat delay/speed can be changed by the user or disabled entirely in the operating system settings. To ensure your project works correctly on all configurations, do not assume the user has a specific key repeat configuration in your project's behavior.


----




Returns `true` if the specified `event` matches this event. Only valid for action events, which include key ([InputEventKey](class_inputeventkey.md)), button ([InputEventMouseButton](class_inputeventmousebutton.md) or [InputEventJoypadButton](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadbutton.html)), axis [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html), and action ([InputEventAction](class_inputeventaction.md)) events.

If `exact_match` is `false`, the check ignores additional input modifiers for [InputEventKey](class_inputeventkey.md) and [InputEventMouseButton](class_inputeventmousebutton.md) events, and the direction for [InputEventJoypadMotion](https://docs.godotengine.org/en/4.7/classes/class_inputeventjoypadmotion.html) events.

**Note:** This method only considers the event configuration (such as the keyboard key or the joypad axis), not state information like `is_pressed()`, `is_released()`, `is_echo()`, or `is_canceled()`.


----




Returns `true` if this input event is pressed. Not relevant for events of type [InputEventMouseMotion](class_inputeventmousemotion.md) or [InputEventScreenDrag](class_inputeventscreendrag.md).

**Note:** Due to keyboard ghosting, `is_pressed()` may return `false` even if one of the action's keys is pressed. See `Input examples <../tutorials/inputs/input_examples.html#keyboard-events>`__ in the documentation for more information.


----




Returns `true` if this input event is released. Not relevant for events of type [InputEventMouseMotion](class_inputeventmousemotion.md) or [InputEventScreenDrag](class_inputeventscreendrag.md).


----




Returns a copy of the given input event which has been offset by `local_ofs` and transformed by `xform`. Relevant for events of type [InputEventMouseButton](class_inputeventmousebutton.md), [InputEventMouseMotion](class_inputeventmousemotion.md), [InputEventScreenTouch](https://docs.godotengine.org/en/4.7/classes/class_inputeventscreentouch.html), [InputEventScreenDrag](class_inputeventscreendrag.md), [InputEventMagnifyGesture](https://docs.godotengine.org/en/4.7/classes/class_inputeventmagnifygesture.html) and [InputEventPanGesture](https://docs.godotengine.org/en/4.7/classes/class_inputeventpangesture.html).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [InputEventAction](class_inputeventaction.md) · [InputEventMIDI](class_inputeventmidi.md) · [Node](class_node.md) · [int](class_int.md) · [bool](class_bool.md) · [String](class_string.md) · [float](class_float.md) · [StringName](class_stringname.md) · [Transform2D](class_transform2d.md) · [Vector2](class_vector2.md) · [InputEventMouseMotion](class_inputeventmousemotion.md) · [InputEventKey](class_inputeventkey.md) · [InputEventMouseButton](class_inputeventmousebutton.md) · [InputEventScreenDrag](class_inputeventscreendrag.md) · [Using InputEvent](../tutorials/inputs/inputevent.md) · [Viewport and canvas transforms](../tutorials/2d/2d_transforms.md)

---
title: "Godot 4.7 - InputEventWithModifiers"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputeventwithmodifiers.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputeventwithmodifiers.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputeventwithmodifiers.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputEventWithModifiers


**Inherits:** [InputEventFromWindow](https://docs.godotengine.org/en/4.7/classes/class_inputeventfromwindow.html) **<** [InputEvent](class_inputevent.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [InputEventGesture](https://docs.godotengine.org/en/4.7/classes/class_inputeventgesture.html), [InputEventKey](class_inputeventkey.md), [InputEventMouse](https://docs.godotengine.org/en/4.7/classes/class_inputeventmouse.html)

Abstract base class for input events affected by modifier keys like `Shift` and `Alt`.



## Description


Stores information about mouse, keyboard, and touch gesture input events. This includes information about which modifier keys are pressed, such as `Shift` or `Alt`. See [Node._input()](class_node.md).

**Note:** Modifier keys are considered modifiers only when used in combination with another key. As a result, their corresponding member variables, such as `ctrl_pressed`, will return `false` if the key is pressed on its own.



## Tutorials


- [Using InputEvent](../tutorials/inputs/inputevent.md)



## Properties




```text
+-------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`alt_pressed<class_InputEventWithModifiers_property_alt_pressed>`                                   | ``false``                                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`command_or_control_autoremap<class_InputEventWithModifiers_property_command_or_control_autoremap>` | ``false``                                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`ctrl_pressed<class_InputEventWithModifiers_property_ctrl_pressed>`                                 | ``false``                                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
| :ref:`int<class_int>`   | device                                                                                                   | ``16`` (overrides :ref:`InputEvent<class_InputEvent_property_device>`) |
+-------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`meta_pressed<class_InputEventWithModifiers_property_meta_pressed>`                                 | ``false``                                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`shift_pressed<class_InputEventWithModifiers_property_shift_pressed>`                               | ``false``                                                              |
+-------------------------+----------------------------------------------------------------------------------------------------------+------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+
| |bitfield|\[:ref:`KeyModifierMask<enum_@GlobalScope_KeyModifierMask>`\] | :ref:`get_modifiers_mask<class_InputEventWithModifiers_method_get_modifiers_mask>`\ (\ ) |const|                       |
+-------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                 | :ref:`is_command_or_control_pressed<class_InputEventWithModifiers_method_is_command_or_control_pressed>`\ (\ ) |const| |
+-------------------------------------------------------------------------+------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_alt_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_alt_pressed**\ (\ )

State of the `Alt` modifier.


----





- |void| **set_command_or_control_autoremap**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_command_or_control_autoremap**\ (\ )

Automatically use `Meta` (`Cmd`) on macOS and `Ctrl` on other platforms. If `true`, `ctrl_pressed` and `meta_pressed` cannot be set.


----





- |void| **set_ctrl_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_ctrl_pressed**\ (\ )

State of the `Ctrl` modifier.


----





- |void| **set_meta_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_meta_pressed**\ (\ )

State of the `Meta` modifier. On Windows and Linux, this represents the Windows key (sometimes called "meta" or "super" on Linux). On macOS, this represents the Command key.


----





- |void| **set_shift_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_shift_pressed**\ (\ )

State of the `Shift` modifier.


----



## Method Descriptions




|bitfield|\[[KeyModifierMask](class_@globalscope.md)\] **get_modifiers_mask**\ (\ ) |const| `🔗`

Returns the keycode combination of modifier keys.


----




On macOS, returns `true` if `Meta` (`Cmd`) is pressed.

On other platforms, returns `true` if `Ctrl` is pressed.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [InputEvent](class_inputevent.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [InputEventKey](class_inputeventkey.md) · [Node](class_node.md) · [bool](class_bool.md) · [int](class_int.md) · [@GlobalScope](class_@globalscope.md) · [Using InputEvent](../tutorials/inputs/inputevent.md)

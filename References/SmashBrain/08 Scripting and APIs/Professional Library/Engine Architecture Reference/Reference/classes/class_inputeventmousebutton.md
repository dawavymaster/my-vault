---
title: "Godot 4.7 - InputEventMouseButton"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputeventmousebutton.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputeventmousebutton.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputeventmousebutton.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputEventMouseButton


**Inherits:** [InputEventMouse](https://docs.godotengine.org/en/4.7/classes/class_inputeventmouse.html) **<** [InputEventWithModifiers](class_inputeventwithmodifiers.md) **<** [InputEventFromWindow](https://docs.godotengine.org/en/4.7/classes/class_inputeventfromwindow.html) **<** [InputEvent](class_inputevent.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a mouse button being pressed or released.



## Description


Stores information about mouse click events. See [Node._input()](class_node.md).

**Note:** On Wear OS devices, rotary input is mapped to [@GlobalScope.MOUSE_BUTTON_WHEEL_UP](class_@globalscope.md) and [@GlobalScope.MOUSE_BUTTON_WHEEL_DOWN](class_@globalscope.md). This can be changed to [@GlobalScope.MOUSE_BUTTON_WHEEL_LEFT](class_@globalscope.md) and [@GlobalScope.MOUSE_BUTTON_WHEEL_RIGHT](class_@globalscope.md) with the [ProjectSettings.input_devices/pointing/android/rotary_input_scroll_axis](class_projectsettings.md) setting.



## Tutorials


- [Using InputEvent](../tutorials/inputs/inputevent.md)

- [Mouse and input coordinates](../tutorials/inputs/mouse_and_input_coordinates.md)



## Properties




```text
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`MouseButton<enum_@GlobalScope_MouseButton>` | :ref:`button_index<class_InputEventMouseButton_property_button_index>` | ``0``     |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`canceled<class_InputEventMouseButton_property_canceled>`         | ``false`` |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`double_click<class_InputEventMouseButton_property_double_click>` | ``false`` |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                         | :ref:`factor<class_InputEventMouseButton_property_factor>`             | ``1.0``   |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                           | :ref:`pressed<class_InputEventMouseButton_property_pressed>`           | ``false`` |
+---------------------------------------------------+------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_button_index**\ (\ value\: [MouseButton](class_@globalscope.md)\ )
- [MouseButton](class_@globalscope.md) **get_button_index**\ (\ )

The mouse button identifier, one of the [MouseButton](class_@globalscope.md) button or button wheel constants.


----





- |void| **set_canceled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_canceled**\ (\ )

If `true`, the mouse button event has been canceled.


----





- |void| **set_double_click**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_double_click**\ (\ )

If `true`, the mouse button's state is a double-click.


----





- |void| **set_factor**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_factor**\ (\ )

The amount (or delta) of the event. When used for high-precision scroll events, this indicates the scroll amount (vertical or horizontal). This is only supported on some platforms; the reported sensitivity varies depending on the platform. May be `0` if not supported.


----





- |void| **set_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_pressed**\ (\ )

If `true`, the mouse button's state is pressed. If `false`, the mouse button's state is released.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [InputEventWithModifiers](class_inputeventwithmodifiers.md) · [InputEvent](class_inputevent.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Node](class_node.md) · [@GlobalScope](class_@globalscope.md) · [ProjectSettings](class_projectsettings.md) · [bool](class_bool.md) · [float](class_float.md) · [Using InputEvent](../tutorials/inputs/inputevent.md) · [Mouse and input coordinates](../tutorials/inputs/mouse_and_input_coordinates.md)

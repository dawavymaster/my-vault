---
title: "Godot 4.7 - VirtualJoystick"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_virtualjoystick.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_virtualjoystick.rst) · [Unmodified local source](../../Source%20Files/classes/class_virtualjoystick.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VirtualJoystick


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A virtual joystick control for touchscreen devices.



## Description


A customizable on-screen joystick control designed for touchscreen devices. It allows users to provide directional input by dragging a virtual tip within a defined circular area.

This control can simulate directional actions (see `action_up`, `action_down`, `action_left`, and `action_right`), which are triggered when the joystick is moved in the corresponding directions.



## Properties




```text
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`StringName<class_StringName>`                        | :ref:`action_down<class_VirtualJoystick_property_action_down>`                   | ``&"ui_down"``        |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`StringName<class_StringName>`                        | :ref:`action_left<class_VirtualJoystick_property_action_left>`                   | ``&"ui_left"``        |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`StringName<class_StringName>`                        | :ref:`action_right<class_VirtualJoystick_property_action_right>`                 | ``&"ui_right"``       |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`StringName<class_StringName>`                        | :ref:`action_up<class_VirtualJoystick_property_action_up>`                       | ``&"ui_up"``          |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                  | :ref:`clampzone_ratio<class_VirtualJoystick_property_clampzone_ratio>`           | ``1.0``               |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                  | :ref:`deadzone_ratio<class_VirtualJoystick_property_deadzone_ratio>`             | ``0.0``               |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`Vector2<class_Vector2>`                              | :ref:`initial_offset_ratio<class_VirtualJoystick_property_initial_offset_ratio>` | ``Vector2(0.5, 0.5)`` |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`JoystickMode<enum_VirtualJoystick_JoystickMode>`     | :ref:`joystick_mode<class_VirtualJoystick_property_joystick_mode>`               | ``0``                 |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                  | :ref:`joystick_size<class_VirtualJoystick_property_joystick_size>`               | ``100.0``             |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                                  | :ref:`tip_size<class_VirtualJoystick_property_tip_size>`                         | ``50.0``              |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
| :ref:`VisibilityMode<enum_VirtualJoystick_VisibilityMode>` | :ref:`visibility_mode<class_VirtualJoystick_property_visibility_mode>`           | ``0``                 |
+------------------------------------------------------------+----------------------------------------------------------------------------------+-----------------------+
```




## Theme Properties




```text
+---------------------------------+-----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`normal_joystick<class_VirtualJoystick_theme_style_normal_joystick>`   |
+---------------------------------+-----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`normal_tip<class_VirtualJoystick_theme_style_normal_tip>`             |
+---------------------------------+-----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`pressed_joystick<class_VirtualJoystick_theme_style_pressed_joystick>` |
+---------------------------------+-----------------------------------------------------------------------------+
| :ref:`StyleBox<class_StyleBox>` | :ref:`pressed_tip<class_VirtualJoystick_theme_style_pressed_tip>`           |
+---------------------------------+-----------------------------------------------------------------------------+
```



----



## Signals




**flick_canceled**\ (\ ) `🔗`

Emitted when the tip enters the deadzone after being outside of it.


----



**flicked**\ (\ input_vector\: [Vector2](class_vector2.md)\ ) `🔗`

Emitted when the tip moved outside the deadzone and the joystick is released. The `input_vector` contains the last input direction and strength before release. Its length is between `0.0` and `1.0`.


----



**pressed**\ (\ ) `🔗`

Emitted when the joystick is pressed.


----



**released**\ (\ input_vector\: [Vector2](class_vector2.md)\ ) `🔗`

Emitted when the joystick is released. The `input_vector` is the final input direction and strength, with a length between `0.0` and `1.0`.


----



**tapped**\ (\ ) `🔗`

Emitted when the joystick is released without moving the tip.


----



## Enumerations




enum **JoystickMode**: `🔗`




The joystick doesn't move.




The joystick is moved to the initial touch position as long as it's within the joystick's bounds. It moves back to its original position when released.




The joystick is moved to the initial touch position as long as it's within the joystick's bounds. It will follow the touch input if it goes outside the joystick's range. It moves back to its original position when released.


----



enum **VisibilityMode**: `🔗`




The joystick is always visible.




The joystick is only visible when being touched.


----



## Property Descriptions






- |void| **set_action_down**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_action_down**\ (\ )

The action to trigger when the joystick is moved down.


----





- |void| **set_action_left**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_action_left**\ (\ )

The action to trigger when the joystick is moved left.


----





- |void| **set_action_right**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_action_right**\ (\ )

The action to trigger when the joystick is moved right.


----





- |void| **set_action_up**\ (\ value\: [StringName](class_stringname.md)\ )
- [StringName](class_stringname.md) **get_action_up**\ (\ )

The action to trigger when the joystick is moved up.


----





- |void| **set_clampzone_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_clampzone_ratio**\ (\ )

The multiplier applied to the joystick's radius that defines the clamp zone.

This zone limits how far the joystick tip can move from its center before being clamped.

A value of `1.0` means the tip can move up to the edge of the joystick's visual size.

In `JOYSTICK_FOLLOWING` mode, this radius also determines how far the finger can move before the joystick base starts following the touch input.


----





- |void| **set_deadzone_ratio**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_deadzone_ratio**\ (\ )

The ratio of the joystick size that defines the joystick deadzone. The joystick tip must move beyond this ratio before being considered active.

This deadzone is applied before triggering input actions and affects the joystick's input vector and all related signals.

Note that input actions may also define their own deadzones in the InputMap. If both are set, the joystick deadzone is applied first, followed by the action's deadzone.

By default, this value is `0.0`, meaning the joystick does not apply its own deadzone and relies entirely on the InputMap action deadzones.


----





- |void| **set_initial_offset_ratio**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_initial_offset_ratio**\ (\ )

The initial position of the joystick as a ratio of the control's size. `(0, 0)` is top-left and `(1, 1)` is bottom-right.


----





- |void| **set_joystick_mode**\ (\ value\: `JoystickMode`\ )
- `JoystickMode` **get_joystick_mode**\ (\ )

The joystick mode to use.


----





- |void| **set_joystick_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_joystick_size**\ (\ )

The size of the joystick in pixels.


----





- |void| **set_tip_size**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_tip_size**\ (\ )

The size of the joystick tip in pixels.


----





- |void| **set_visibility_mode**\ (\ value\: `VisibilityMode`\ )
- `VisibilityMode` **get_visibility_mode**\ (\ )

The visibility mode to use.


----



## Theme Property Descriptions





Base joystick [StyleBox](class_stylebox.md).


----




Tip joystick [StyleBox](class_stylebox.md).


----




Base joystick [StyleBox](class_stylebox.md) when pressed.


----




Tip joystick [StyleBox](class_stylebox.md) when pressed.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [StringName](class_stringname.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [StyleBox](class_stylebox.md)

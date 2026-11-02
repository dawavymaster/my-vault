---
title: "Godot 4.7 - EditorSpinSlider"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorspinslider.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorspinslider.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorspinslider.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorSpinSlider


**Inherits:** [Range](class_range.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Godot editor's control for editing numeric values.



## Description


This [Control](class_control.md) node is used in the editor's Inspector dock to allow editing of numeric values. Can be used with [EditorInspectorPlugin](class_editorinspectorplugin.md) to recreate the same behavior.

If the [Range.step](class_range.md) value is `1`, the **EditorSpinSlider** will display up/down arrows, similar to [SpinBox](class_spinbox.md). If the [Range.step](class_range.md) value is not `1`, a slider will be displayed instead.



## Properties




```text
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`ControlState<enum_EditorSpinSlider_ControlState>` | :ref:`control_state<class_EditorSpinSlider_property_control_state>`           | ``0``                                                                        |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`deferred_drag_mode<class_EditorSpinSlider_property_deferred_drag_mode>` | ``false``                                                                    |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`editing_integer<class_EditorSpinSlider_property_editing_integer>`       | ``false``                                                                    |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`flat<class_EditorSpinSlider_property_flat>`                             | ``false``                                                                    |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`                | focus_mode                                                                    | ``2`` (overrides :ref:`Control<class_Control_property_focus_mode>`)          |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`hide_slider<class_EditorSpinSlider_property_hide_slider>`               | ``false``                                                                    |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                             | :ref:`label<class_EditorSpinSlider_property_label>`                           | ``""``                                                                       |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                 | :ref:`read_only<class_EditorSpinSlider_property_read_only>`                   | ``false``                                                                    |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| |bitfield|\[:ref:`SizeFlags<enum_Control_SizeFlags>`\]  | size_flags_vertical                                                           | ``1`` (overrides :ref:`Control<class_Control_property_size_flags_vertical>`) |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`float<class_float>`                               | step                                                                          | ``1.0`` (overrides :ref:`Range<class_Range_property_step>`)                  |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
| :ref:`String<class_String>`                             | :ref:`suffix<class_EditorSpinSlider_property_suffix>`                         | ``""``                                                                       |
+---------------------------------------------------------+-------------------------------------------------------------------------------+------------------------------------------------------------------------------+
```




## Theme Properties




```text
+-----------------------------------+---------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`updown<class_EditorSpinSlider_theme_icon_updown>`                   |
+-----------------------------------+---------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`updown_disabled<class_EditorSpinSlider_theme_icon_updown_disabled>` |
+-----------------------------------+---------------------------------------------------------------------------+
```



----



## Signals




**grabbed**\ (\ ) `🔗`

Emitted when the spinner/slider is grabbed.


----



**ungrabbed**\ (\ ) `🔗`

Emitted when the spinner/slider is ungrabbed.


----



**updown_pressed**\ (\ ) `🔗`

Emitted when the updown button is pressed.


----



**value_focus_entered**\ (\ ) `🔗`

Emitted when the value form gains focus.


----



**value_focus_exited**\ (\ ) `🔗`

Emitted when the value form loses focus.


----



## Enumerations




enum **ControlState**: `🔗`




The type of control used will depend on the value of `editing_integer`. Up-down arrows if `true`, a slider if `false`.




A slider will always be used, even if `editing_integer` is enabled.




Neither the up-down arrows nor the slider will be shown.


----



## Property Descriptions






- |void| **set_control_state**\ (\ value\: `ControlState`\ )
- `ControlState` **get_control_state**\ (\ )

The state in which the control used to manipulate the value will be.


----





- |void| **set_deferred_drag_mode_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_deferred_drag_mode_enabled**\ (\ )

If `true`, changing via dragging is applied only at the end of the input (for example, when the user releases a mouse button).


----





- |void| **set_editing_integer**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editing_integer**\ (\ )

If `true`, the **EditorSpinSlider** is considered to be editing an integer value. If `false`, the **EditorSpinSlider** is considered to be editing a floating-point value. This is used to determine whether a slider should be drawn by default. The slider is only drawn for floats; integers use up-down arrows similar to [SpinBox](class_spinbox.md) instead, unless `control_state` is set to `CONTROL_STATE_PREFER_SLIDER`. It will also use [EditorSettings.interface/inspector/integer_drag_speed](class_editorsettings.md) instead of [EditorSettings.interface/inspector/float_drag_speed](class_editorsettings.md) if the slider is available.


----





- |void| **set_flat**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_flat**\ (\ )

If `true`, the slider will not draw background.


----





- |void| **set_hide_slider**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_hiding_slider**\ (\ )

**Deprecated:** Use `control_state` instead.

If `true`, the slider and up/down arrows are hidden.


----





- |void| **set_label**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_label**\ (\ )

The text that displays to the left of the value.


----





- |void| **set_read_only**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_read_only**\ (\ )

If `true`, the slider can't be interacted with.


----





- |void| **set_suffix**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_suffix**\ (\ )

The suffix to display after the value (in a faded color). This should generally be a plural word. You may have to use an abbreviation if the suffix is too long to be displayed.


----



## Theme Property Descriptions





Single texture representing both the up and down buttons.


----




Single texture representing both the up and down buttons, when the control is readonly or disabled.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [Range](class_range.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorInspectorPlugin](class_editorinspectorplugin.md) · [SpinBox](class_spinbox.md) · [bool](class_bool.md) · [String](class_string.md) · [float](class_float.md) · [Texture2D](class_texture2d.md) · [EditorSettings](class_editorsettings.md)

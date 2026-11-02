---
title: "Godot 4.7 - BaseButton"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_basebutton.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_basebutton.rst) · [Unmodified local source](../../Source%20Files/classes/class_basebutton.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# BaseButton


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [Button](class_button.md), [LinkButton](class_linkbutton.md), [TextureButton](class_texturebutton.md)

Abstract base class for GUI buttons.



## Description


**BaseButton** is an abstract base class for GUI buttons. It doesn't display anything by itself.



## Properties




```text
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`ActionMode<enum_BaseButton_ActionMode>`                           | :ref:`action_mode<class_BaseButton_property_action_mode>`                   | ``1``                                                               |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`ButtonGroup<class_ButtonGroup>`                                   | :ref:`button_group<class_BaseButton_property_button_group>`                 |                                                                     |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| |bitfield|\[:ref:`MouseButtonMask<enum_@GlobalScope_MouseButtonMask>`\] | :ref:`button_mask<class_BaseButton_property_button_mask>`                   | ``1``                                                               |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                 | :ref:`button_pressed<class_BaseButton_property_button_pressed>`             | ``false``                                                           |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                 | :ref:`disabled<class_BaseButton_property_disabled>`                         | ``false``                                                           |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>`                                | focus_mode                                                                  | ``2`` (overrides :ref:`Control<class_Control_property_focus_mode>`) |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                 | :ref:`keep_pressed_outside<class_BaseButton_property_keep_pressed_outside>` | ``false``                                                           |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`Shortcut<class_Shortcut>`                                         | :ref:`shortcut<class_BaseButton_property_shortcut>`                         |                                                                     |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                 | :ref:`shortcut_feedback<class_BaseButton_property_shortcut_feedback>`       | ``true``                                                            |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                 | :ref:`shortcut_in_tooltip<class_BaseButton_property_shortcut_in_tooltip>`   | ``true``                                                            |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                                 | :ref:`toggle_mode<class_BaseButton_property_toggle_mode>`                   | ``false``                                                           |
+-------------------------------------------------------------------------+-----------------------------------------------------------------------------+---------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`_pressed<class_BaseButton_private_method__pressed>`\ (\ ) |virtual|                                            |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`_toggled<class_BaseButton_private_method__toggled>`\ (\ toggled_on\: :ref:`bool<class_bool>`\ ) |virtual|      |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`DrawMode<enum_BaseButton_DrawMode>` | :ref:`get_draw_mode<class_BaseButton_method_get_draw_mode>`\ (\ ) |const|                                            |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                   | :ref:`is_hovered<class_BaseButton_method_is_hovered>`\ (\ ) |const|                                                  |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------+
| |void|                                    | :ref:`set_pressed_no_signal<class_BaseButton_method_set_pressed_no_signal>`\ (\ pressed\: :ref:`bool<class_bool>`\ ) |
+-------------------------------------------+----------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**button_down**\ (\ ) `🔗`

Emitted when the button starts being held down.


----



**button_up**\ (\ ) `🔗`

Emitted when the button stops being held down.


----



**pressed**\ (\ ) `🔗`

Emitted when the button is toggled or pressed. This is on `button_down` if `action_mode` is `ACTION_MODE_BUTTON_PRESS` and on `button_up` otherwise.

If you need to know the button's pressed state (and `toggle_mode` is active), use `toggled` instead.


----



**toggled**\ (\ toggled_on\: [bool](class_bool.md)\ ) `🔗`

Emitted when the button was just toggled between pressed and normal states (only if `toggle_mode` is active). The new state is contained in the `toggled_on` argument.


----



## Enumerations




enum **DrawMode**: `🔗`




The normal state (i.e. not pressed, not hovered, not toggled and enabled) of buttons.




The state of buttons are pressed.




The state of buttons are hovered.




The state of buttons are disabled.




The state of buttons are both hovered and pressed.


----



enum **ActionMode**: `🔗`




Require just a press to consider the button clicked.




Require a press and a subsequent release before considering the button clicked.


----



## Property Descriptions






- |void| **set_action_mode**\ (\ value\: `ActionMode`\ )
- `ActionMode` **get_action_mode**\ (\ )

Determines when the button is considered clicked.


----





- |void| **set_button_group**\ (\ value\: [ButtonGroup](https://docs.godotengine.org/en/4.7/classes/class_buttongroup.html)\ )
- [ButtonGroup](https://docs.godotengine.org/en/4.7/classes/class_buttongroup.html) **get_button_group**\ (\ )

The [ButtonGroup](https://docs.godotengine.org/en/4.7/classes/class_buttongroup.html) associated with the button. Not to be confused with node groups.

**Note:** The button will be configured as a radio button if a [ButtonGroup](https://docs.godotengine.org/en/4.7/classes/class_buttongroup.html) is assigned to it.


----



|bitfield|\[[MouseButtonMask](class_@globalscope.md)\] **button_mask** = `1` `🔗`


- |void| **set_button_mask**\ (\ value\: |bitfield|\[[MouseButtonMask](class_@globalscope.md)\]\ )
- |bitfield|\[[MouseButtonMask](class_@globalscope.md)\] **get_button_mask**\ (\ )

Binary mask to choose which mouse buttons this button will respond to.

To allow both left-click and right-click, use `MOUSE_BUTTON_MASK_LEFT | MOUSE_BUTTON_MASK_RIGHT`.


----





- |void| **set_pressed**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_pressed**\ (\ )

If `true`, the button's state is pressed. Means the button is pressed down or toggled (if `toggle_mode` is active). Only works if `toggle_mode` is `true`.

**Note:** Changing the value of `button_pressed` will result in `toggled` to be emitted. If you want to change the pressed state without emitting that signal, use `set_pressed_no_signal()`.


----





- |void| **set_disabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_disabled**\ (\ )

If `true`, the button is in disabled state and can't be clicked or toggled.

**Note:** If the button is disabled while held down, `button_up` will be emitted.


----





- |void| **set_keep_pressed_outside**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_keep_pressed_outside**\ (\ )

If `true`, the button stays pressed when moving the cursor outside the button while pressing it.

**Note:** This property only affects the button's visual appearance. Signals will be emitted at the same moment regardless of this property's value.


----





- |void| **set_shortcut**\ (\ value\: [Shortcut](class_shortcut.md)\ )
- [Shortcut](class_shortcut.md) **get_shortcut**\ (\ )



----





- |void| **set_shortcut_feedback**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_shortcut_feedback**\ (\ )

If `true`, the button will highlight for a short amount of time when its shortcut is activated. If `false` and `toggle_mode` is `false`, the shortcut will activate without any visual feedback.


----





- |void| **set_shortcut_in_tooltip**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_shortcut_in_tooltip_enabled**\ (\ )

If `true`, the button will add information about its shortcut in the tooltip. This includes the shortcut's events and its [Resource.resource_name](class_resource.md). If both events and name are empty, the shortcut will not be included.

**Note:** This property does nothing when the tooltip control is customized using [Control._make_custom_tooltip()](class_control.md).


----





- |void| **set_toggle_mode**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_toggle_mode**\ (\ )

If `true`, the button is in toggle mode. Makes the button flip state between pressed and unpressed each time its area is clicked.


----



## Method Descriptions




|void| **_pressed**\ (\ ) |virtual| `🔗`

Called when the button is pressed. If you need to know the button's pressed state (and `toggle_mode` is active), use `_toggled()` instead.


----



|void| **_toggled**\ (\ toggled_on\: [bool](class_bool.md)\ ) |virtual| `🔗`

Called when the button is toggled (only if `toggle_mode` is active).


----




Returns the visual state used to draw the button. This is useful mainly when implementing your own draw code by either overriding _draw() or connecting to "draw" signal. The visual state of the button is defined by the `DrawMode` enum.


----




Returns `true` if the mouse has entered the button and has not left it yet.


----



|void| **set_pressed_no_signal**\ (\ pressed\: [bool](class_bool.md)\ ) `🔗`

Changes the `button_pressed` state of the button, without emitting `toggled`. Use when you just want to change the state of the button without sending the pressed event (e.g. when initializing scene). Only works if `toggle_mode` is `true`.

**Note:** This method doesn't unpress other buttons in `button_group`.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Button](class_button.md) · [LinkButton](class_linkbutton.md) · [TextureButton](class_texturebutton.md) · [@GlobalScope](class_@globalscope.md) · [bool](class_bool.md) · [Shortcut](class_shortcut.md) · [Resource](class_resource.md)

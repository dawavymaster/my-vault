---
title: "Godot 4.7 - TouchScreenButton"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_touchscreenbutton.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_touchscreenbutton.rst) · [Unmodified local source](../../Source%20Files/classes/class_touchscreenbutton.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# TouchScreenButton


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Button for touch screen devices for gameplay use.



## Description


TouchScreenButton allows you to create on-screen buttons for touch devices. It's intended for gameplay use, such as a unit you have to touch to move. Unlike [Button](class_button.md), TouchScreenButton supports multitouch out of the box. Several TouchScreenButtons can be pressed at the same time with touch input.

This node inherits from [Node2D](class_node2d.md). Unlike with [Control](class_control.md) nodes, you cannot set anchors on it. If you want to create menus or user interfaces, you may want to use [Button](class_button.md) nodes instead. To make button nodes react to touch events, you can enable [ProjectSettings.input_devices/pointing/emulate_mouse_from_touch](class_projectsettings.md) in the Project Settings.

You can configure TouchScreenButton to be visible only on touch devices, helping you develop your game both for desktop and mobile devices.



## Properties




```text
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`String<class_String>`                                  | :ref:`action<class_TouchScreenButton_property_action>`                   | ``""``    |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`BitMap<class_BitMap>`                                  | :ref:`bitmask<class_TouchScreenButton_property_bitmask>`                 |           |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                      | :ref:`passby_press<class_TouchScreenButton_property_passby_press>`       | ``false`` |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`Shape2D<class_Shape2D>`                                | :ref:`shape<class_TouchScreenButton_property_shape>`                     |           |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                      | :ref:`shape_centered<class_TouchScreenButton_property_shape_centered>`   | ``true``  |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                      | :ref:`shape_visible<class_TouchScreenButton_property_shape_visible>`     | ``true``  |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                            | :ref:`texture_normal<class_TouchScreenButton_property_texture_normal>`   |           |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`Texture2D<class_Texture2D>`                            | :ref:`texture_pressed<class_TouchScreenButton_property_texture_pressed>` |           |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
| :ref:`VisibilityMode<enum_TouchScreenButton_VisibilityMode>` | :ref:`visibility_mode<class_TouchScreenButton_property_visibility_mode>` | ``0``     |
+--------------------------------------------------------------+--------------------------------------------------------------------------+-----------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_pressed<class_TouchScreenButton_method_is_pressed>`\ (\ ) |const| |
+-------------------------+----------------------------------------------------------------------------+
```



----



## Signals




**pressed**\ (\ ) `🔗`

Emitted when the button is pressed (down).


----



**released**\ (\ ) `🔗`

Emitted when the button is released (up).


----



## Enumerations




enum **VisibilityMode**: `🔗`




Always visible.




Visible on touch screens only.


----



## Property Descriptions






- |void| **set_action**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_action**\ (\ )

The button's action. Actions can be handled with [InputEventAction](class_inputeventaction.md).


----





- |void| **set_bitmask**\ (\ value\: [BitMap](class_bitmap.md)\ )
- [BitMap](class_bitmap.md) **get_bitmask**\ (\ )

The button's bitmask.


----





- |void| **set_passby_press**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_passby_press_enabled**\ (\ )

If `true`, the `pressed` and `released` signals are emitted whenever a pressed finger goes in and out of the button, even if the pressure started outside the active area of the button.

**Note:** This is a "pass-by" (not "bypass") press mode.


----





- |void| **set_shape**\ (\ value\: [Shape2D](class_shape2d.md)\ )
- [Shape2D](class_shape2d.md) **get_shape**\ (\ )

The button's shape.


----





- |void| **set_shape_centered**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_shape_centered**\ (\ )

If `true`, the button's shape is centered in the provided texture. If no texture is used, this property has no effect.


----





- |void| **set_shape_visible**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_shape_visible**\ (\ )

If `true`, the button's shape is visible in the editor.


----





- |void| **set_texture_normal**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture_normal**\ (\ )

The button's texture for the normal state.


----





- |void| **set_texture_pressed**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture_pressed**\ (\ )

The button's texture for the pressed state.


----





- |void| **set_visibility_mode**\ (\ value\: `VisibilityMode`\ )
- `VisibilityMode` **get_visibility_mode**\ (\ )

The button's visibility mode.


----



## Method Descriptions





Returns `true` if this button is currently pressed.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Button](class_button.md) · [Control](class_control.md) · [ProjectSettings](class_projectsettings.md) · [String](class_string.md) · [BitMap](class_bitmap.md) · [bool](class_bool.md) · [Shape2D](class_shape2d.md) · [Texture2D](class_texture2d.md) · [InputEventAction](class_inputeventaction.md)

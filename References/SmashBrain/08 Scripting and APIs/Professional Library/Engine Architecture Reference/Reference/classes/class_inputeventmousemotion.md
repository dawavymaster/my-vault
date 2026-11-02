---
title: "Godot 4.7 - InputEventMouseMotion"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_inputeventmousemotion.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_inputeventmousemotion.rst) · [Unmodified local source](../../Source%20Files/classes/class_inputeventmousemotion.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InputEventMouseMotion


**Inherits:** [InputEventMouse](https://docs.godotengine.org/en/4.7/classes/class_inputeventmouse.html) **<** [InputEventWithModifiers](class_inputeventwithmodifiers.md) **<** [InputEventFromWindow](https://docs.godotengine.org/en/4.7/classes/class_inputeventfromwindow.html) **<** [InputEvent](class_inputevent.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Represents a mouse or a pen movement.



## Description


Stores information about a mouse or a pen motion. This includes relative position, absolute position, and velocity. See [Node._input()](class_node.md).

**Note:** By default, this event is only emitted once per frame rendered at most. If you need more precise input reporting, set [Input.use_accumulated_input](class_input.md) to `false` to make events emitted as often as possible. If you use InputEventMouseMotion to draw lines, consider using [Geometry2D.bresenham_line()](class_geometry2d.md) as well to avoid visible gaps in lines if the user is moving the mouse quickly.

**Note:** This event may be emitted even when the mouse hasn't moved, either by the operating system or by Godot itself. If you really need to know if the mouse has moved (e.g. to suppress displaying a tooltip), you should check that `relative.is_zero_approx()` is `false`.



## Tutorials


- [Using InputEvent](../tutorials/inputs/inputevent.md)

- [Mouse and input coordinates](../tutorials/inputs/mouse_and_input_coordinates.md)

- [3D Voxel Demo](https://godotengine.org/asset-library/asset/2755)



## Properties




```text
+-------------------------------+------------------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`       | :ref:`pen_inverted<class_InputEventMouseMotion_property_pen_inverted>`       | ``false``         |
+-------------------------------+------------------------------------------------------------------------------+-------------------+
| :ref:`float<class_float>`     | :ref:`pressure<class_InputEventMouseMotion_property_pressure>`               | ``0.0``           |
+-------------------------------+------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`relative<class_InputEventMouseMotion_property_relative>`               | ``Vector2(0, 0)`` |
+-------------------------------+------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`screen_relative<class_InputEventMouseMotion_property_screen_relative>` | ``Vector2(0, 0)`` |
+-------------------------------+------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`screen_velocity<class_InputEventMouseMotion_property_screen_velocity>` | ``Vector2(0, 0)`` |
+-------------------------------+------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`tilt<class_InputEventMouseMotion_property_tilt>`                       | ``Vector2(0, 0)`` |
+-------------------------------+------------------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`velocity<class_InputEventMouseMotion_property_velocity>`               | ``Vector2(0, 0)`` |
+-------------------------------+------------------------------------------------------------------------------+-------------------+
```



----



## Property Descriptions






- |void| **set_pen_inverted**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_pen_inverted**\ (\ )

Returns `true` when using the eraser end of a stylus pen.

**Note:** This property is implemented on Linux, macOS and Windows.


----





- |void| **set_pressure**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_pressure**\ (\ )

Represents the pressure the user puts on the pen. Ranges from `0.0` to `1.0`.


----





- |void| **set_relative**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_relative**\ (\ )

The mouse position relative to the previous position (position at the last frame).

**Note:** Since **InputEventMouseMotion** may only be emitted when the mouse moves, it is not possible to reliably detect when the mouse has stopped moving by checking this property. A separate, short timer may be necessary.

**Note:** `relative` is automatically scaled according to the content scale factor, which is defined by the project's stretch mode settings. This means mouse sensitivity will appear different depending on resolution when using `relative` in a script that handles mouse aiming with the [Input.MOUSE_MODE_CAPTURED](class_input.md) mouse mode. To avoid this, use `screen_relative` instead.


----





- |void| **set_screen_relative**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_screen_relative**\ (\ )

The unscaled mouse position relative to the previous position in the coordinate system of the screen (position at the last frame).

**Note:** Since **InputEventMouseMotion** may only be emitted when the mouse moves, it is not possible to reliably detect when the mouse has stopped moving by checking this property. A separate, short timer may be necessary.

**Note:** This coordinate is *not* scaled according to the content scale factor or calls to [InputEvent.xformed_by()](class_inputevent.md). This should be preferred over `relative` for mouse aiming when using the [Input.MOUSE_MODE_CAPTURED](class_input.md) mouse mode, regardless of the project's stretch mode.


----





- |void| **set_screen_velocity**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_screen_velocity**\ (\ )

The unscaled mouse velocity in pixels per second in screen coordinates. This velocity is *not* scaled according to the content scale factor or calls to [InputEvent.xformed_by()](class_inputevent.md).

**Note:** In [Input.MOUSE_MODE_CAPTURED](class_input.md) mode, `screen_velocity` returns `(0, 0)` because the mouse cursor is hidden and locked. Use `screen_relative` for mouse aiming using the [Input.MOUSE_MODE_CAPTURED](class_input.md) mouse mode.


----





- |void| **set_tilt**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_tilt**\ (\ )

Represents the angles of tilt of the pen. Positive X-coordinate value indicates a tilt to the right. Positive Y-coordinate value indicates a tilt toward the user. Ranges from `-1.0` to `1.0` for both axes.


----





- |void| **set_velocity**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_velocity**\ (\ )

The mouse velocity in pixels per second.

**Note:** `velocity` is automatically scaled according to the content scale factor, which is defined by the project's stretch mode settings. That means mouse sensitivity may appear different depending on resolution.

**Note:** In [Input.MOUSE_MODE_CAPTURED](class_input.md) mode, `velocity` returns `(0, 0)` because the mouse cursor is hidden and locked. Use `screen_relative` for mouse aiming using the [Input.MOUSE_MODE_CAPTURED](class_input.md) mouse mode.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [InputEventWithModifiers](class_inputeventwithmodifiers.md) · [InputEvent](class_inputevent.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Node](class_node.md) · [Input](class_input.md) · [Geometry2D](class_geometry2d.md) · [bool](class_bool.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [Using InputEvent](../tutorials/inputs/inputevent.md) · [Mouse and input coordinates](../tutorials/inputs/mouse_and_input_coordinates.md)

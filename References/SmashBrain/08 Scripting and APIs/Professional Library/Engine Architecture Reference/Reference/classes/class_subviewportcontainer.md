---
title: "Godot 4.7 - SubViewportContainer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_subviewportcontainer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_subviewportcontainer.rst) · [Unmodified local source](../../Source%20Files/classes/class_subviewportcontainer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# SubViewportContainer


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A container used for displaying the contents of a [SubViewport](class_subviewport.md).



## Description


A container that displays the contents of underlying [SubViewport](class_subviewport.md) child nodes. It uses the combined size of the [SubViewport](class_subviewport.md)\ s as minimum size, unless `stretch` is enabled.

**Note:** Changing a **SubViewportContainer**'s [Control.scale](class_control.md) will cause its contents to appear distorted. To change its visual size without causing distortion, adjust the node's margins instead (if it's not already in a container).

**Note:** The **SubViewportContainer** forwards mouse-enter and mouse-exit notifications to its sub-viewports.



## Properties




```text
+------------------------------------------+---------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`FocusMode<enum_Control_FocusMode>` | focus_mode                                                                | ``1`` (overrides :ref:`Control<class_Control_property_focus_mode>`) |
+------------------------------------------+---------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`mouse_target<class_SubViewportContainer_property_mouse_target>`     | ``false``                                                           |
+------------------------------------------+---------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`bool<class_bool>`                  | :ref:`stretch<class_SubViewportContainer_property_stretch>`               | ``false``                                                           |
+------------------------------------------+---------------------------------------------------------------------------+---------------------------------------------------------------------+
| :ref:`int<class_int>`                    | :ref:`stretch_shrink<class_SubViewportContainer_property_stretch_shrink>` | ``1``                                                               |
+------------------------------------------+---------------------------------------------------------------------------+---------------------------------------------------------------------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`_propagate_input_event<class_SubViewportContainer_private_method__propagate_input_event>`\ (\ event\: :ref:`InputEvent<class_InputEvent>`\ ) |virtual| |const| |
+-------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_mouse_target**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_mouse_target_enabled**\ (\ )

Configure, if either the **SubViewportContainer** or alternatively the [Control](class_control.md) nodes of its [SubViewport](class_subviewport.md) children should be available as targets of mouse-related functionalities, like identifying the drop target in drag-and-drop operations or cursor shape of hovered [Control](class_control.md) node.

If `false`, the [Control](class_control.md) nodes inside its [SubViewport](class_subviewport.md) children are considered as targets.

If `true`, the **SubViewportContainer** itself will be considered as a target.


----





- |void| **set_stretch**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_stretch_enabled**\ (\ )

If `true`, the sub-viewport will be automatically resized to the control's size.

**Note:** If `true`, this will prohibit changing [SubViewport.size](class_subviewport.md) of its children manually.


----





- |void| **set_stretch_shrink**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_stretch_shrink**\ (\ )

Divides the sub-viewport's effective resolution by this value while preserving its scale. This can be used to speed up rendering.

For example, a 1280×720 sub-viewport with `stretch_shrink` set to `2` will be rendered at 640×360 while occupying the same size in the container.

**Note:** `stretch` must be `true` for this property to work.


----



## Method Descriptions





**Experimental:** This method may be changed or removed in future versions.

Virtual method to be implemented by the user. If it returns `true`, the `event` is propagated to [SubViewport](class_subviewport.md) children. Propagation doesn't happen if it returns `false`. If the function is not implemented, all events are propagated to SubViewports.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [SubViewport](class_subviewport.md) · [bool](class_bool.md) · [int](class_int.md) · [InputEvent](class_inputevent.md)

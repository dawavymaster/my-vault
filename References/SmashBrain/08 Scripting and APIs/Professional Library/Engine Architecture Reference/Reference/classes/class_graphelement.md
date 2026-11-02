---
title: "Godot 4.7 - GraphElement"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_graphelement.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_graphelement.rst) · [Unmodified local source](../../Source%20Files/classes/class_graphelement.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# GraphElement


**Inherits:** [Container](class_container.md) **<** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [GraphFrame](class_graphframe.md), [GraphNode](class_graphnode.md)

A container that represents a basic element that can be placed inside a [GraphEdit](class_graphedit.md) control.



## Description


**GraphElement** allows to create custom elements for a [GraphEdit](class_graphedit.md) graph. By default such elements can be selected, resized, and repositioned, but they cannot be connected. For a graph element that allows for connections see [GraphNode](class_graphnode.md).



## Properties




```text
+-------------------------------+---------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`       | :ref:`draggable<class_GraphElement_property_draggable>`             | ``true``          |
+-------------------------------+---------------------------------------------------------------------+-------------------+
| :ref:`Vector2<class_Vector2>` | :ref:`position_offset<class_GraphElement_property_position_offset>` | ``Vector2(0, 0)`` |
+-------------------------------+---------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`       | :ref:`resizable<class_GraphElement_property_resizable>`             | ``false``         |
+-------------------------------+---------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`       | :ref:`scaling_menus<class_GraphElement_property_scaling_menus>`     | ``false``         |
+-------------------------------+---------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`       | :ref:`selectable<class_GraphElement_property_selectable>`           | ``true``          |
+-------------------------------+---------------------------------------------------------------------+-------------------+
| :ref:`bool<class_bool>`       | :ref:`selected<class_GraphElement_property_selected>`               | ``false``         |
+-------------------------------+---------------------------------------------------------------------+-------------------+
```




## Theme Properties




```text
+-----------------------------------+-------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`resizer<class_GraphElement_theme_icon_resizer>` |
+-----------------------------------+-------------------------------------------------------+
```



----



## Signals




**delete_request**\ (\ ) `🔗`

Emitted when removing the GraphElement is requested.


----



**dragged**\ (\ from\: [Vector2](class_vector2.md), to\: [Vector2](class_vector2.md)\ ) `🔗`

Emitted when the GraphElement is dragged.


----



**node_deselected**\ (\ ) `🔗`

Emitted when the GraphElement is deselected.


----



**node_selected**\ (\ ) `🔗`

Emitted when the GraphElement is selected.


----



**position_offset_changed**\ (\ ) `🔗`

Emitted when the GraphElement is moved.


----



**raise_request**\ (\ ) `🔗`

Emitted when displaying the GraphElement over other ones is requested. Happens on focusing (clicking into) the GraphElement.


----



**resize_end**\ (\ new_size\: [Vector2](class_vector2.md)\ ) `🔗`

Emitted when releasing the mouse button after dragging the resizer handle (see `resizable`).


----



**resize_request**\ (\ new_size\: [Vector2](class_vector2.md)\ ) `🔗`

Emitted when resizing the GraphElement is requested. Happens on dragging the resizer handle (see `resizable`).


----



## Property Descriptions






- |void| **set_draggable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_draggable**\ (\ )

If `true`, the user can drag the GraphElement.


----





- |void| **set_position_offset**\ (\ value\: [Vector2](class_vector2.md)\ )
- [Vector2](class_vector2.md) **get_position_offset**\ (\ )

The offset of the GraphElement, relative to the scroll offset of the [GraphEdit](class_graphedit.md).


----





- |void| **set_resizable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_resizable**\ (\ )

If `true`, the user can resize the GraphElement.

**Note:** Dragging the handle will only emit the `resize_request` and `resize_end` signals, the GraphElement needs to be resized manually.


----





- |void| **set_scaling_menus**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_scaling_menus**\ (\ )

If `true`, [PopupMenu](class_popupmenu.md)\ s that are descendants of the GraphElement are scaled with the [GraphEdit](class_graphedit.md) zoom.


----





- |void| **set_selectable**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_selectable**\ (\ )

If `true`, the user can select the GraphElement.


----





- |void| **set_selected**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_selected**\ (\ )

If `true`, the GraphElement is selected.


----



## Theme Property Descriptions





The icon used for the resizer, visible when `resizable` is enabled.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Container](class_container.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [GraphFrame](class_graphframe.md) · [GraphNode](class_graphnode.md) · [GraphEdit](class_graphedit.md) · [bool](class_bool.md) · [Vector2](class_vector2.md) · [Texture2D](class_texture2d.md) · [PopupMenu](class_popupmenu.md)

---
title: "Godot 4.7 - Container"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "ui"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_container.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_container.rst) · [Unmodified local source](../../Source%20Files/classes/class_container.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Container


**Inherits:** [Control](class_control.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [AspectRatioContainer](class_aspectratiocontainer.md), [BoxContainer](class_boxcontainer.md), [CenterContainer](https://docs.godotengine.org/en/4.7/classes/class_centercontainer.html), [EditorProperty](class_editorproperty.md), [FlowContainer](class_flowcontainer.md), [FoldableContainer](class_foldablecontainer.md), [GraphElement](class_graphelement.md), [GridContainer](https://docs.godotengine.org/en/4.7/classes/class_gridcontainer.html), [MarginContainer](class_margincontainer.md), [PanelContainer](https://docs.godotengine.org/en/4.7/classes/class_panelcontainer.html), [ScrollContainer](class_scrollcontainer.md), [SplitContainer](class_splitcontainer.md), [SubViewportContainer](class_subviewportcontainer.md), [TabContainer](class_tabcontainer.md)

Base class for all GUI containers.



## Description


Base class for all GUI containers. A **Container** automatically arranges its child controls in a certain way. This class can be inherited to make custom container types.



## Tutorials


- [Using Containers](../tutorials/ui/gui_containers.md)



## Properties




```text
+----------------------------------------------+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                      | :ref:`accessibility_region<class_Container_property_accessibility_region>` | ``false``                                                                          |
+----------------------------------------------+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`MouseFilter<enum_Control_MouseFilter>` | mouse_filter                                                               | ``1`` (overrides :ref:`Control<class_Control_property_mouse_filter>`)              |
+----------------------------------------------+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                      | propagate_maximum_size                                                     | ``true`` (overrides :ref:`Control<class_Control_property_propagate_maximum_size>`) |
+----------------------------------------------+----------------------------------------------------------------------------+------------------------------------------------------------------------------------+
```




## Methods




```text
+-------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>` | :ref:`_get_allowed_size_flags_horizontal<class_Container_private_method__get_allowed_size_flags_horizontal>`\ (\ ) |virtual| |const|              |
+-------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>` | :ref:`_get_allowed_size_flags_vertical<class_Container_private_method__get_allowed_size_flags_vertical>`\ (\ ) |virtual| |const|                  |
+-------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`fit_child_in_rect<class_Container_method_fit_child_in_rect>`\ (\ child\: :ref:`Control<class_Control>`, rect\: :ref:`Rect2<class_Rect2>`\ ) |
+-------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                                          | :ref:`queue_sort<class_Container_method_queue_sort>`\ (\ )                                                                                        |
+-------------------------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**pre_sort_children**\ (\ ) `🔗`

Emitted when children are going to be sorted.


----



**sort_children**\ (\ ) `🔗`

Emitted when sorting the children is needed.


----



## Constants




**NOTIFICATION_PRE_SORT_CHILDREN** = `50` `🔗`

Notification just before children are going to be sorted, in case there's something to process beforehand.



**NOTIFICATION_SORT_CHILDREN** = `51` `🔗`

Notification for when sorting the children, it must be obeyed immediately.


----



## Property Descriptions






- |void| **set_accessibility_region**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_accessibility_region**\ (\ )

If `true`, this container is marked as a region for accessibility. Use [Control.accessibility_name](class_control.md) to give the region a descriptive name. Screen readers can navigate between regions using landmark navigation.


----



## Method Descriptions





Implement to return a list of allowed horizontal [SizeFlags](class_control.md) for child nodes. This doesn't technically prevent the usages of any other size flags, if your implementation requires that. This only limits the options available to the user in the Inspector dock.

**Note:** Having no size flags is equal to having [Control.SIZE_SHRINK_BEGIN](class_control.md). As such, this value is always implicitly allowed.


----




Implement to return a list of allowed vertical [SizeFlags](class_control.md) for child nodes. This doesn't technically prevent the usages of any other size flags, if your implementation requires that. This only limits the options available to the user in the Inspector dock.

**Note:** Having no size flags is equal to having [Control.SIZE_SHRINK_BEGIN](class_control.md). As such, this value is always implicitly allowed.


----



|void| **fit_child_in_rect**\ (\ child\: [Control](class_control.md), rect\: [Rect2](class_rect2.md)\ ) `🔗`

Fit a child control in a given rect. This is mainly a helper for creating custom container classes.


----



|void| **queue_sort**\ (\ ) `🔗`

Queue resort of the contained children. This is called automatically anyway, but can be called upon request.

Related: [UI hub](../../Topic%20Hubs/UI.md) · [Library index](../../INDEX.md) · [Control](class_control.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [AspectRatioContainer](class_aspectratiocontainer.md) · [BoxContainer](class_boxcontainer.md) · [EditorProperty](class_editorproperty.md) · [FlowContainer](class_flowcontainer.md) · [FoldableContainer](class_foldablecontainer.md) · [GraphElement](class_graphelement.md) · [MarginContainer](class_margincontainer.md) · [ScrollContainer](class_scrollcontainer.md) · [SplitContainer](class_splitcontainer.md) · [SubViewportContainer](class_subviewportcontainer.md) · [TabContainer](class_tabcontainer.md) · [bool](class_bool.md) · [PackedInt32Array](class_packedint32array.md) · [Rect2](class_rect2.md) · [Using Containers](../tutorials/ui/gui_containers.md)

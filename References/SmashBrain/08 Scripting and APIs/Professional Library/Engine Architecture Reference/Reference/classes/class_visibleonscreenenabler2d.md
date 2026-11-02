---
title: "Godot 4.7 - VisibleOnScreenEnabler2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visibleonscreenenabler2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visibleonscreenenabler2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_visibleonscreenenabler2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisibleOnScreenEnabler2D


**Inherits:** [VisibleOnScreenNotifier2D](class_visibleonscreennotifier2d.md) **<** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

A rectangular region of 2D space that, when visible on screen, enables a target node.



## Description


**VisibleOnScreenEnabler2D** contains a rectangular region of 2D space and a target node. The target node will be automatically enabled (via its [Node.process_mode](class_node.md) property) when any part of this region becomes visible on the screen, and automatically disabled otherwise. This can for example be used to activate enemies only when the player approaches them.

See [VisibleOnScreenNotifier2D](class_visibleonscreennotifier2d.md) if you only want to be notified when the region is visible on screen.

**Note:** **VisibleOnScreenEnabler2D** uses the render culling code to determine whether it's visible on screen, so it won't function unless [CanvasItem.visible](class_canvasitem.md) is set to `true`.



## Properties




```text
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+--------------------+
| :ref:`EnableMode<enum_VisibleOnScreenEnabler2D_EnableMode>` | :ref:`enable_mode<class_VisibleOnScreenEnabler2D_property_enable_mode>`           | ``0``              |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+--------------------+
| :ref:`NodePath<class_NodePath>`                             | :ref:`enable_node_path<class_VisibleOnScreenEnabler2D_property_enable_node_path>` | ``NodePath("..")`` |
+-------------------------------------------------------------+-----------------------------------------------------------------------------------+--------------------+
```



----



## Enumerations




enum **EnableMode**: `🔗`




Corresponds to [Node.PROCESS_MODE_INHERIT](class_node.md).




Corresponds to [Node.PROCESS_MODE_ALWAYS](class_node.md).




Corresponds to [Node.PROCESS_MODE_WHEN_PAUSED](class_node.md).


----



## Property Descriptions






- |void| **set_enable_mode**\ (\ value\: `EnableMode`\ )
- `EnableMode` **get_enable_mode**\ (\ )

Determines how the target node is enabled. Corresponds to [ProcessMode](class_node.md). When the node is disabled, it always uses [Node.PROCESS_MODE_DISABLED](class_node.md).


----





- |void| **set_enable_node_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_enable_node_path**\ (\ )

The path to the target node, relative to the **VisibleOnScreenEnabler2D**. The target node is cached; it's only assigned when setting this property (if the **VisibleOnScreenEnabler2D** is inside the scene tree) and every time the **VisibleOnScreenEnabler2D** enters the scene tree. If the path is empty, no node will be affected. If the path is invalid, an error is also generated.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [VisibleOnScreenNotifier2D](class_visibleonscreennotifier2d.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [NodePath](class_nodepath.md)

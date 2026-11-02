---
title: "Godot 4.7 - VisibleOnScreenNotifier3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visibleonscreennotifier3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visibleonscreennotifier3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_visibleonscreennotifier3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisibleOnScreenNotifier3D


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [VisibleOnScreenEnabler3D](class_visibleonscreenenabler3d.md)

A box-shaped region of 3D space that detects whether it is visible on screen.



## Description


**VisibleOnScreenNotifier3D** represents a box-shaped region of 3D space. When any part of this region becomes visible on screen or in a [Camera3D](class_camera3d.md)'s view, it will emit a `screen_entered` signal, and likewise it will emit a `screen_exited` signal when no part of it remains visible.

If you want a node to be enabled automatically when this region is visible on screen, use [VisibleOnScreenEnabler3D](class_visibleonscreenenabler3d.md).

**Note:** **VisibleOnScreenNotifier3D** uses an approximate heuristic that doesn't take walls and other occlusion into account, unless occlusion culling is used. It also won't function unless [Node3D.visible](class_node3d.md) is set to `true`.



## Properties




```text
+-------------------------+------------------------------------------------------------+-------------------------------+
| :ref:`AABB<class_AABB>` | :ref:`aabb<class_VisibleOnScreenNotifier3D_property_aabb>` | ``AABB(-1, -1, -1, 2, 2, 2)`` |
+-------------------------+------------------------------------------------------------+-------------------------------+
```




## Methods




```text
+-------------------------+----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`is_on_screen<class_VisibleOnScreenNotifier3D_method_is_on_screen>`\ (\ ) |const| |
+-------------------------+----------------------------------------------------------------------------------------+
```



----



## Signals




**screen_entered**\ (\ ) `🔗`

Emitted when the **VisibleOnScreenNotifier3D** enters the screen.


----



**screen_exited**\ (\ ) `🔗`

Emitted when the **VisibleOnScreenNotifier3D** exits the screen.


----



## Property Descriptions






- |void| **set_aabb**\ (\ value\: [AABB](class_aabb.md)\ )
- [AABB](class_aabb.md) **get_aabb**\ (\ )

The **VisibleOnScreenNotifier3D**'s bounding box.


----



## Method Descriptions





Returns `true` if the bounding box is on the screen.

**Note:** It takes one frame for the **VisibleOnScreenNotifier3D**'s visibility to be assessed once added to the scene tree, so this method will always return `false` right after it is instantiated.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [VisibleOnScreenEnabler3D](class_visibleonscreenenabler3d.md) · [Camera3D](class_camera3d.md) · [AABB](class_aabb.md) · [bool](class_bool.md)

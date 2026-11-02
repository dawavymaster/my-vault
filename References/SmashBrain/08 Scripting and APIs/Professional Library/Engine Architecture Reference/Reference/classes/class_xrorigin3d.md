---
title: "Godot 4.7 - XROrigin3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_xrorigin3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_xrorigin3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_xrorigin3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# XROrigin3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

The origin point in AR/VR.



## Description


This is a special node within the AR/VR system that maps the physical location of the center of our tracking space to the virtual location within our game world.

Multiple origin points can be added to the scene tree, but only one can used at a time. All the [XRCamera3D](https://docs.godotengine.org/en/4.7/classes/class_xrcamera3d.html), [XRController3D](class_xrcontroller3d.md), and [XRAnchor3D](class_xranchor3d.md) nodes should be direct children of this node for spatial tracking to work correctly.

It is the position of this node that you update when your character needs to move through your game world while we're not moving in the real world. Movement in the real world is always in relation to this origin point.

For example, if your character is driving a car, the **XROrigin3D** node should be a child node of this car. Or, if you're implementing a teleport system to move your character, you should change the position of this node.



## Tutorials


- [XR documentation index](https://docs.godotengine.org/en/4.7/tutorials/xr/index.html)



## Properties




```text
+---------------------------+-----------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`current<class_XROrigin3D_property_current>`         | ``false`` |
+---------------------------+-----------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`world_scale<class_XROrigin3D_property_world_scale>` | ``1.0``   |
+---------------------------+-----------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_current**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_current**\ (\ )

If `true`, this origin node is currently being used by the [XRServer](class_xrserver.md). Only one origin point can be used at a time.


----





- |void| **set_world_scale**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_world_scale**\ (\ )

The scale of the game world compared to the real world. This is the same as [XRServer.world_scale](class_xrserver.md). By default, most AR/VR platforms assume that 1 game unit corresponds to 1 real world meter.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [XRController3D](class_xrcontroller3d.md) · [XRAnchor3D](class_xranchor3d.md) · [bool](class_bool.md) · [float](class_float.md) · [XRServer](class_xrserver.md)

---
title: "Godot 4.7 - MeshInstance2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_meshinstance2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_meshinstance2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_meshinstance2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# MeshInstance2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Node used for displaying a [Mesh](class_mesh.md) in 2D.



## Description


Node used for displaying a [Mesh](class_mesh.md) in 2D. This can be faster to render compared to displaying a [Sprite2D](class_sprite2d.md) node with large transparent areas, especially if the node takes up a lot of space on screen at high viewport resolutions. This is because using a mesh designed to fit the sprite's opaque areas will reduce GPU fill rate utilization (at the cost of increased vertex processing utilization).

When a [Mesh](class_mesh.md) has to be instantiated more than thousands of times close to each other, consider using a [MultiMesh](class_multimesh.md) in a [MultiMeshInstance2D](https://docs.godotengine.org/en/4.7/classes/class_multimeshinstance2d.html) instead.

A **MeshInstance2D** can be created from an existing [Sprite2D](class_sprite2d.md) via a tool in the editor toolbar. Select the [Sprite2D](class_sprite2d.md) node, then choose **Sprite2D > Convert to MeshInstance2D** at the top of the 2D editor viewport.



## Tutorials


- [2D meshes](../tutorials/2d/2d_meshes.md)



## Properties




```text
+-----------------------------------+-------------------------------------------------------+
| :ref:`Mesh<class_Mesh>`           | :ref:`mesh<class_MeshInstance2D_property_mesh>`       |
+-----------------------------------+-------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`texture<class_MeshInstance2D_property_texture>` |
+-----------------------------------+-------------------------------------------------------+
```



----



## Signals




**texture_changed**\ (\ ) `🔗`

Emitted when the `texture` is changed.


----



## Property Descriptions






- |void| **set_mesh**\ (\ value\: [Mesh](class_mesh.md)\ )
- [Mesh](class_mesh.md) **get_mesh**\ (\ )

The [Mesh](class_mesh.md) that will be drawn by the **MeshInstance2D**.


----





- |void| **set_texture**\ (\ value\: [Texture2D](class_texture2d.md)\ )
- [Texture2D](class_texture2d.md) **get_texture**\ (\ )

The [Texture2D](class_texture2d.md) that will be used if using the default [CanvasItemMaterial](class_canvasitemmaterial.md). Can be accessed as `TEXTURE` in CanvasItem shader.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Mesh](class_mesh.md) · [Sprite2D](class_sprite2d.md) · [MultiMesh](class_multimesh.md) · [Texture2D](class_texture2d.md) · [CanvasItemMaterial](class_canvasitemmaterial.md) · [2D meshes](../tutorials/2d/2d_meshes.md)

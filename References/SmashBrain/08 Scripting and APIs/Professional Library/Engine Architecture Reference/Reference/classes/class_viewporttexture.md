---
title: "Godot 4.7 - ViewportTexture"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_viewporttexture.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_viewporttexture.rst) · [Unmodified local source](../../Source%20Files/classes/class_viewporttexture.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ViewportTexture


**Inherits:** [Texture2D](class_texture2d.md) **<** [Texture](https://docs.godotengine.org/en/4.7/classes/class_texture.html) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Provides the content of a [Viewport](class_viewport.md) as a dynamic texture.



## Description


A **ViewportTexture** provides the content of a [Viewport](class_viewport.md) as a dynamic [Texture2D](class_texture2d.md). This can be used to combine the rendering of [Control](class_control.md), [Node2D](class_node2d.md) and [Node3D](class_node3d.md) nodes. For example, you can use this texture to display a 3D scene inside a [TextureRect](class_texturerect.md), or a 2D overlay in a [Sprite3D](class_sprite3d.md).

To get a **ViewportTexture** in code, use the [Viewport.get_texture()](class_viewport.md) method on the target viewport.

**Note:** A **ViewportTexture** is always local to its scene (see [Resource.resource_local_to_scene](class_resource.md)). If the scene root is not ready, it may return incorrect data (see [Node.ready](class_node.md)).

**Note:** Instantiating scenes containing a high-resolution **ViewportTexture** may cause noticeable stutter.

**Note:** When using a [Viewport](class_viewport.md) with [Viewport.use_hdr_2d](class_viewport.md) set to `true`, the returned texture will be an HDR image that uses linear encoding. This may look darker than normal when displayed directly on screen. To convert to nonlinear sRGB encoding, you can do the following:


```text
img.convert(Image.FORMAT_RGBA8)
img.linear_to_srgb()
```

**Note:** Some nodes such as [Decal](class_decal.md), [Light3D](class_light3d.md), and [PointLight2D](https://docs.godotengine.org/en/4.7/classes/class_pointlight2d.html) do not support using **ViewportTexture** directly. To use texture data from a **ViewportTexture** in these nodes, you need to create an [ImageTexture](class_imagetexture.md) by calling [Texture2D.get_image()](class_texture2d.md) on the **ViewportTexture** and passing the result to [ImageTexture.create_from_image()](class_imagetexture.md). This conversion is a slow operation, so it should not be performed every frame.



## Tutorials


- [GUI in 3D Viewport Demo](https://godotengine.org/asset-library/asset/2807)

- [3D in 2D Viewport Demo](https://godotengine.org/asset-library/asset/2804)

- [2D in 3D Viewport Demo](https://godotengine.org/asset-library/asset/2803)

- [3D Resolution Scaling Demo](https://godotengine.org/asset-library/asset/2805)



## Properties




```text
+---------------------------------+--------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>` | :ref:`viewport_path<class_ViewportTexture_property_viewport_path>` | ``NodePath("")`` |
+---------------------------------+--------------------------------------------------------------------+------------------+
```



----



## Property Descriptions






- |void| **set_viewport_path_in_scene**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_viewport_path_in_scene**\ (\ )

The path to the [Viewport](class_viewport.md) node to display. This is relative to the local scene root (see [Resource.get_local_scene()](class_resource.md)), **not** to the nodes that use this texture.

**Note:** In the editor, this path is automatically updated when the target viewport or one of its ancestors is renamed or moved. At runtime, this path may not automatically update if the scene root cannot be found.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Viewport](class_viewport.md) · [Control](class_control.md) · [Node2D](class_node2d.md) · [Node3D](class_node3d.md) · [TextureRect](class_texturerect.md) · [Sprite3D](class_sprite3d.md) · [Node](class_node.md) · [Decal](class_decal.md) · [Light3D](class_light3d.md) · [ImageTexture](class_imagetexture.md) · [NodePath](class_nodepath.md)

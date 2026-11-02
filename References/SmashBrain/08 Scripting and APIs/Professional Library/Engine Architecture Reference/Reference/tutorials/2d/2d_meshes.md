---
title: "Godot 4.7 - 2D meshes"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "2d"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/2d/2d_meshes.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: true
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

> **Upstream marks this article outdated.** Verify current behavior before using its advice.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/2d_meshes.rst) · [Unmodified local source](../../../Source%20Files/tutorials/2d/2d_meshes.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# 2D meshes



## Introduction


In 3D, meshes are used to display the world. In 2D, they are rare as images are used more often.
Godot's 2D engine is a pure two-dimensional engine, so it can't really display 3D meshes directly (although it can be done
via `Viewport` and `ViewportTexture`).


**Seealso:** If you are interested in displaying 3D meshes on a 2D viewport, see the [doc_viewport_as_texture](../shaders/using_viewport_as_texture.md) tutorial.


2D meshes are meshes that contain two-dimensional geometry (Z can be omitted or ignored) instead of 3D.
You can experiment creating them yourself using `SurfaceTool` from code and displaying them in a `MeshInstance2D` node.

Currently, the only way to generate a 2D mesh within the editor is by either importing an OBJ file as a mesh, or converting it from a Sprite2D.


## Optimizing pixels drawn


This workflow is useful for optimizing 2D drawing in some situations. When drawing large images with transparency, Godot will draw the whole quad to the screen. The large transparent areas will still be drawn.

This can affect performance, especially on mobile devices, when drawing very large images (generally screen sized),
or layering multiple images on top of each other with large transparent areas (for example, when using `ParallaxBackground`).

Converting to a mesh will ensure that only the opaque parts will be drawn and the rest will be ignored.


## Converting Sprite2Ds to 2D meshes


You can take advantage of this optimization by converting a `Sprite2D` to a `MeshInstance2D`.
Start with an image that contains large amounts of transparency on the edges, like this tree:


[Source image: mesh2d1.png](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/mesh2d1.png)


Put it in a `Sprite2D` and select "Convert to MeshInstance2D" from the menu:


[Source image: mesh2d2.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/mesh2d2.webp)


A dialog will appear, showing a preview of how the 2D mesh will be created:


[Source image: mesh2d3.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/mesh2d3.webp)


The default values are good enough for many cases, but you can change growth and simplification according to your needs:


[Source image: mesh2d4.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/mesh2d4.webp)


Finally, push the `Convert 2D Mesh` button and your Sprite2D will be replaced:


[Source image: mesh2d5.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/mesh2d5.webp)

Related: [2D hub](../../../Topic%20Hubs/2D.md) · [Library index](../../../INDEX.md) · [Using a SubViewport as a texture](../shaders/using_viewport_as_texture.md)

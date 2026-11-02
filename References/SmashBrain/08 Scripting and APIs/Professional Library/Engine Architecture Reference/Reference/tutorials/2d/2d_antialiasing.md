---
title: "Godot 4.7 - 2D antialiasing"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "2d"]
note_kind: "documentation-page"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "tutorials/2d/2d_antialiasing.rst"
license: "CC-BY-3.0"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/2d_antialiasing.rst) · [Unmodified local source](../../../Source%20Files/tutorials/2d/2d_antialiasing.rst) · [CC-BY-3.0 license](../../../Licenses/Godot-docs-CC-BY-3.0.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# 2D antialiasing



**Seealso:** 


    Godot also supports antialiasing in 3D rendering. This is covered on the


## Introduction


Due to their limited resolution, scenes rendered in 2D can exhibit aliasing
artifacts. These artifacts usually manifest in the form of a "staircase" effect on
geometry edges, and are most noticeable when using nodes such as [class_Line2D](../../classes/class_line2d.md),
can also have aliasing artifacts for methods that don't support antialiasing.

In the example below, you can notice how
edges have a blocky appearance:


[Source figure: antialiasing_none_scaled.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/antialiasing_none_scaled.webp)


   Image is scaled by 2× with nearest-neighbor filtering to make aliasing more noticeable.

To combat this, Godot supports several methods of enabling antialiasing on 2D rendering.


## Antialiasing property in Line2D and custom drawing


This is the recommended method, as it has a lower performance impact in most cases.

Line2D has an **Antialiased** property which you can enable in the inspector.
Also, several methods for [doc_custom_drawing_in_2d](custom_drawing_in_2d.md) support an optional
`antialiased` parameter, which can be set to `true` when calling the
function.

These methods do not require MSAA to be enabled, which makes their *baseline*
performance cost low. In other words, there is no permanent added cost if you're
not drawing any antialiased geometry at some point.

The downside of these antialiasing methods is that they work by generating
additional geometry. If you're generating complex 2D geometry that's updated
every frame, this may be a bottleneck. Also, Polygon2D, TextureProgressBar, and
several custom drawing methods don't feature an antialiased property. For these
nodes, you can use 2D multisample antialiasing instead.


## Multisample antialiasing (MSAA)


*This is only available in the Forward+ and Mobile renderers, not the
Compatibility renderer.*

Before enabling MSAA in 2D, it's important to understand what MSAA will operate
on. MSAA in 2D follows similar restrictions as in 3D. While it does not
introduce any blurriness, its scope of application is limited. The main
applications of 2D MSAA are:

- Geometry edges, such as line and polygon drawing.
- Sprite edges *only for pixels touching one of the texture's edges*. This works
  for both linear and nearest-neighbor filtering. Sprite edges created using
  transparency on the image are not affected by MSAA.

The downside of MSAA is that it only operates on edges. This is because MSAA
increases the number of *coverage* samples, but not the number of *color*
samples. However, since the number of color samples did not increase, fragment
shaders are still run for each pixel only once. As a result, MSAA will **not
affect** the following kinds of aliasing in any way:

- Aliasing *within* nearest-neighbor filtered textures (pixel art).
- Aliasing caused by custom 2D shaders.
- Specular aliasing when using Light2D.
- Aliasing in font rendering.

MSAA can be enabled in the Project Settings by changing the value of the
setting. It's important to change the value of the **MSAA 2D** setting and not **MSAA 3D**, as these are entirely
separate settings.

Comparison between no antialiasing (left) and various MSAA levels (right). The
top-left corner contains a Line2D node, the top-right corner contains 2
TextureProgressBar nodes. The bottom contains 8 pixel art sprites, with 4 of
them touching the edges (green background) and 4 of them not touching the edges
(Godot logo):


[Source image: antialiasing_msaa_2x.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/antialiasing_msaa_2x.webp)



[Source image: antialiasing_msaa_4x.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/antialiasing_msaa_4x.webp)



[Source image: antialiasing_msaa_8x.webp](https://raw.githubusercontent.com/godotengine/godot-docs/9adca4c1c72917bfe1b7be3108abed5ce26696a6/tutorials/2d/img/antialiasing_msaa_8x.webp)

Related: [2D hub](../../../Topic%20Hubs/2D.md) · [Library index](../../../INDEX.md) · [3D antialiasing](../3d/3d_antialiasing.md) · [Line2D](../../classes/class_line2d.md) · [Polygon2D](../../classes/class_polygon2d.md) · [TextureProgressBar](../../classes/class_textureprogressbar.md) · [Custom drawing in 2D](custom_drawing_in_2d.md) · [ProjectSettings](../../classes/class_projectsettings.md)

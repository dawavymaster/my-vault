---
title: "Godot 4.7 - CanvasGroup"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_canvasgroup.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_canvasgroup.rst) · [Unmodified local source](../../Source%20Files/classes/class_canvasgroup.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CanvasGroup


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Merges several 2D nodes into a single draw operation.



## Description


Child [CanvasItem](class_canvasitem.md) nodes of a **CanvasGroup** are drawn as a single object. It allows to e.g. draw overlapping translucent 2D nodes without causing the overlapping sections to be more opaque than intended (set the [CanvasItem.self_modulate](class_canvasitem.md) property on the **CanvasGroup** to achieve this effect).

**Note:** The **CanvasGroup** uses a custom shader to read from the backbuffer to draw its children. Assigning a [Material](class_material.md) to the **CanvasGroup** overrides the built-in shader. To duplicate the behavior of the built-in shader in a custom [Shader](class_shader.md), use the following:


```text
shader_type canvas_item;
render_mode unshaded;

uniform sampler2D screen_texture : hint_screen_texture, repeat_disable, filter_nearest;

void fragment() {
    vec4 c = textureLod(screen_texture, SCREEN_UV, 0.0);

    if (c.a > 0.0001) {
        c.rgb /= c.a;
    }

    COLOR *= c;
}
```

**Note:** Since **CanvasGroup** and [CanvasItem.clip_children](class_canvasitem.md) both utilize the backbuffer, children of a **CanvasGroup** who have their [CanvasItem.clip_children](class_canvasitem.md) set to anything other than [CanvasItem.CLIP_CHILDREN_DISABLED](class_canvasitem.md) will not function correctly.



## Properties




```text
+---------------------------+--------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`clear_margin<class_CanvasGroup_property_clear_margin>` | ``10.0``  |
+---------------------------+--------------------------------------------------------------+-----------+
| :ref:`float<class_float>` | :ref:`fit_margin<class_CanvasGroup_property_fit_margin>`     | ``10.0``  |
+---------------------------+--------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`   | :ref:`use_mipmaps<class_CanvasGroup_property_use_mipmaps>`   | ``false`` |
+---------------------------+--------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_clear_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_clear_margin**\ (\ )

Sets the size of the margin used to expand the clearing rect of this **CanvasGroup**. This expands the area of the backbuffer that will be used by the **CanvasGroup**. A smaller margin will reduce the area of the backbuffer used which can increase performance, however if `use_mipmaps` is enabled, a small margin may result in mipmap errors at the edge of the **CanvasGroup**. Accordingly, this should be left as small as possible, but should be increased if artifacts appear along the edges of the canvas group.


----





- |void| **set_fit_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fit_margin**\ (\ )

Sets the size of a margin used to expand the drawable rect of this **CanvasGroup**. The size of the **CanvasGroup** is determined by fitting a rect around its children then expanding that rect by `fit_margin`. This increases both the backbuffer area used and the area covered by the **CanvasGroup** both of which can reduce performance. This should be kept as small as possible and should only be expanded when an increased size is needed (e.g. for custom shader effects).


----





- |void| **set_use_mipmaps**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_using_mipmaps**\ (\ )

If `true`, calculates mipmaps for the backbuffer before drawing the **CanvasGroup** so that mipmaps can be used in a custom [ShaderMaterial](class_shadermaterial.md) attached to the **CanvasGroup**. Generating mipmaps has a performance cost so this should not be enabled unless required.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [Material](class_material.md) · [Shader](class_shader.md) · [float](class_float.md) · [bool](class_bool.md) · [ShaderMaterial](class_shadermaterial.md)

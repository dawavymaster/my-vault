---
title: "Godot 4.7 - ResourceImporterSVG"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_resourceimportersvg.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_resourceimportersvg.rst) · [Unmodified local source](../../Source%20Files/classes/class_resourceimportersvg.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ResourceImporterSVG


**Inherits:** [ResourceImporter](class_resourceimporter.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Imports an SVG file as an automatically scalable texture for use in UI elements and 2D rendering.



## Description


This importer imports [DPITexture](class_dpitexture.md) resources. See also [ResourceImporterTexture](class_resourceimportertexture.md) and [ResourceImporterImage](https://docs.godotengine.org/en/4.7/classes/class_resourceimporterimage.html).



## Properties




```text
+-------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`base_scale<class_ResourceImporterSVG_property_base_scale>`             | ``1.0``   |
+-------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`color_map<class_ResourceImporterSVG_property_color_map>`               | ``{}``    |
+-------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`compress<class_ResourceImporterSVG_property_compress>`                 | ``true``  |
+-------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`fix_alpha_border<class_ResourceImporterSVG_property_fix_alpha_border>` | ``false`` |
+-------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`             | :ref:`premult_alpha<class_ResourceImporterSVG_property_premult_alpha>`       | ``false`` |
+-------------------------------------+------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`           | :ref:`saturation<class_ResourceImporterSVG_property_saturation>`             | ``1.0``   |
+-------------------------------------+------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions





Texture scale. `1.0` is the original SVG size. Higher values result in a larger image.


----




If set, remaps texture colors according to [Color](class_color.md)-[Color](class_color.md) map.


----




If `true`, uses lossless compression for the SVG source.


----




If `true`, puts pixels of the same surrounding color in transition from transparent to opaque areas. For textures displayed with bilinear filtering, this helps to reduce the outline effect when exporting images from an image editor.


----




An alternative to fixing darkened borders with `fix_alpha_border` is to use premultiplied alpha. By enabling this option, the texture will be converted to this format. A premultiplied alpha texture requires specific materials to be displayed correctly:

- In 2D, a [CanvasItemMaterial](class_canvasitemmaterial.md) will need to be created and configured to use the [CanvasItemMaterial.BLEND_MODE_PREMULT_ALPHA](class_canvasitemmaterial.md) blend mode on [CanvasItem](class_canvasitem.md)\ s that use this texture. In custom `canvas_item` shaders, `render_mode blend_premul_alpha;` should be used.

- In 3D, a [BaseMaterial3D](class_basematerial3d.md) will need to be created and configured to use the [BaseMaterial3D.BLEND_MODE_PREMULT_ALPHA](class_basematerial3d.md) blend mode on materials that use this texture. In custom `spatial` shaders, `render_mode blend_premul_alpha;` should be used.


----




Overrides texture saturation.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [ResourceImporter](class_resourceimporter.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [DPITexture](class_dpitexture.md) · [ResourceImporterTexture](class_resourceimportertexture.md) · [float](class_float.md) · [Dictionary](class_dictionary.md) · [bool](class_bool.md) · [Color](class_color.md) · [CanvasItemMaterial](class_canvasitemmaterial.md) · [CanvasItem](class_canvasitem.md) · [BaseMaterial3D](class_basematerial3d.md)

---
title: "Godot 4.7 - EditorResourcePreviewGenerator"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorresourcepreviewgenerator.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorresourcepreviewgenerator.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorresourcepreviewgenerator.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorResourcePreviewGenerator


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Custom generator of previews.



## Description


Custom code to generate previews. Check [EditorSettings.filesystem/file_dialog/thumbnail_size](class_editorsettings.md) to find a proper size to generate previews at.



## Methods




```text
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`_can_generate_small_preview<class_EditorResourcePreviewGenerator_private_method__can_generate_small_preview>`\ (\ ) |virtual| |const|                                                                                                             |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`_generate<class_EditorResourcePreviewGenerator_private_method__generate>`\ (\ resource\: :ref:`Resource<class_Resource>`, size\: :ref:`Vector2i<class_Vector2i>`, metadata\: :ref:`Dictionary<class_Dictionary>`\ ) |virtual| |required| |const|  |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Texture2D<class_Texture2D>` | :ref:`_generate_from_path<class_EditorResourcePreviewGenerator_private_method__generate_from_path>`\ (\ path\: :ref:`String<class_String>`, size\: :ref:`Vector2i<class_Vector2i>`, metadata\: :ref:`Dictionary<class_Dictionary>`\ ) |virtual| |const| |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`_generate_small_preview_automatically<class_EditorResourcePreviewGenerator_private_method__generate_small_preview_automatically>`\ (\ ) |virtual| |const|                                                                                         |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`           | :ref:`_handles<class_EditorResourcePreviewGenerator_private_method__handles>`\ (\ type\: :ref:`String<class_String>`\ ) |virtual| |required| |const|                                                                                                    |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                            | :ref:`request_draw_and_wait<class_EditorResourcePreviewGenerator_method_request_draw_and_wait>`\ (\ viewport\: :ref:`RID<class_RID>`\ ) |const|                                                                                                         |
+-----------------------------------+---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





If this function returns `true`, the generator will call `_generate()` or `_generate_from_path()` for small previews as well.

By default, it returns `false`.


----




Generate a preview from a given resource with the specified size. This must always be implemented.

Returning `null` is an OK way to fail and let another generator take care.

Care must be taken because this function is always called from a thread (not the main thread).

\ `metadata` dictionary can be modified to store file-specific metadata that can be used in [EditorResourceTooltipPlugin._make_tooltip_for_path()](class_editorresourcetooltipplugin.md) (like image size, sample length etc.).


----




Generate a preview directly from a path with the specified size. Implementing this is optional, as default code will load and call `_generate()`.

Returning `null` is an OK way to fail and let another generator take care.

Care must be taken because this function is always called from a thread (not the main thread).

\ `metadata` dictionary can be modified to store file-specific metadata that can be used in [EditorResourceTooltipPlugin._make_tooltip_for_path()](class_editorresourcetooltipplugin.md) (like image size, sample length etc.).


----




If this function returns `true`, the generator will automatically generate the small previews from the normal preview texture generated by the methods `_generate()` or `_generate_from_path()`.

By default, it returns `false`.


----




Returns `true` if your generator supports the resource of type `type`.


----



|void| **request_draw_and_wait**\ (\ viewport\: [RID](class_rid.md)\ ) |const| `🔗`

Call from within `_generate()` to request the rendering server draw to the `viewport`.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [EditorSettings](class_editorsettings.md) · [bool](class_bool.md) · [Texture2D](class_texture2d.md) · [Resource](class_resource.md) · [Vector2i](class_vector2i.md) · [Dictionary](class_dictionary.md) · [String](class_string.md) · [RID](class_rid.md) · [EditorResourceTooltipPlugin](class_editorresourcetooltipplugin.md)

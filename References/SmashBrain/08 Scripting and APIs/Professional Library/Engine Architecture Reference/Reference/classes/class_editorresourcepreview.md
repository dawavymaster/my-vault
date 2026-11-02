---
title: "Godot 4.7 - EditorResourcePreview"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorresourcepreview.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorresourcepreview.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorresourcepreview.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorResourcePreview


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

A node used to generate previews of resources or files.



## Description


This node is used to generate previews for resources or files.

**Note:** This class shouldn't be instantiated directly. Instead, access the singleton using [EditorInterface.get_resource_previewer()](class_editorinterface.md).



## Methods




```text
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_preview_generator<class_EditorResourcePreview_method_add_preview_generator>`\ (\ generator\: :ref:`EditorResourcePreviewGenerator<class_EditorResourcePreviewGenerator>`\ )                                                                                                           |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`check_for_invalidation<class_EditorResourcePreview_method_check_for_invalidation>`\ (\ path\: :ref:`String<class_String>`\ )                                                                                                                                                              |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`queue_edited_resource_preview<class_EditorResourcePreview_method_queue_edited_resource_preview>`\ (\ resource\: :ref:`Resource<class_Resource>`, receiver\: :ref:`Object<class_Object>`, receiver_func\: :ref:`StringName<class_StringName>`, userdata\: :ref:`Variant<class_Variant>`\ ) |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`queue_resource_preview<class_EditorResourcePreview_method_queue_resource_preview>`\ (\ path\: :ref:`String<class_String>`, receiver\: :ref:`Object<class_Object>`, receiver_func\: :ref:`StringName<class_StringName>`, userdata\: :ref:`Variant<class_Variant>`\ )                       |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`remove_preview_generator<class_EditorResourcePreview_method_remove_preview_generator>`\ (\ generator\: :ref:`EditorResourcePreviewGenerator<class_EditorResourcePreviewGenerator>`\ )                                                                                                     |
+--------+-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Signals




**preview_invalidated**\ (\ path\: [String](class_string.md)\ ) `🔗`

Emitted if a preview was invalidated (changed). `path` corresponds to the path of the preview.


----



## Method Descriptions




|void| **add_preview_generator**\ (\ generator\: [EditorResourcePreviewGenerator](class_editorresourcepreviewgenerator.md)\ ) `🔗`

Create an own, custom preview generator.


----



|void| **check_for_invalidation**\ (\ path\: [String](class_string.md)\ ) `🔗`

Check if the resource changed, if so, it will be invalidated and the corresponding signal emitted.


----



|void| **queue_edited_resource_preview**\ (\ resource\: [Resource](class_resource.md), receiver\: [Object](class_object.md), receiver_func\: [StringName](class_stringname.md), userdata\: [Variant](class_variant.md)\ ) `🔗`

Queue the `resource` being edited for preview. Once the preview is ready, the `receiver`'s `receiver_func` will be called. The `receiver_func` must take the following four arguments: [String](class_string.md) path, [Texture2D](class_texture2d.md) preview, [Texture2D](class_texture2d.md) thumbnail_preview, [Variant](class_variant.md) userdata. `userdata` can be anything, and will be returned when `receiver_func` is called.

**Note:** If it was not possible to create the preview the `receiver_func` will still be called, but the preview will be `null`.


----



|void| **queue_resource_preview**\ (\ path\: [String](class_string.md), receiver\: [Object](class_object.md), receiver_func\: [StringName](class_stringname.md), userdata\: [Variant](class_variant.md)\ ) `🔗`

Queue a resource file located at `path` for preview. Once the preview is ready, the `receiver`'s `receiver_func` will be called. The `receiver_func` must take the following four arguments: [String](class_string.md) path, [Texture2D](class_texture2d.md) preview, [Texture2D](class_texture2d.md) thumbnail_preview, [Variant](class_variant.md) userdata. `userdata` can be anything, and will be returned when `receiver_func` is called.

**Note:** If it was not possible to create the preview the `receiver_func` will still be called, but the preview will be `null`.


----



|void| **remove_preview_generator**\ (\ generator\: [EditorResourcePreviewGenerator](class_editorresourcepreviewgenerator.md)\ ) `🔗`

Removes a custom preview generator.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [EditorInterface](class_editorinterface.md) · [EditorResourcePreviewGenerator](class_editorresourcepreviewgenerator.md) · [String](class_string.md) · [Resource](class_resource.md) · [StringName](class_stringname.md) · [Variant](class_variant.md) · [Texture2D](class_texture2d.md)

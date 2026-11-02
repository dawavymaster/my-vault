---
title: "Godot 4.7 - EditorResourceTooltipPlugin"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "editor-tools"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_editorresourcetooltipplugin.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_editorresourcetooltipplugin.rst) · [Unmodified local source](../../Source%20Files/classes/class_editorresourcetooltipplugin.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# EditorResourceTooltipPlugin


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

A plugin that advanced tooltip for its handled resource type.



## Description


Resource tooltip plugins are used by [FileSystemDock](class_filesystemdock.md) to generate customized tooltips for specific resources. E.g. tooltip for a [Texture2D](class_texture2d.md) displays a bigger preview and the texture's dimensions.

A plugin must be first registered with [FileSystemDock.add_resource_tooltip_plugin()](class_filesystemdock.md). When the user hovers a resource in filesystem dock which is handled by the plugin, `_make_tooltip_for_path()` is called to create the tooltip. It works similarly to [Control._make_custom_tooltip()](class_control.md).



## Methods




```text
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`       | :ref:`_handles<class_EditorResourceTooltipPlugin_private_method__handles>`\ (\ type\: :ref:`String<class_String>`\ ) |virtual| |const|                                                                                                                   |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Control<class_Control>` | :ref:`_make_tooltip_for_path<class_EditorResourceTooltipPlugin_private_method__make_tooltip_for_path>`\ (\ path\: :ref:`String<class_String>`, metadata\: :ref:`Dictionary<class_Dictionary>`, base\: :ref:`Control<class_Control>`\ ) |virtual| |const| |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                        | :ref:`request_thumbnail<class_EditorResourceTooltipPlugin_method_request_thumbnail>`\ (\ path\: :ref:`String<class_String>`, control\: :ref:`TextureRect<class_TextureRect>`\ ) |const|                                                                  |
+-------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Return `true` if the plugin is going to handle the given [Resource](class_resource.md) `type`.


----




Create and return a tooltip that will be displayed when the user hovers a resource under the given `path` in filesystem dock.

The `metadata` dictionary is provided by preview generator (see [EditorResourcePreviewGenerator._generate()](class_editorresourcepreviewgenerator.md)).

\ `base` is the base default tooltip, which is a [VBoxContainer](https://docs.godotengine.org/en/4.7/classes/class_vboxcontainer.html) with a file name, type and size labels. If another plugin handled the same file type, `base` will be output from the previous plugin. For best result, make sure the base tooltip is part of the returned [Control](class_control.md).

**Note:** It's unadvised to use [ResourceLoader.load()](class_resourceloader.md), especially with heavy resources like models or textures, because it will make the editor unresponsive when creating the tooltip. You can use `request_thumbnail()` if you want to display a preview in your tooltip.

**Note:** If you decide to discard the `base`, make sure to call [Node.queue_free()](class_node.md), because it's not freed automatically.


```text
func _make_tooltip_for_path(path, metadata, base):
    var t_rect = TextureRect.new()
    request_thumbnail(path, t_rect)
    base.add_child(t_rect) # The TextureRect will appear at the bottom of the tooltip.
    return base
```


----



|void| **request_thumbnail**\ (\ path\: [String](class_string.md), control\: [TextureRect](class_texturerect.md)\ ) |const| `🔗`

Requests a thumbnail for the given [TextureRect](class_texturerect.md). The thumbnail is created asynchronously by [EditorResourcePreview](class_editorresourcepreview.md) and automatically set when available.

Related: [Editor Tools hub](../../Topic%20Hubs/Editor%20Tools.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [FileSystemDock](class_filesystemdock.md) · [Texture2D](class_texture2d.md) · [Control](class_control.md) · [bool](class_bool.md) · [String](class_string.md) · [Dictionary](class_dictionary.md) · [TextureRect](class_texturerect.md) · [Resource](class_resource.md) · [EditorResourcePreviewGenerator](class_editorresourcepreviewgenerator.md) · [ResourceLoader](class_resourceloader.md) · [Node](class_node.md) · [EditorResourcePreview](class_editorresourcepreview.md)

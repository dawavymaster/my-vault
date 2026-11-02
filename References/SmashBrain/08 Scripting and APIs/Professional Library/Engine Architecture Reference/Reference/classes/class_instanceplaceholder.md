---
title: "Godot 4.7 - InstancePlaceholder"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_instanceplaceholder.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_instanceplaceholder.rst) · [Unmodified local source](../../Source%20Files/classes/class_instanceplaceholder.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# InstancePlaceholder


**Inherits:** [Node](class_node.md) **<** [Object](class_object.md)

Placeholder for the root [Node](class_node.md) of a [PackedScene](class_packedscene.md).



## Description


Turning on the option **Load As Placeholder** for an instantiated scene in the editor causes it to be replaced by an **InstancePlaceholder** when running the game, this will not replace the node in the editor. This makes it possible to delay actually loading the scene until calling `create_instance()`. This is useful to avoid loading large scenes all at once by loading parts of it selectively.

**Note:** Like [Node](class_node.md), **InstancePlaceholder** does not have a transform. This causes any child nodes to be positioned relatively to the [Viewport](class_viewport.md) origin, rather than their parent as displayed in the editor. Replacing the placeholder with a scene with a transform will transform children relatively to their parent again.



## Methods




```text
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Node<class_Node>`             | :ref:`create_instance<class_InstancePlaceholder_method_create_instance>`\ (\ replace\: :ref:`bool<class_bool>` = false, custom_scene\: :ref:`PackedScene<class_PackedScene>` = null\ ) |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`String<class_String>`         | :ref:`get_instance_path<class_InstancePlaceholder_method_get_instance_path>`\ (\ ) |const|                                                                                             |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Dictionary<class_Dictionary>` | :ref:`get_stored_values<class_InstancePlaceholder_method_get_stored_values>`\ (\ with_order\: :ref:`bool<class_bool>` = false\ )                                                       |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Call this method to actually load in the node. The created node will be placed as a sibling *above* the **InstancePlaceholder** in the scene tree. The [Node](class_node.md)'s reference is also returned for convenience.

**Note:** `create_instance()` is not thread-safe. Use [Object.call_deferred()](class_object.md) if calling from a thread.


----




Gets the path to the [PackedScene](class_packedscene.md) resource file that is loaded by default when calling `create_instance()`. Not thread-safe. Use [Object.call_deferred()](class_object.md) if calling from a thread.


----




Returns the list of properties that will be applied to the node when `create_instance()` is called.

If `with_order` is `true`, a key named `.order` (note the leading period) is added to the dictionary. This `.order` key is an [Array](class_array.md) of [String](class_string.md) property names specifying the order in which properties will be applied (with index 0 being the first).

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node](class_node.md) · [Object](class_object.md) · [PackedScene](class_packedscene.md) · [Viewport](class_viewport.md) · [bool](class_bool.md) · [String](class_string.md) · [Dictionary](class_dictionary.md) · [Array](class_array.md)

---
title: "Godot 4.7 - VisualShaderNodeFrame"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_visualshadernodeframe.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_visualshadernodeframe.rst) · [Unmodified local source](../../Source%20Files/classes/class_visualshadernodeframe.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# VisualShaderNodeFrame


**Inherits:** [VisualShaderNodeResizableBase](https://docs.godotengine.org/en/4.7/classes/class_visualshadernoderesizablebase.html) **<** [VisualShaderNode](class_visualshadernode.md) **<** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

**Inherited By:** [VisualShaderNodeComment](https://docs.godotengine.org/en/4.7/classes/class_visualshadernodecomment.html)

A frame other visual shader nodes can be attached to for better organization.



## Description


A rectangular frame that can be used to group visual shader nodes together to improve organization.

Nodes attached to the frame will move with it when it is dragged and it can automatically resize to enclose all attached nodes.

Its title, description and color can be customized.



## Properties




```text
+-------------------------------------------------+------------------------------------------------------------------------------------+--------------------------------+
| :ref:`PackedInt32Array<class_PackedInt32Array>` | :ref:`attached_nodes<class_VisualShaderNodeFrame_property_attached_nodes>`         | ``PackedInt32Array()``         |
+-------------------------------------------------+------------------------------------------------------------------------------------+--------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`autoshrink<class_VisualShaderNodeFrame_property_autoshrink>`                 | ``true``                       |
+-------------------------------------------------+------------------------------------------------------------------------------------+--------------------------------+
| :ref:`Color<class_Color>`                       | :ref:`tint_color<class_VisualShaderNodeFrame_property_tint_color>`                 | ``Color(0.3, 0.3, 0.3, 0.75)`` |
+-------------------------------------------------+------------------------------------------------------------------------------------+--------------------------------+
| :ref:`bool<class_bool>`                         | :ref:`tint_color_enabled<class_VisualShaderNodeFrame_property_tint_color_enabled>` | ``false``                      |
+-------------------------------------------------+------------------------------------------------------------------------------------+--------------------------------+
| :ref:`String<class_String>`                     | :ref:`title<class_VisualShaderNodeFrame_property_title>`                           | ``"Title"``                    |
+-------------------------------------------------+------------------------------------------------------------------------------------+--------------------------------+
```




## Methods




```text
+--------+--------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`add_attached_node<class_VisualShaderNodeFrame_method_add_attached_node>`\ (\ node\: :ref:`int<class_int>`\ )       |
+--------+--------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`remove_attached_node<class_VisualShaderNodeFrame_method_remove_attached_node>`\ (\ node\: :ref:`int<class_int>`\ ) |
+--------+--------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_attached_nodes**\ (\ value\: [PackedInt32Array](class_packedint32array.md)\ )
- [PackedInt32Array](class_packedint32array.md) **get_attached_nodes**\ (\ )

The list of nodes attached to the frame.

**Note:** The returned array is *copied* and any changes to it will not update the original property value. See [PackedInt32Array](class_packedint32array.md) for more details.


----





- |void| **set_autoshrink_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_autoshrink_enabled**\ (\ )

If `true`, the frame will automatically resize to enclose all attached nodes.


----





- |void| **set_tint_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_tint_color**\ (\ )

The color of the frame when `tint_color_enabled` is `true`.


----





- |void| **set_tint_color_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_tint_color_enabled**\ (\ )

If `true`, the frame will be tinted with the color specified in `tint_color`.


----





- |void| **set_title**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_title**\ (\ )

The title of the node.


----



## Method Descriptions




|void| **add_attached_node**\ (\ node\: [int](class_int.md)\ ) `🔗`

Adds a node to the list of nodes attached to the frame. Should not be called directly, use the [VisualShader.attach_node_to_frame()](class_visualshader.md) method instead.


----



|void| **remove_attached_node**\ (\ node\: [int](class_int.md)\ ) `🔗`

Removes a node from the list of nodes attached to the frame. Should not be called directly, use the [VisualShader.detach_node_from_frame()](class_visualshader.md) method instead.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualShaderNode](class_visualshadernode.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [PackedInt32Array](class_packedint32array.md) · [bool](class_bool.md) · [Color](class_color.md) · [String](class_string.md) · [int](class_int.md) · [VisualShader](class_visualshader.md)

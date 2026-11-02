---
title: "Godot 4.7 - OpenXRRenderModel"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrrendermodel.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrrendermodel.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrrendermodel.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRRenderModel


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

This node will display an OpenXR render model.



## Description


This node will display an OpenXR render model by accessing the associated GLTF and processes all animation data (if supported by the XR runtime).

Render models were introduced to allow showing the correct model for the controller (or other device) the user has in hand, since the OpenXR action map does not provide information about the hardware used by the user. Note that while the controller (or device) can be somewhat inferred by the bound action map profile, this is a dangerous approach as the user may be using hardware not known at time of development and OpenXR will simply simulate an available interaction profile.



## Properties




```text
+-----------------------+--------------------------------------------------------------------+-----------+
| :ref:`RID<class_RID>` | :ref:`render_model<class_OpenXRRenderModel_property_render_model>` | ``RID()`` |
+-----------------------+--------------------------------------------------------------------+-----------+
```




## Methods




```text
+-----------------------------+--------------------------------------------------------------------------------------------+
| :ref:`String<class_String>` | :ref:`get_top_level_path<class_OpenXRRenderModel_method_get_top_level_path>`\ (\ ) |const| |
+-----------------------------+--------------------------------------------------------------------------------------------+
```



----



## Signals




**render_model_top_level_path_changed**\ (\ ) `🔗`

Emitted when the top level path of this render model has changed.


----



## Property Descriptions






- |void| **set_render_model**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_render_model**\ (\ )

The render model RID for the render model to load, as returned by [OpenXRRenderModelExtension.render_model_create()](class_openxrrendermodelextension.md) or [OpenXRRenderModelExtension.render_model_get_all()](class_openxrrendermodelextension.md).


----



## Method Descriptions





Returns the top level path related to this render model.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [RID](class_rid.md) · [String](class_string.md) · [OpenXRRenderModelExtension](class_openxrrendermodelextension.md)

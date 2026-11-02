---
title: "Godot 4.7 - OpenXRRenderModelManager"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrrendermodelmanager.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrrendermodelmanager.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrrendermodelmanager.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRRenderModelManager


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Helper node that will automatically manage displaying render models.



## Description


This helper node will automatically manage displaying render models. It will create new [OpenXRRenderModel](class_openxrrendermodel.md) nodes as controllers and other hand held devices are detected, and remove those nodes when they are deactivated.

**Note:** If you want more control over this logic you can alternatively call [OpenXRRenderModelExtension.render_model_get_all()](class_openxrrendermodelextension.md) to obtain a list of active render model ids and create [OpenXRRenderModel](class_openxrrendermodel.md) instances for each render model id provided.



## Properties




```text
+-----------------------------------------------------------------------------+---------------------------------------------------------------------------------------+--------+
| :ref:`String<class_String>`                                                 | :ref:`make_local_to_pose<class_OpenXRRenderModelManager_property_make_local_to_pose>` | ``""`` |
+-----------------------------------------------------------------------------+---------------------------------------------------------------------------------------+--------+
| :ref:`RenderModelTracker<enum_OpenXRRenderModelManager_RenderModelTracker>` | :ref:`tracker<class_OpenXRRenderModelManager_property_tracker>`                       | ``0``  |
+-----------------------------------------------------------------------------+---------------------------------------------------------------------------------------+--------+
```



----



## Signals




**render_model_added**\ (\ render_model\: [OpenXRRenderModel](class_openxrrendermodel.md)\ ) `🔗`

Emitted when a render model node is added as a child to this node.


----



**render_model_removed**\ (\ render_model\: [OpenXRRenderModel](class_openxrrendermodel.md)\ ) `🔗`

Emitted when a render model child node is about to be removed from this node.


----



## Enumerations




enum **RenderModelTracker**: `🔗`




All active render models are shown regardless of what tracker they relate to.




Only active render models are shown that are not related to any tracker we manage.




Only active render models are shown that are related to the left hand tracker.




Only active render models are shown that are related to the right hand tracker.


----



## Property Descriptions






- |void| **set_make_local_to_pose**\ (\ value\: [String](class_string.md)\ )
- [String](class_string.md) **get_make_local_to_pose**\ (\ )

Position render models local to this pose (this will adjust the position of the render models container node).


----





- |void| **set_tracker**\ (\ value\: `RenderModelTracker`\ )
- `RenderModelTracker` **get_tracker**\ (\ )

Limits render models to the specified tracker. Include: 0 = All render models, 1 = Render models not related to a tracker, 2 = Render models related to the left hand tracker, 3 = Render models related to the right hand tracker.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [OpenXRRenderModel](class_openxrrendermodel.md) · [OpenXRRenderModelExtension](class_openxrrendermodelextension.md) · [String](class_string.md)

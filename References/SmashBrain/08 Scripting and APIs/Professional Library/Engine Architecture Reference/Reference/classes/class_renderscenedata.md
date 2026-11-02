---
title: "Godot 4.7 - RenderSceneData"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_renderscenedata.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_renderscenedata.rst) · [Unmodified local source](../../Source%20Files/classes/class_renderscenedata.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RenderSceneData


**Inherits:** [Object](class_object.md)

**Inherited By:** [RenderSceneDataExtension](https://docs.godotengine.org/en/4.7/classes/class_renderscenedataextension.html), [RenderSceneDataRD](https://docs.godotengine.org/en/4.7/classes/class_renderscenedatard.html)

Abstract render data object, holds scene data related to rendering a single frame of a viewport.



## Description


Abstract scene data object, exists for the duration of rendering a single viewport. See also [RenderSceneDataRD](https://docs.godotengine.org/en/4.7/classes/class_renderscenedatard.html), [RenderData](https://docs.godotengine.org/en/4.7/classes/class_renderdata.html), and [RenderDataRD](https://docs.godotengine.org/en/4.7/classes/class_renderdatard.html).

**Note:** This is an internal rendering server object. Do not instantiate this class from a script.



## Methods




```text
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Projection<class_Projection>`   | :ref:`get_cam_projection<class_RenderSceneData_method_get_cam_projection>`\ (\ ) |const|                                 |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Transform3D<class_Transform3D>` | :ref:`get_cam_transform<class_RenderSceneData_method_get_cam_transform>`\ (\ ) |const|                                   |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`RID<class_RID>`                 | :ref:`get_uniform_buffer<class_RenderSceneData_method_get_uniform_buffer>`\ (\ ) |const|                                 |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`int<class_int>`                 | :ref:`get_view_count<class_RenderSceneData_method_get_view_count>`\ (\ ) |const|                                         |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector3<class_Vector3>`         | :ref:`get_view_eye_offset<class_RenderSceneData_method_get_view_eye_offset>`\ (\ view\: :ref:`int<class_int>`\ ) |const| |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
| :ref:`Projection<class_Projection>`   | :ref:`get_view_projection<class_RenderSceneData_method_get_view_projection>`\ (\ view\: :ref:`int<class_int>`\ ) |const| |
+---------------------------------------+--------------------------------------------------------------------------------------------------------------------------+
```



----



## Method Descriptions





Returns the camera projection used to render this frame.

**Note:** If more than one view is rendered, this will return a combined projection.


----




Returns the camera transform used to render this frame.

**Note:** If more than one view is rendered, this will return a centered transform.


----




Return the [RID](class_rid.md) of the uniform buffer containing the scene data as a UBO.


----




Returns the number of views being rendered.


----




Returns the eye offset per view used to render this frame. This is the offset between our camera transform and the eye transform.


----




Returns the view projection per view used to render this frame.

**Note:** If a single view is rendered, this returns the camera projection. If more than one view is rendered, this will return a projection for the given view including the eye offset.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Object](class_object.md) · [Projection](class_projection.md) · [Transform3D](class_transform3d.md) · [RID](class_rid.md) · [int](class_int.md) · [Vector3](class_vector3.md)

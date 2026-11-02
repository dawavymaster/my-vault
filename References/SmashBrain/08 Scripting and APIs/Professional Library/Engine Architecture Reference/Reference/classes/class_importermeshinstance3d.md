---
title: "Godot 4.7 - ImporterMeshInstance3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_importermeshinstance3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_importermeshinstance3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_importermeshinstance3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ImporterMeshInstance3D


**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)


	There is currently no description for this class. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!



## Properties




```text
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`ShadowCastingSetting<enum_GeometryInstance3D_ShadowCastingSetting>`       | :ref:`cast_shadow<class_ImporterMeshInstance3D_property_cast_shadow>`                                     | ``1``            |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`int<class_int>`                                                           | :ref:`layer_mask<class_ImporterMeshInstance3D_property_layer_mask>`                                       | ``1``            |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`ImporterMesh<class_ImporterMesh>`                                         | :ref:`mesh<class_ImporterMeshInstance3D_property_mesh>`                                                   |                  |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`NodePath<class_NodePath>`                                                 | :ref:`skeleton_path<class_ImporterMeshInstance3D_property_skeleton_path>`                                 | ``NodePath("")`` |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`Skin<class_Skin>`                                                         | :ref:`skin<class_ImporterMeshInstance3D_property_skin>`                                                   |                  |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_begin<class_ImporterMeshInstance3D_property_visibility_range_begin>`               | ``0.0``          |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_begin_margin<class_ImporterMeshInstance3D_property_visibility_range_begin_margin>` | ``0.0``          |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_end<class_ImporterMeshInstance3D_property_visibility_range_end>`                   | ``0.0``          |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`float<class_float>`                                                       | :ref:`visibility_range_end_margin<class_ImporterMeshInstance3D_property_visibility_range_end_margin>`     | ``0.0``          |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
| :ref:`VisibilityRangeFadeMode<enum_GeometryInstance3D_VisibilityRangeFadeMode>` | :ref:`visibility_range_fade_mode<class_ImporterMeshInstance3D_property_visibility_range_fade_mode>`       | ``0``            |
+---------------------------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+------------------+
```



----



## Property Descriptions






- |void| **set_cast_shadows_setting**\ (\ value\: [ShadowCastingSetting](class_geometryinstance3d.md)\ )
- [ShadowCastingSetting](class_geometryinstance3d.md) **get_cast_shadows_setting**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_layer_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_layer_mask**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_mesh**\ (\ value\: [ImporterMesh](class_importermesh.md)\ )
- [ImporterMesh](class_importermesh.md) **get_mesh**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_skeleton_path**\ (\ value\: [NodePath](class_nodepath.md)\ )
- [NodePath](class_nodepath.md) **get_skeleton_path**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_skin**\ (\ value\: [Skin](class_skin.md)\ )
- [Skin](class_skin.md) **get_skin**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_visibility_range_begin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_begin**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_visibility_range_begin_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_begin_margin**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_visibility_range_end**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_end**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_visibility_range_end_margin**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_visibility_range_end_margin**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!


----





- |void| **set_visibility_range_fade_mode**\ (\ value\: [VisibilityRangeFadeMode](class_geometryinstance3d.md)\ )
- [VisibilityRangeFadeMode](class_geometryinstance3d.md) **get_visibility_range_fade_mode**\ (\ )


	There is currently no description for this property. Please help us by [contributing one](https://contributing.godotengine.org/en/latest/documentation/class_reference.html)!

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [int](class_int.md) · [ImporterMesh](class_importermesh.md) · [NodePath](class_nodepath.md) · [Skin](class_skin.md) · [float](class_float.md)

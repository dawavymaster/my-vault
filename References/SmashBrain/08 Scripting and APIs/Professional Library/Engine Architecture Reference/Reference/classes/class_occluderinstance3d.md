---
title: "Godot 4.7 - OccluderInstance3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_occluderinstance3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_occluderinstance3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_occluderinstance3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OccluderInstance3D


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Provides occlusion culling for 3D nodes, which improves performance in closed areas.



## Description


Occlusion culling can improve rendering performance in closed/semi-open areas by hiding geometry that is occluded by other objects.

The occlusion culling system is mostly static. **OccluderInstance3D**\ s can be moved or hidden at run-time, but doing so will trigger a background recomputation that can take several frames. It is recommended to only move **OccluderInstance3D**\ s sporadically (e.g. for procedural generation purposes), rather than doing so every frame.

The occlusion culling system works by rendering the occluders on the CPU in parallel using [Embree](https://www.embree.org/), drawing the result to a low-resolution buffer then using this to cull 3D nodes individually. In the 3D editor, you can preview the occlusion culling buffer by choosing **Perspective > Display Advanced... > Occlusion Culling Buffer** in the top-left corner of the 3D viewport. The occlusion culling buffer quality can be adjusted in the Project Settings.

**Baking:** Select an **OccluderInstance3D** node, then use the **Bake Occluders** button at the top of the 3D editor. Only opaque materials will be taken into account; transparent materials (alpha-blended or alpha-tested) will be ignored by the occluder generation.

**Note:** Occlusion culling is only effective if [ProjectSettings.rendering/occlusion_culling/use_occlusion_culling](class_projectsettings.md) is `true`. Enabling occlusion culling has a cost on the CPU. Only enable occlusion culling if you actually plan to use it. Large open scenes with few or no objects blocking the view will generally not benefit much from occlusion culling. Large open scenes generally benefit more from mesh LOD and visibility ranges ([GeometryInstance3D.visibility_range_begin](class_geometryinstance3d.md) and [GeometryInstance3D.visibility_range_end](class_geometryinstance3d.md)) compared to occlusion culling.

**Note:** Due to memory constraints, occlusion culling is not supported by default in Web export templates. It can be enabled by compiling custom Web export templates with `module_raycast_enabled=yes`.



## Tutorials


- [Occlusion culling](../tutorials/3d/occlusion_culling.md)



## Properties




```text
+-------------------------------------+-----------------------------------------------------------------------------------------------------+----------------+
| :ref:`int<class_int>`               | :ref:`bake_mask<class_OccluderInstance3D_property_bake_mask>`                                       | ``4294967295`` |
+-------------------------------------+-----------------------------------------------------------------------------------------------------+----------------+
| :ref:`float<class_float>`           | :ref:`bake_simplification_distance<class_OccluderInstance3D_property_bake_simplification_distance>` | ``0.1``        |
+-------------------------------------+-----------------------------------------------------------------------------------------------------+----------------+
| :ref:`Occluder3D<class_Occluder3D>` | :ref:`occluder<class_OccluderInstance3D_property_occluder>`                                         |                |
+-------------------------------------+-----------------------------------------------------------------------------------------------------+----------------+
```




## Methods




```text
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>` | :ref:`get_bake_mask_value<class_OccluderInstance3D_method_get_bake_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`\ ) |const|                          |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void|                  | :ref:`set_bake_mask_value<class_OccluderInstance3D_method_set_bake_mask_value>`\ (\ layer_number\: :ref:`int<class_int>`, value\: :ref:`bool<class_bool>`\ ) |
+-------------------------+--------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_bake_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_bake_mask**\ (\ )

The visual layers to account for when baking for occluders. Only [MeshInstance3D](class_meshinstance3d.md)\ s whose [VisualInstance3D.layers](class_visualinstance3d.md) match with this `bake_mask` will be included in the generated occluder mesh. By default, all objects with *opaque* materials are taken into account for the occluder baking.

To improve performance and avoid artifacts, it is recommended to exclude dynamic objects, small objects and fixtures from the baking process by moving them to a separate visual layer and excluding this layer in `bake_mask`.


----





- |void| **set_bake_simplification_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_bake_simplification_distance**\ (\ )

The simplification distance to use for simplifying the generated occluder polygon (in 3D units). Higher values result in a less detailed occluder mesh, which improves performance but reduces culling accuracy.

The occluder geometry is rendered on the CPU, so it is important to keep its geometry as simple as possible. Since the buffer is rendered at a low resolution, less detailed occluder meshes generally still work well. The default value is fairly aggressive, so you may have to decrease it if you run into false negatives (objects being occluded even though they are visible by the camera). A value of `0.01` will act conservatively, and will keep geometry *perceptually* unaffected in the occlusion culling buffer. Depending on the scene, a value of `0.01` may still simplify the mesh noticeably compared to disabling simplification entirely.

Setting this to `0.0` disables simplification entirely, but vertices in the exact same position will still be merged. The mesh will also be re-indexed to reduce both the number of vertices and indices.

**Note:** This uses the [meshoptimizer](https://meshoptimizer.org/) library under the hood, similar to LOD generation.


----





- |void| **set_occluder**\ (\ value\: [Occluder3D](https://docs.godotengine.org/en/4.7/classes/class_occluder3d.html)\ )
- [Occluder3D](https://docs.godotengine.org/en/4.7/classes/class_occluder3d.html) **get_occluder**\ (\ )

The occluder resource for this **OccluderInstance3D**. You can generate an occluder resource by selecting an **OccluderInstance3D** node then using the **Bake Occluders** button at the top of the editor.

You can also draw your own 2D occluder polygon by adding a new [PolygonOccluder3D](class_polygonoccluder3d.md) resource to the `occluder` property in the Inspector.

Alternatively, you can select a primitive occluder to use: [QuadOccluder3D](https://docs.godotengine.org/en/4.7/classes/class_quadoccluder3d.html), [BoxOccluder3D](https://docs.godotengine.org/en/4.7/classes/class_boxoccluder3d.html) or [SphereOccluder3D](https://docs.godotengine.org/en/4.7/classes/class_sphereoccluder3d.html).


----



## Method Descriptions





Returns whether or not the specified layer of the `bake_mask` is enabled, given a `layer_number` between 1 and 32.


----



|void| **set_bake_mask_value**\ (\ layer_number\: [int](class_int.md), value\: [bool](class_bool.md)\ ) `🔗`

Based on `value`, enables or disables the specified layer in the `bake_mask`, given a `layer_number` between 1 and 32.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [ProjectSettings](class_projectsettings.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md) · [MeshInstance3D](class_meshinstance3d.md) · [PolygonOccluder3D](class_polygonoccluder3d.md) · [Occlusion culling](../tutorials/3d/occlusion_culling.md)

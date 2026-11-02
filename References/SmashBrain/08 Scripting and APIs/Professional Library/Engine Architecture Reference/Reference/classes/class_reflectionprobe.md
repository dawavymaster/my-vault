---
title: "Godot 4.7 - ReflectionProbe"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_reflectionprobe.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_reflectionprobe.rst) · [Unmodified local source](../../Source%20Files/classes/class_reflectionprobe.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# ReflectionProbe


**Inherits:** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Captures its surroundings to create fast, accurate reflections from a given point.



## Description


Captures its surroundings as a cubemap, and stores versions of it with increasing levels of blur to simulate different material roughnesses.

The **ReflectionProbe** is used to create high-quality reflections at a low performance cost (when `update_mode` is `UPDATE_ONCE`). **ReflectionProbe**\ s can be blended together and with the rest of the scene smoothly. **ReflectionProbe**\ s can also be combined with [VoxelGI](class_voxelgi.md), SDFGI ([Environment.sdfgi_enabled](class_environment.md)) and screen-space reflections ([Environment.ssr_enabled](class_environment.md)) to get more accurate reflections in specific areas. **ReflectionProbe**\ s render all objects within their `cull_mask`, so updating them can be quite expensive. It is best to update them once with the important static objects and then leave them as-is.

**Note:** Unlike [VoxelGI](class_voxelgi.md) and SDFGI, **ReflectionProbe**\ s only source their environment from a [WorldEnvironment](class_worldenvironment.md) node. If you specify an [Environment](class_environment.md) resource within a [Camera3D](class_camera3d.md) node, it will be ignored by the **ReflectionProbe**. This can lead to incorrect lighting within the **ReflectionProbe**.

**Note:** When using the Mobile rendering method, only `8` reflection probes can be displayed on each mesh resource, while the Compatibility rendering method only supports up to `2` reflection probes on each mesh. Attempting to display more than `8` reflection probes on a single mesh resource using the Mobile renderer will result in reflection probes flickering in and out as the camera moves, while the Compatibility renderer will not render any additional probes if more than `2` reflection probes are being used.

**Note:** When using the Mobile rendering method, reflection probes will only correctly affect meshes whose visibility AABB intersects with the reflection probe's AABB. If using a shader to deform the mesh in a way that makes it go outside its AABB, [GeometryInstance3D.extra_cull_margin](class_geometryinstance3d.md) must be increased on the mesh. Otherwise, the reflection probe may not be visible on the mesh.



## Tutorials


- [Reflection probes](../tutorials/3d/global_illumination/reflection_probes.md)



## Properties




```text
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`Color<class_Color>`                            | :ref:`ambient_color<class_ReflectionProbe_property_ambient_color>`               | ``Color(0, 0, 0, 1)``   |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                            | :ref:`ambient_color_energy<class_ReflectionProbe_property_ambient_color_energy>` | ``1.0``                 |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`AmbientMode<enum_ReflectionProbe_AmbientMode>` | :ref:`ambient_mode<class_ReflectionProbe_property_ambient_mode>`                 | ``1``                   |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                            | :ref:`blend_distance<class_ReflectionProbe_property_blend_distance>`             | ``1.0``                 |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                              | :ref:`box_projection<class_ReflectionProbe_property_box_projection>`             | ``false``               |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                | :ref:`cull_mask<class_ReflectionProbe_property_cull_mask>`                       | ``1048575``             |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                              | :ref:`enable_shadows<class_ReflectionProbe_property_enable_shadows>`             | ``false``               |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                            | :ref:`intensity<class_ReflectionProbe_property_intensity>`                       | ``1.0``                 |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`bool<class_bool>`                              | :ref:`interior<class_ReflectionProbe_property_interior>`                         | ``false``               |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                            | :ref:`max_distance<class_ReflectionProbe_property_max_distance>`                 | ``0.0``                 |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`float<class_float>`                            | :ref:`mesh_lod_threshold<class_ReflectionProbe_property_mesh_lod_threshold>`     | ``1.0``                 |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                        | :ref:`origin_offset<class_ReflectionProbe_property_origin_offset>`               | ``Vector3(0, 0, 0)``    |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`int<class_int>`                                | :ref:`reflection_mask<class_ReflectionProbe_property_reflection_mask>`           | ``1048575``             |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`Vector3<class_Vector3>`                        | :ref:`size<class_ReflectionProbe_property_size>`                                 | ``Vector3(20, 20, 20)`` |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
| :ref:`UpdateMode<enum_ReflectionProbe_UpdateMode>`   | :ref:`update_mode<class_ReflectionProbe_property_update_mode>`                   | ``0``                   |
+------------------------------------------------------+----------------------------------------------------------------------------------+-------------------------+
```



----



## Enumerations




enum **UpdateMode**: `🔗`




Update the probe once on the next frame (recommended for most objects). The corresponding radiance map will be generated over the following six frames. This takes more time to update than `UPDATE_ALWAYS`, but it has a lower performance cost and can result in higher-quality reflections. The ReflectionProbe is updated when its transform changes, but not when nearby geometry changes. You can force a **ReflectionProbe** update by moving the **ReflectionProbe** slightly in any direction.




Update the probe every frame. This provides better results for fast-moving dynamic objects (such as cars). However, it has a significant performance cost. Due to the cost, it's recommended to only use one ReflectionProbe with `UPDATE_ALWAYS` at most per scene. For all other use cases, use `UPDATE_ONCE`.


----



enum **AmbientMode**: `🔗`




Do not apply any ambient lighting inside the **ReflectionProbe**'s box defined by its `size`.




Apply automatically-sourced environment lighting inside the **ReflectionProbe**'s box defined by its `size`.




Apply custom ambient lighting inside the **ReflectionProbe**'s box defined by its `size`. See `ambient_color` and `ambient_color_energy`.


----



## Property Descriptions






- |void| **set_ambient_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_ambient_color**\ (\ )

The custom ambient color to use within the **ReflectionProbe**'s box defined by its `size`. Only effective if `ambient_mode` is `AMBIENT_COLOR`.


----





- |void| **set_ambient_color_energy**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_ambient_color_energy**\ (\ )

The custom ambient color energy to use within the **ReflectionProbe**'s box defined by its `size`. Only effective if `ambient_mode` is `AMBIENT_COLOR`.


----





- |void| **set_ambient_mode**\ (\ value\: `AmbientMode`\ )
- `AmbientMode` **get_ambient_mode**\ (\ )

The ambient color to use within the **ReflectionProbe**'s box defined by its `size`. The ambient color will smoothly blend with other **ReflectionProbe**\ s and the rest of the scene (outside the **ReflectionProbe**'s box defined by its `size`).


----





- |void| **set_blend_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_blend_distance**\ (\ )

Defines the distance in meters over which a probe blends into the scene.


----





- |void| **set_enable_box_projection**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_box_projection_enabled**\ (\ )

If `true`, enables box projection. This makes reflections look more correct in rectangle-shaped rooms by offsetting the reflection center depending on the camera's location.

**Note:** To better fit rectangle-shaped rooms that are not aligned to the grid, you can rotate the **ReflectionProbe** node.


----





- |void| **set_cull_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_cull_mask**\ (\ )

Sets the cull mask which determines what objects are drawn by this probe. Every [VisualInstance3D](class_visualinstance3d.md) with a layer included in this cull mask will be rendered by the probe. It is best to only include large objects which are likely to take up a lot of space in the reflection in order to save on rendering cost.

This can also be used to prevent an object from reflecting upon itself (for instance, a **ReflectionProbe** centered on a vehicle).


----





- |void| **set_enable_shadows**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **are_shadows_enabled**\ (\ )

If `true`, computes shadows in the reflection probe. This makes the reflection probe slower to render; you may want to disable this if using the `UPDATE_ALWAYS` `update_mode`.


----





- |void| **set_intensity**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_intensity**\ (\ )

Defines the reflection intensity. Intensity modulates the strength of the reflection.


----





- |void| **set_as_interior**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_set_as_interior**\ (\ )

If `true`, reflections will ignore sky contribution.


----





- |void| **set_max_distance**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_distance**\ (\ )

The maximum distance away from the **ReflectionProbe** an object can be before it is culled. Decrease this to improve performance, especially when using the `UPDATE_ALWAYS` `update_mode`.

**Note:** The maximum reflection distance is always at least equal to the probe's extents. This means that decreasing `max_distance` will not always cull objects from reflections, especially if the reflection probe's box defined by its `size` is already large.


----





- |void| **set_mesh_lod_threshold**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_mesh_lod_threshold**\ (\ )

The automatic LOD bias to use for meshes rendered within the **ReflectionProbe** (this is analog to [Viewport.mesh_lod_threshold](class_viewport.md)). Higher values will use less detailed versions of meshes that have LOD variations generated. If set to `0.0`, automatic LOD is disabled. Increase `mesh_lod_threshold` to improve performance at the cost of geometry detail, especially when using the `UPDATE_ALWAYS` `update_mode`.

**Note:** `mesh_lod_threshold` does not affect [GeometryInstance3D](class_geometryinstance3d.md) visibility ranges (also known as "manual" LOD or hierarchical LOD).


----





- |void| **set_origin_offset**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_origin_offset**\ (\ )

Sets the origin offset to be used when this **ReflectionProbe** is in `box_projection` mode. This can be set to a non-zero value to ensure a reflection fits a rectangle-shaped room, while reducing the number of objects that "get in the way" of the reflection.


----





- |void| **set_reflection_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_reflection_mask**\ (\ )

Sets the reflection mask which determines what objects have reflections applied from this probe. Every [VisualInstance3D](class_visualinstance3d.md) with a layer included in this reflection mask will have reflections applied from this probe. See also `cull_mask`, which can be used to exclude objects from appearing in the reflection while still making them affected by the **ReflectionProbe**.


----





- |void| **set_size**\ (\ value\: [Vector3](class_vector3.md)\ )
- [Vector3](class_vector3.md) **get_size**\ (\ )

The size of the reflection probe. The larger the size, the more space covered by the probe, which will lower the perceived resolution. It is best to keep the size only as large as you need it.

**Note:** To better fit areas that are not aligned to the grid, you can rotate the **ReflectionProbe** node.


----





- |void| **set_update_mode**\ (\ value\: `UpdateMode`\ )
- `UpdateMode` **get_update_mode**\ (\ )

Sets how frequently the **ReflectionProbe** is updated. Can be `UPDATE_ONCE` or `UPDATE_ALWAYS`.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [VoxelGI](class_voxelgi.md) · [Environment](class_environment.md) · [WorldEnvironment](class_worldenvironment.md) · [Camera3D](class_camera3d.md) · [GeometryInstance3D](class_geometryinstance3d.md) · [Color](class_color.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md) · [Vector3](class_vector3.md) · [Viewport](class_viewport.md) · [Reflection probes](../tutorials/3d/global_illumination/reflection_probes.md)

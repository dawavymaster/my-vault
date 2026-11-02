---
title: "Godot 4.7 - DirectionalLight3D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_directionallight3d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_directionallight3d.rst) · [Unmodified local source](../../Source%20Files/classes/class_directionallight3d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# DirectionalLight3D


**Inherits:** [Light3D](class_light3d.md) **<** [VisualInstance3D](class_visualinstance3d.md) **<** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

Directional light from a distance, as from the Sun.



## Description


A directional light is a type of [Light3D](class_light3d.md) node that models an infinite number of parallel rays covering the entire scene. It is used for lights with strong intensity that are located far away from the scene to model sunlight or moonlight.

Light is emitted in the -Z direction of the node's global basis. For an unrotated light, this means that the light is emitted forwards, illuminating the front side of a 3D model (see [Vector3.FORWARD](class_vector3.md) and [Vector3.MODEL_FRONT](class_vector3.md)). The position of the node is ignored; only the basis is used to determine light direction.



## Tutorials


- `3D lights and shadows <../tutorials/3d/lights_and_shadows.html#directional-light>`__

- [Faking global illumination](../tutorials/3d/global_illumination/faking_global_illumination.md)



## Properties




```text
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                               | :ref:`directional_shadow_blend_splits<class_DirectionalLight3D_property_directional_shadow_blend_splits>` | ``false`` |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`directional_shadow_fade_start<class_DirectionalLight3D_property_directional_shadow_fade_start>`     | ``0.8``   |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`directional_shadow_max_distance<class_DirectionalLight3D_property_directional_shadow_max_distance>` | ``100.0`` |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`ShadowMode<enum_DirectionalLight3D_ShadowMode>` | :ref:`directional_shadow_mode<class_DirectionalLight3D_property_directional_shadow_mode>`                 | ``2``     |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`directional_shadow_pancake_size<class_DirectionalLight3D_property_directional_shadow_pancake_size>` | ``20.0``  |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`directional_shadow_split_1<class_DirectionalLight3D_property_directional_shadow_split_1>`           | ``0.1``   |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`directional_shadow_split_2<class_DirectionalLight3D_property_directional_shadow_split_2>`           | ``0.2``   |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                             | :ref:`directional_shadow_split_3<class_DirectionalLight3D_property_directional_shadow_split_3>`           | ``0.5``   |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`SkyMode<enum_DirectionalLight3D_SkyMode>`       | :ref:`sky_mode<class_DirectionalLight3D_property_sky_mode>`                                               | ``0``     |
+-------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
```



----



## Enumerations




enum **ShadowMode**: `🔗`




Renders the entire scene's shadow map from an orthogonal point of view. This is the fastest directional shadow mode. May result in blurrier shadows on close objects.




Splits the view frustum in 2 areas, each with its own shadow map. This shadow mode is a compromise between `SHADOW_ORTHOGONAL` and `SHADOW_PARALLEL_4_SPLITS` in terms of performance.




Splits the view frustum in 4 areas, each with its own shadow map. This is the slowest directional shadow mode.


----



enum **SkyMode**: `🔗`




Makes the light visible in both scene lighting and sky rendering.




Makes the light visible in scene lighting only (including direct lighting and global illumination). When using this mode, the light will not be visible from sky shaders.




Makes the light visible to sky shaders only. When using this mode the light will not cast light into the scene (either through direct lighting or through global illumination), but can be accessed through sky shaders. This can be useful, for example, when you want to control sky effects without illuminating the scene (during a night cycle, for example).


----



## Property Descriptions






- |void| **set_blend_splits**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_blend_splits_enabled**\ (\ )

If `true`, shadow detail is sacrificed in exchange for smoother transitions between splits. Enabling shadow blend splitting also has a moderate performance cost. This is ignored when `directional_shadow_mode` is `SHADOW_ORTHOGONAL`.


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

Proportion of `directional_shadow_max_distance` at which point the shadow starts to fade. At `directional_shadow_max_distance`, the shadow will disappear. The default value is a balance between smooth fading and distant shadow visibility. If the camera moves fast and the `directional_shadow_max_distance` is low, consider lowering `directional_shadow_fade_start` below `0.8` to make shadow transitions less noticeable. On the other hand, if you tuned `directional_shadow_max_distance` to cover the entire scene, you can set `directional_shadow_fade_start` to `1.0` to prevent the shadow from fading in the distance (it will suddenly cut off instead).


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

The maximum distance for shadow splits. Increasing this value will make directional shadows visible from further away, at the cost of lower overall shadow detail and performance (since more objects need to be included in the directional shadow rendering).


----





- |void| **set_shadow_mode**\ (\ value\: `ShadowMode`\ )
- `ShadowMode` **get_shadow_mode**\ (\ )

The light's shadow rendering algorithm.


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

Sets the size of the directional shadow pancake. The pancake offsets the start of the shadow's camera frustum to provide a higher effective depth resolution for the shadow. However, a high pancake size can cause artifacts in the shadows of large objects that are close to the edge of the frustum. Reducing the pancake size can help. Setting the size to `0` turns off the pancaking effect.


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

The distance from camera to shadow split 1. Relative to `directional_shadow_max_distance`. Only used when `directional_shadow_mode` is `SHADOW_PARALLEL_2_SPLITS` or `SHADOW_PARALLEL_4_SPLITS`.


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

The distance from shadow split 1 to split 2. Relative to `directional_shadow_max_distance`. Only used when `directional_shadow_mode` is `SHADOW_PARALLEL_4_SPLITS`.


----





- |void| **set_param**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_param**\ (\ )

The distance from shadow split 2 to split 3. Relative to `directional_shadow_max_distance`. Only used when `directional_shadow_mode` is `SHADOW_PARALLEL_4_SPLITS`.


----





- |void| **set_sky_mode**\ (\ value\: `SkyMode`\ )
- `SkyMode` **get_sky_mode**\ (\ )

Whether this **DirectionalLight3D** is visible in the sky, in the scene, or both in the sky and in the scene.

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Light3D](class_light3d.md) · [VisualInstance3D](class_visualinstance3d.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [Vector3](class_vector3.md) · [bool](class_bool.md) · [float](class_float.md) · [Faking global illumination](../tutorials/3d/global_illumination/faking_global_illumination.md)

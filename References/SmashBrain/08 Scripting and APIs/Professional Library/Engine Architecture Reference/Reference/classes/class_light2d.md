---
title: "Godot 4.7 - Light2D"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "rendering-and-vfx"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_light2d.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_light2d.rst) · [Unmodified local source](../../Source%20Files/classes/class_light2d.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# Light2D


**Inherits:** [Node2D](class_node2d.md) **<** [CanvasItem](class_canvasitem.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [DirectionalLight2D](class_directionallight2d.md), [PointLight2D](https://docs.godotengine.org/en/4.7/classes/class_pointlight2d.html)

Casts light in a 2D environment.



## Description


Casts light in a 2D environment. A light is defined as a color, an energy value, a mode (see constants), and various other parameters (range and shadows-related).



## Tutorials


- [2D lights and shadows](../tutorials/2d/2d_lights_and_shadows.md)



## Properties




```text
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`BlendMode<enum_Light2D_BlendMode>`       | :ref:`blend_mode<class_Light2D_property_blend_mode>`                       | ``0``                 |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`                      | :ref:`color<class_Light2D_property_color>`                                 | ``Color(1, 1, 1, 1)`` |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                        | :ref:`editor_only<class_Light2D_property_editor_only>`                     | ``false``             |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                        | :ref:`enabled<class_Light2D_property_enabled>`                             | ``true``              |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                      | :ref:`energy<class_Light2D_property_energy>`                               | ``1.0``               |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                          | :ref:`range_item_cull_mask<class_Light2D_property_range_item_cull_mask>`   | ``1``                 |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                          | :ref:`range_layer_max<class_Light2D_property_range_layer_max>`             | ``0``                 |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                          | :ref:`range_layer_min<class_Light2D_property_range_layer_min>`             | ``0``                 |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                          | :ref:`range_z_max<class_Light2D_property_range_z_max>`                     | ``1024``              |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                          | :ref:`range_z_min<class_Light2D_property_range_z_min>`                     | ``-1024``             |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`Color<class_Color>`                      | :ref:`shadow_color<class_Light2D_property_shadow_color>`                   | ``Color(0, 0, 0, 0)`` |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`bool<class_bool>`                        | :ref:`shadow_enabled<class_Light2D_property_shadow_enabled>`               | ``false``             |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`ShadowFilter<enum_Light2D_ShadowFilter>` | :ref:`shadow_filter<class_Light2D_property_shadow_filter>`                 | ``0``                 |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`float<class_float>`                      | :ref:`shadow_filter_smooth<class_Light2D_property_shadow_filter_smooth>`   | ``0.0``               |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
| :ref:`int<class_int>`                          | :ref:`shadow_item_cull_mask<class_Light2D_property_shadow_item_cull_mask>` | ``1``                 |
+------------------------------------------------+----------------------------------------------------------------------------+-----------------------+
```




## Methods




```text
+---------------------------+----------------------------------------------------------------------------------------------+
| :ref:`float<class_float>` | :ref:`get_height<class_Light2D_method_get_height>`\ (\ ) |const|                             |
+---------------------------+----------------------------------------------------------------------------------------------+
| |void|                    | :ref:`set_height<class_Light2D_method_set_height>`\ (\ height\: :ref:`float<class_float>`\ ) |
+---------------------------+----------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **ShadowFilter**: `🔗`




No filter applies to the shadow map. This provides hard shadow edges and is the fastest to render. See `shadow_filter`.




Percentage closer filtering (5 samples) applies to the shadow map. This is slower compared to hard shadow rendering. See `shadow_filter`.




Percentage closer filtering (13 samples) applies to the shadow map. This is the slowest shadow filtering mode, and should be used sparingly. See `shadow_filter`.


----



enum **BlendMode**: `🔗`




Adds the value of pixels corresponding to the Light2D to the values of pixels under it. This is the common behavior of a light.




Subtracts the value of pixels corresponding to the Light2D to the values of pixels under it, resulting in inversed light effect.




Mix the value of pixels corresponding to the Light2D to the values of pixels under it by linear interpolation.


----



## Property Descriptions






- |void| **set_blend_mode**\ (\ value\: `BlendMode`\ )
- `BlendMode` **get_blend_mode**\ (\ )

The Light2D's blend mode.


----





- |void| **set_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_color**\ (\ )

The Light2D's [Color](class_color.md).


----





- |void| **set_editor_only**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_editor_only**\ (\ )

If `true`, Light2D will only appear when editing the scene.


----





- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_enabled**\ (\ )

If `true`, Light2D will emit light.


----





- |void| **set_energy**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_energy**\ (\ )

The Light2D's energy value. The larger the value, the stronger the light.


----





- |void| **set_item_cull_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_item_cull_mask**\ (\ )

The layer mask. Only objects with a matching [CanvasItem.light_mask](class_canvasitem.md) will be affected by the Light2D. See also `shadow_item_cull_mask`, which affects which objects can cast shadows.

**Note:** `range_item_cull_mask` is ignored by [DirectionalLight2D](class_directionallight2d.md), which will always light a 2D node regardless of the 2D node's [CanvasItem.light_mask](class_canvasitem.md).


----





- |void| **set_layer_range_max**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_layer_range_max**\ (\ )

Maximum layer value of objects that are affected by the Light2D.


----





- |void| **set_layer_range_min**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_layer_range_min**\ (\ )

Minimum layer value of objects that are affected by the Light2D.


----





- |void| **set_z_range_max**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_z_range_max**\ (\ )

Maximum `z` value of objects that are affected by the Light2D.


----





- |void| **set_z_range_min**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_z_range_min**\ (\ )

Minimum `z` value of objects that are affected by the Light2D.


----





- |void| **set_shadow_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_shadow_color**\ (\ )



----





- |void| **set_shadow_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_shadow_enabled**\ (\ )

If `true`, the Light2D will cast shadows.


----





- |void| **set_shadow_filter**\ (\ value\: `ShadowFilter`\ )
- `ShadowFilter` **get_shadow_filter**\ (\ )

Shadow filter type.


----





- |void| **set_shadow_smooth**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_shadow_smooth**\ (\ )

Smoothing value for shadows. Higher values will result in softer shadows, at the cost of visible streaks that can appear in shadow rendering. `shadow_filter_smooth` only has an effect if `shadow_filter` is `SHADOW_FILTER_PCF5` or `SHADOW_FILTER_PCF13`.


----





- |void| **set_item_shadow_cull_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_item_shadow_cull_mask**\ (\ )

The shadow mask. Used with [LightOccluder2D](https://docs.godotengine.org/en/4.7/classes/class_lightoccluder2d.html) to cast shadows. Only occluders with a matching [CanvasItem.light_mask](class_canvasitem.md) will cast shadows. See also `range_item_cull_mask`, which affects which objects can *receive* the light.


----



## Method Descriptions





Returns the light's height, which is used in 2D normal mapping. See [PointLight2D.height](https://docs.godotengine.org/en/4.7/classes/class_pointlight2d.html) and [DirectionalLight2D.height](class_directionallight2d.md).


----



|void| **set_height**\ (\ height\: [float](class_float.md)\ ) `🔗`

Sets the light's height, which is used in 2D normal mapping. See [PointLight2D.height](https://docs.godotengine.org/en/4.7/classes/class_pointlight2d.html) and [DirectionalLight2D.height](class_directionallight2d.md).

Related: [Rendering and VFX hub](../../Topic%20Hubs/Rendering%20and%20VFX.md) · [Library index](../../INDEX.md) · [Node2D](class_node2d.md) · [CanvasItem](class_canvasitem.md) · [Node](class_node.md) · [Object](class_object.md) · [DirectionalLight2D](class_directionallight2d.md) · [Color](class_color.md) · [bool](class_bool.md) · [float](class_float.md) · [int](class_int.md) · [2D lights and shadows](../tutorials/2d/2d_lights_and_shadows.md)

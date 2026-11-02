---
title: "Godot 4.7 - CompositorEffect"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_compositoreffect.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_compositoreffect.rst) · [Unmodified local source](../../Source%20Files/classes/class_compositoreffect.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# CompositorEffect


**Experimental:** The implementation may change as more of the rendering internals are exposed over time.

**Inherits:** [Resource](class_resource.md) **<** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

This resource allows for creating a custom rendering effect.



## Description


This resource defines a custom rendering effect that can be applied to [Viewport](class_viewport.md)\ s through the viewports' [Environment](class_environment.md). You can implement a callback that is called during rendering at a given stage of the rendering pipeline and allows you to insert additional passes. Note that this callback happens on the rendering thread. CompositorEffect is an abstract base class and must be extended to implement specific rendering logic.



## Tutorials


- [The Compositor](../tutorials/rendering/compositor.md)



## Properties




```text
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`access_resolved_color<class_CompositorEffect_property_access_resolved_color>`     |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`access_resolved_depth<class_CompositorEffect_property_access_resolved_depth>`     |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`EffectCallbackType<enum_CompositorEffect_EffectCallbackType>` | :ref:`effect_callback_type<class_CompositorEffect_property_effect_callback_type>`       |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`enabled<class_CompositorEffect_property_enabled>`                                 |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`needs_motion_vectors<class_CompositorEffect_property_needs_motion_vectors>`       |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`needs_normal_roughness<class_CompositorEffect_property_needs_normal_roughness>`   |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`                                             | :ref:`needs_separate_specular<class_CompositorEffect_property_needs_separate_specular>` |
+---------------------------------------------------------------------+-----------------------------------------------------------------------------------------+
```




## Methods




```text
+--------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| |void| | :ref:`_render_callback<class_CompositorEffect_private_method__render_callback>`\ (\ effect_callback_type\: :ref:`int<class_int>`, render_data\: :ref:`RenderData<class_RenderData>`\ ) |virtual| |
+--------+--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **EffectCallbackType**: `🔗`




The callback is called before our opaque rendering pass, but after depth prepass (if applicable).




The callback is called after our opaque rendering pass, but before our sky is rendered.




The callback is called after our sky is rendered, but before our back buffers are created (and if enabled, before subsurface scattering and/or screen space reflections).




The callback is called before our transparent rendering pass, but after our sky is rendered and we've created our back buffers.




The callback is called after our transparent rendering pass, but before any built-in post-processing effects and output to our render target.




Represents the size of the `EffectCallbackType` enum.


----



## Property Descriptions






- |void| **set_access_resolved_color**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_access_resolved_color**\ (\ )

If `true` and MSAA is enabled, this will trigger a color buffer resolve before the effect is run.

**Note:** In `_render_callback()`, to access the resolved buffer use:


```text
var render_scene_buffers = render_data.get_render_scene_buffers()
var color_buffer = render_scene_buffers.get_texture("render_buffers", "color")
```


----





- |void| **set_access_resolved_depth**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_access_resolved_depth**\ (\ )

If `true` and MSAA is enabled, this will trigger a depth buffer resolve before the effect is run.

**Note:** In `_render_callback()`, to access the resolved buffer use:


```text
var render_scene_buffers = render_data.get_render_scene_buffers()
var depth_buffer = render_scene_buffers.get_texture("render_buffers", "depth")
```


----





- |void| **set_effect_callback_type**\ (\ value\: `EffectCallbackType`\ )
- `EffectCallbackType` **get_effect_callback_type**\ (\ )

The type of effect that is implemented, determines at what stage of rendering the callback is called.


----





- |void| **set_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enabled**\ (\ )

If `true` this rendering effect is applied to any viewport it is added to.


----





- |void| **set_needs_motion_vectors**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_needs_motion_vectors**\ (\ )

If `true` this triggers motion vectors being calculated during the opaque render state.

**Note:** In `_render_callback()`, to access the motion vector buffer use:


```text
var render_scene_buffers = render_data.get_render_scene_buffers()
var motion_buffer = render_scene_buffers.get_velocity_texture()
```


----





- |void| **set_needs_normal_roughness**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_needs_normal_roughness**\ (\ )

If `true` this triggers normal and roughness data to be output during our depth pre-pass, only applicable for the Forward+ renderer.

**Note:** In `_render_callback()`, to access the roughness buffer use:


```text
var render_scene_buffers = render_data.get_render_scene_buffers()
var roughness_buffer = render_scene_buffers.get_texture("forward_clustered", "normal_roughness")
```

The raw normal and roughness buffer is stored in an optimized format, different than the one available in Spatial shaders. When sampling the buffer, a conversion function must be applied. Use this function, copied from [here](https://github.com/godotengine/godot/blob/da5f39889f155658cef7f7ec3cc1abb94e17d815/servers/rendering/renderer_rd/shaders/forward_clustered/scene_forward_clustered_inc.glsl#L334-L341):


```text
vec4 normal_roughness_compatibility(vec4 p_normal_roughness) {
    float roughness = p_normal_roughness.w;
    if (roughness > 0.5) {
        roughness = 1.0 - roughness;
    }
    roughness /= (127.0 / 255.0);
    return vec4(normalize(p_normal_roughness.xyz * 2.0 - 1.0) * 0.5 + 0.5, roughness);
}
```


----





- |void| **set_needs_separate_specular**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_needs_separate_specular**\ (\ )

If `true` this triggers specular data being rendered to a separate buffer and combined after effects have been applied, only applicable for the Forward+ renderer.


----



## Method Descriptions




|void| **_render_callback**\ (\ effect_callback_type\: [int](class_int.md), render_data\: [RenderData](https://docs.godotengine.org/en/4.7/classes/class_renderdata.html)\ ) |virtual| `🔗`

Implement this function with your custom rendering code. `effect_callback_type` should always match the effect callback type you've specified in `effect_callback_type`. `render_data` provides access to the rendering state, it is only valid during rendering and should not be stored.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Resource](class_resource.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [Viewport](class_viewport.md) · [Environment](class_environment.md) · [bool](class_bool.md) · [int](class_int.md) · [The Compositor](../tutorials/rendering/compositor.md)

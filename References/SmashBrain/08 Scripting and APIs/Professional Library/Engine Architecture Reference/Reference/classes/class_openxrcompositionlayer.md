---
title: "Godot 4.7 - OpenXRCompositionLayer"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_openxrcompositionlayer.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_openxrcompositionlayer.rst) · [Unmodified local source](../../Source%20Files/classes/class_openxrcompositionlayer.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# OpenXRCompositionLayer


**Experimental:** This class may be changed or removed in future versions.

**Inherits:** [Node3D](class_node3d.md) **<** [Node](class_node.md) **<** [Object](class_object.md)

**Inherited By:** [OpenXRCompositionLayerCylinder](https://docs.godotengine.org/en/4.7/classes/class_openxrcompositionlayercylinder.html), [OpenXRCompositionLayerEquirect](https://docs.godotengine.org/en/4.7/classes/class_openxrcompositionlayerequirect.html), [OpenXRCompositionLayerQuad](https://docs.godotengine.org/en/4.7/classes/class_openxrcompositionlayerquad.html)

The parent class of all OpenXR composition layer nodes.



## Description


Composition layers allow 2D viewports to be displayed inside of the headset by the XR compositor through special projections that retain their quality. This allows for rendering clear text while keeping the layer at a native resolution.

**Note:** If the OpenXR runtime doesn't support the given composition layer type, a fallback mesh can be generated with a [ViewportTexture](class_viewporttexture.md), in order to emulate the composition layer.



## Properties




```text
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`alpha_blend<class_OpenXRCompositionLayer_property_alpha_blend>`                                         | ``false``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Vector2i<class_Vector2i>`                                 | :ref:`android_surface_size<class_OpenXRCompositionLayer_property_android_surface_size>`                       | ``Vector2i(1024, 1024)`` |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`enable_hole_punch<class_OpenXRCompositionLayer_property_enable_hole_punch>`                             | ``false``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`EyeVisibility<enum_OpenXRCompositionLayer_EyeVisibility>` | :ref:`eye_visibility<class_OpenXRCompositionLayer_property_eye_visibility>`                                   | ``0``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`SubViewport<class_SubViewport>`                           | :ref:`layer_viewport<class_OpenXRCompositionLayer_property_layer_viewport>`                                   |                          |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`protected_content<class_OpenXRCompositionLayer_property_protected_content>`                             | ``false``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`int<class_int>`                                           | :ref:`sort_order<class_OpenXRCompositionLayer_property_sort_order>`                                           | ``1``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Swizzle<enum_OpenXRCompositionLayer_Swizzle>`             | :ref:`swapchain_state_alpha_swizzle<class_OpenXRCompositionLayer_property_swapchain_state_alpha_swizzle>`     | ``3``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Swizzle<enum_OpenXRCompositionLayer_Swizzle>`             | :ref:`swapchain_state_blue_swizzle<class_OpenXRCompositionLayer_property_swapchain_state_blue_swizzle>`       | ``2``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Color<class_Color>`                                       | :ref:`swapchain_state_border_color<class_OpenXRCompositionLayer_property_swapchain_state_border_color>`       | ``Color(0, 0, 0, 0)``    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Swizzle<enum_OpenXRCompositionLayer_Swizzle>`             | :ref:`swapchain_state_green_swizzle<class_OpenXRCompositionLayer_property_swapchain_state_green_swizzle>`     | ``1``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Wrap<enum_OpenXRCompositionLayer_Wrap>`                   | :ref:`swapchain_state_horizontal_wrap<class_OpenXRCompositionLayer_property_swapchain_state_horizontal_wrap>` | ``0``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Filter<enum_OpenXRCompositionLayer_Filter>`               | :ref:`swapchain_state_mag_filter<class_OpenXRCompositionLayer_property_swapchain_state_mag_filter>`           | ``1``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`float<class_float>`                                       | :ref:`swapchain_state_max_anisotropy<class_OpenXRCompositionLayer_property_swapchain_state_max_anisotropy>`   | ``1.0``                  |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Filter<enum_OpenXRCompositionLayer_Filter>`               | :ref:`swapchain_state_min_filter<class_OpenXRCompositionLayer_property_swapchain_state_min_filter>`           | ``1``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`MipmapMode<enum_OpenXRCompositionLayer_MipmapMode>`       | :ref:`swapchain_state_mipmap_mode<class_OpenXRCompositionLayer_property_swapchain_state_mipmap_mode>`         | ``2``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Swizzle<enum_OpenXRCompositionLayer_Swizzle>`             | :ref:`swapchain_state_red_swizzle<class_OpenXRCompositionLayer_property_swapchain_state_red_swizzle>`         | ``0``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`Wrap<enum_OpenXRCompositionLayer_Wrap>`                   | :ref:`swapchain_state_vertical_wrap<class_OpenXRCompositionLayer_property_swapchain_state_vertical_wrap>`     | ``0``                    |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
| :ref:`bool<class_bool>`                                         | :ref:`use_android_surface<class_OpenXRCompositionLayer_property_use_android_surface>`                         | ``false``                |
+-----------------------------------------------------------------+---------------------------------------------------------------------------------------------------------------+--------------------------+
```




## Methods




```text
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`JavaObject<class_JavaObject>` | :ref:`get_android_surface<class_OpenXRCompositionLayer_method_get_android_surface>`\ (\ )                                                                                  |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`Vector2<class_Vector2>`       | :ref:`intersects_ray<class_OpenXRCompositionLayer_method_intersects_ray>`\ (\ origin\: :ref:`Vector3<class_Vector3>`, direction\: :ref:`Vector3<class_Vector3>`\ ) |const| |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
| :ref:`bool<class_bool>`             | :ref:`is_natively_supported<class_OpenXRCompositionLayer_method_is_natively_supported>`\ (\ ) |const|                                                                      |
+-------------------------------------+----------------------------------------------------------------------------------------------------------------------------------------------------------------------------+
```



----



## Enumerations




enum **Filter**: `🔗`




Perform nearest-neighbor filtering when sampling the texture.




Perform linear filtering when sampling the texture.




Perform cubic filtering when sampling the texture.


----



enum **MipmapMode**: `🔗`




Disable mipmapping.

**Note:** Mipmapping can only be disabled in the Compatibility renderer.




Use the mipmap of the nearest resolution.




Use linear interpolation of the two mipmaps of the nearest resolution.


----



enum **Wrap**: `🔗`




Clamp the texture to its specified border color.




Clamp the texture to its edge color.




Repeat the texture infinitely.




Repeat the texture infinitely, mirroring it on each repeat.




Mirror the texture once and then clamp the texture to its edge color.

**Note:** This wrap mode is not available in the Compatibility renderer.


----



enum **Swizzle**: `🔗`




Maps a color channel to the value of the red channel.




Maps a color channel to the value of the green channel.




Maps a color channel to the value of the blue channel.




Maps a color channel to the value of the alpha channel.




Maps a color channel to the value of zero.




Maps a color channel to the value of one.


----



enum **EyeVisibility**: `🔗`




The layer is visible to both the left and right eyes.




The layer is visible only to the left eye.




The layer is visible only to the right eye.


----



## Property Descriptions






- |void| **set_alpha_blend**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_alpha_blend**\ (\ )

Enables the blending the layer using its alpha channel.

Can be combined with [Viewport.transparent_bg](class_viewport.md) to give the layer a transparent background.


----





- |void| **set_android_surface_size**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_android_surface_size**\ (\ )

The size of the Android surface to create if `use_android_surface` is enabled.


----





- |void| **set_enable_hole_punch**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_hole_punch**\ (\ )

Enables a technique called "hole punching", which allows putting the composition layer behind the main projection layer (i.e. setting `sort_order` to a negative value) while "punching a hole" through everything rendered by Godot so that the layer is still visible.

This can be used to create the illusion that the composition layer exists in the same 3D space as everything rendered by Godot, allowing objects to appear to pass both behind or in front of the composition layer.


----





- |void| **set_eye_visibility**\ (\ value\: `EyeVisibility`\ )
- `EyeVisibility` **get_eye_visibility**\ (\ )

The eye(s) the composition layer is visible to.

**Note:** Not all composition layer types or runtimes support restricting visibility to a single eye.


----





- |void| **set_layer_viewport**\ (\ value\: [SubViewport](class_subviewport.md)\ )
- [SubViewport](class_subviewport.md) **get_layer_viewport**\ (\ )

The [SubViewport](class_subviewport.md) to render on the composition layer.


----





- |void| **set_protected_content**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **is_protected_content**\ (\ )

If enabled, the OpenXR swapchain will be created with the `XR_SWAPCHAIN_CREATE_PROTECTED_CONTENT_BIT` flag, which will protect its contents from CPU access.

When used with an Android Surface, this may allow DRM content to be presented, and will only take effect when the Surface is first created; later changes to this property will have no effect.


----





- |void| **set_sort_order**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_sort_order**\ (\ )

The sort order for this composition layer. Higher numbers will be shown in front of lower numbers.

**Note:** This will have no effect if a fallback mesh is being used.


----





- |void| **set_alpha_swizzle**\ (\ value\: `Swizzle`\ )
- `Swizzle` **get_alpha_swizzle**\ (\ )

The swizzle value for the alpha channel of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_blue_swizzle**\ (\ value\: `Swizzle`\ )
- `Swizzle` **get_blue_swizzle**\ (\ )

The swizzle value for the blue channel of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_border_color**\ (\ value\: [Color](class_color.md)\ )
- [Color](class_color.md) **get_border_color**\ (\ )

The border color of the swapchain state that is used when the wrap mode clamps to the border.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_green_swizzle**\ (\ value\: `Swizzle`\ )
- `Swizzle` **get_green_swizzle**\ (\ )

The swizzle value for the green channel of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_horizontal_wrap**\ (\ value\: `Wrap`\ )
- `Wrap` **get_horizontal_wrap**\ (\ )

The horizontal wrap mode of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_mag_filter**\ (\ value\: `Filter`\ )
- `Filter` **get_mag_filter**\ (\ )

The magnification filter of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_max_anisotropy**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_anisotropy**\ (\ )

The max anisotropy of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_min_filter**\ (\ value\: `Filter`\ )
- `Filter` **get_min_filter**\ (\ )

The minification filter of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_mipmap_mode**\ (\ value\: `MipmapMode`\ )
- `MipmapMode` **get_mipmap_mode**\ (\ )

The mipmap mode of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_red_swizzle**\ (\ value\: `Swizzle`\ )
- `Swizzle` **get_red_swizzle**\ (\ )

The swizzle value for the red channel of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_vertical_wrap**\ (\ value\: `Wrap`\ )
- `Wrap` **get_vertical_wrap**\ (\ )

The vertical wrap mode of the swapchain state.

**Note:** This property only has an effect on devices that support the OpenXR XR_FB_swapchain_update_state OpenGLES/Vulkan extensions.


----





- |void| **set_use_android_surface**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_android_surface**\ (\ )

If enabled, an Android surface will be created (with the dimensions from `android_surface_size`) which will provide the 2D content for the composition layer, rather than using `layer_viewport`.

See `get_android_surface()` for information about how to get the surface so that your application can draw to it.

**Note:** This will only work in Android builds.


----



## Method Descriptions





Returns a [JavaObject](https://docs.godotengine.org/en/4.7/classes/class_javaobject.html) representing an `android.view.Surface` if `use_android_surface` is enabled and OpenXR has created the surface. Otherwise, this will return `null`.

**Note:** The surface can only be created during an active OpenXR session. So, if `use_android_surface` is enabled outside of an OpenXR session, it won't be created until a new session fully starts.


----




Returns UV coordinates where the given ray intersects with the composition layer. `origin` and `direction` must be in global space.

Returns `Vector2(-1.0, -1.0)` if the ray doesn't intersect.


----




Returns `true` if the OpenXR runtime natively supports this composition layer type.

**Note:** This will only return an accurate result after the OpenXR session has started.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [Node3D](class_node3d.md) · [Node](class_node.md) · [Object](class_object.md) · [ViewportTexture](class_viewporttexture.md) · [bool](class_bool.md) · [Vector2i](class_vector2i.md) · [SubViewport](class_subviewport.md) · [int](class_int.md) · [Color](class_color.md) · [float](class_float.md) · [Vector2](class_vector2.md) · [Vector3](class_vector3.md) · [Viewport](class_viewport.md)

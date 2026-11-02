---
title: "Godot 4.7 - RenderSceneBuffersConfiguration"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "data-and-assets"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_renderscenebuffersconfiguration.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_renderscenebuffersconfiguration.rst) · [Unmodified local source](../../Source%20Files/classes/class_renderscenebuffersconfiguration.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RenderSceneBuffersConfiguration


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Configuration object used to setup a [RenderSceneBuffers](https://docs.godotengine.org/en/4.7/classes/class_renderscenebuffers.html) object.



## Description


This configuration object is created and populated by the render engine on a viewport change and used to (re)configure a [RenderSceneBuffers](https://docs.godotengine.org/en/4.7/classes/class_renderscenebuffers.html) object.



## Properties




```text
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`ViewportAnisotropicFiltering<enum_RenderingServer_ViewportAnisotropicFiltering>` | :ref:`anisotropic_filtering_level<class_RenderSceneBuffersConfiguration_property_anisotropic_filtering_level>` | ``2``              |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`float<class_float>`                                                              | :ref:`fsr_sharpness<class_RenderSceneBuffersConfiguration_property_fsr_sharpness>`                             | ``0.0``            |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`Vector2i<class_Vector2i>`                                                        | :ref:`internal_size<class_RenderSceneBuffersConfiguration_property_internal_size>`                             | ``Vector2i(0, 0)`` |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`ViewportMSAA<enum_RenderingServer_ViewportMSAA>`                                 | :ref:`msaa_3d<class_RenderSceneBuffersConfiguration_property_msaa_3d>`                                         | ``0``              |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`RID<class_RID>`                                                                  | :ref:`render_target<class_RenderSceneBuffersConfiguration_property_render_target>`                             | ``RID()``          |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`ViewportScaling3DMode<enum_RenderingServer_ViewportScaling3DMode>`               | :ref:`scaling_3d_mode<class_RenderSceneBuffersConfiguration_property_scaling_3d_mode>`                         | ``255``            |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`ViewportScreenSpaceAA<enum_RenderingServer_ViewportScreenSpaceAA>`               | :ref:`screen_space_aa<class_RenderSceneBuffersConfiguration_property_screen_space_aa>`                         | ``0``              |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`Vector2i<class_Vector2i>`                                                        | :ref:`target_size<class_RenderSceneBuffersConfiguration_property_target_size>`                                 | ``Vector2i(0, 0)`` |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`float<class_float>`                                                              | :ref:`texture_mipmap_bias<class_RenderSceneBuffersConfiguration_property_texture_mipmap_bias>`                 | ``0.0``            |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
| :ref:`int<class_int>`                                                                  | :ref:`view_count<class_RenderSceneBuffersConfiguration_property_view_count>`                                   | ``1``              |
+----------------------------------------------------------------------------------------+----------------------------------------------------------------------------------------------------------------+--------------------+
```



----



## Property Descriptions






- |void| **set_anisotropic_filtering_level**\ (\ value\: [ViewportAnisotropicFiltering](class_renderingserver.md)\ )
- [ViewportAnisotropicFiltering](class_renderingserver.md) **get_anisotropic_filtering_level**\ (\ )

Level of the anisotropic filter.


----





- |void| **set_fsr_sharpness**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_fsr_sharpness**\ (\ )

FSR Sharpness applicable if FSR upscaling is used.


----





- |void| **set_internal_size**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_internal_size**\ (\ )

The size of the 3D render buffer used for rendering.


----





- |void| **set_msaa_3d**\ (\ value\: [ViewportMSAA](class_renderingserver.md)\ )
- [ViewportMSAA](class_renderingserver.md) **get_msaa_3d**\ (\ )

The MSAA mode we're using for 3D rendering.


----





- |void| **set_render_target**\ (\ value\: [RID](class_rid.md)\ )
- [RID](class_rid.md) **get_render_target**\ (\ )

The render target associated with these buffer.


----





- |void| **set_scaling_3d_mode**\ (\ value\: [ViewportScaling3DMode](class_renderingserver.md)\ )
- [ViewportScaling3DMode](class_renderingserver.md) **get_scaling_3d_mode**\ (\ )

The requested scaling mode with which we upscale/downscale if `internal_size` and `target_size` are not equal.


----





- |void| **set_screen_space_aa**\ (\ value\: [ViewportScreenSpaceAA](class_renderingserver.md)\ )
- [ViewportScreenSpaceAA](class_renderingserver.md) **get_screen_space_aa**\ (\ )

The requested screen space AA applied in post processing.


----





- |void| **set_target_size**\ (\ value\: [Vector2i](class_vector2i.md)\ )
- [Vector2i](class_vector2i.md) **get_target_size**\ (\ )

The target (upscale) size if scaling is used.


----





- |void| **set_texture_mipmap_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_texture_mipmap_bias**\ (\ )

Bias applied to mipmaps.

**Note:** This property is only supported in the Forward+ and Mobile renderers, not Compatibility. In Compatibility, this property is always treated as if it was set to `0.0`.


----





- |void| **set_view_count**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_view_count**\ (\ )

The number of views we're rendering.

Related: [Data and Assets hub](../../Topic%20Hubs/Data%20and%20Assets.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingServer](class_renderingserver.md) · [float](class_float.md) · [Vector2i](class_vector2i.md) · [RID](class_rid.md) · [int](class_int.md)

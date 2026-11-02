---
title: "Godot 4.7 - RDSamplerState"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdsamplerstate.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdsamplerstate.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdsamplerstate.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDSamplerState


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Sampler state (used by [RenderingDevice](class_renderingdevice.md)).



## Description


This object is used by [RenderingDevice](class_renderingdevice.md).



## Properties




```text
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                          | :ref:`anisotropy_max<class_RDSamplerState_property_anisotropy_max>`     | ``1.0``   |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`SamplerBorderColor<enum_RenderingDevice_SamplerBorderColor>` | :ref:`border_color<class_RDSamplerState_property_border_color>`         | ``2``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`CompareOperator<enum_RenderingDevice_CompareOperator>`       | :ref:`compare_op<class_RDSamplerState_property_compare_op>`             | ``7``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                            | :ref:`enable_compare<class_RDSamplerState_property_enable_compare>`     | ``false`` |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                          | :ref:`lod_bias<class_RDSamplerState_property_lod_bias>`                 | ``0.0``   |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`SamplerFilter<enum_RenderingDevice_SamplerFilter>`           | :ref:`mag_filter<class_RDSamplerState_property_mag_filter>`             | ``0``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                          | :ref:`max_lod<class_RDSamplerState_property_max_lod>`                   | ``1e+20`` |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`SamplerFilter<enum_RenderingDevice_SamplerFilter>`           | :ref:`min_filter<class_RDSamplerState_property_min_filter>`             | ``0``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                          | :ref:`min_lod<class_RDSamplerState_property_min_lod>`                   | ``0.0``   |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`SamplerFilter<enum_RenderingDevice_SamplerFilter>`           | :ref:`mip_filter<class_RDSamplerState_property_mip_filter>`             | ``0``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`SamplerRepeatMode<enum_RenderingDevice_SamplerRepeatMode>`   | :ref:`repeat_u<class_RDSamplerState_property_repeat_u>`                 | ``2``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`SamplerRepeatMode<enum_RenderingDevice_SamplerRepeatMode>`   | :ref:`repeat_v<class_RDSamplerState_property_repeat_v>`                 | ``2``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`SamplerRepeatMode<enum_RenderingDevice_SamplerRepeatMode>`   | :ref:`repeat_w<class_RDSamplerState_property_repeat_w>`                 | ``2``     |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                            | :ref:`unnormalized_uvw<class_RDSamplerState_property_unnormalized_uvw>` | ``false`` |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                            | :ref:`use_anisotropy<class_RDSamplerState_property_use_anisotropy>`     | ``false`` |
+--------------------------------------------------------------------+-------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_anisotropy_max**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_anisotropy_max**\ (\ )

Maximum anisotropy that can be used when sampling. Only effective if `use_anisotropy` is `true`. Higher values result in a sharper sampler at oblique angles, at the cost of performance (due to memory bandwidth). This value may be limited by the graphics hardware in use. Most graphics hardware only supports values up to `16.0`.

If `anisotropy_max` is `1.0`, forcibly disables anisotropy even if `use_anisotropy` is `true`.


----





- |void| **set_border_color**\ (\ value\: [SamplerBorderColor](class_renderingdevice.md)\ )
- [SamplerBorderColor](class_renderingdevice.md) **get_border_color**\ (\ )

The border color that will be returned when sampling outside the sampler's bounds and the `repeat_u`, `repeat_v` or `repeat_w` modes have repeating disabled.


----





- |void| **set_compare_op**\ (\ value\: [CompareOperator](class_renderingdevice.md)\ )
- [CompareOperator](class_renderingdevice.md) **get_compare_op**\ (\ )

The compare operation to use. Only effective if `enable_compare` is `true`.


----





- |void| **set_enable_compare**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_compare**\ (\ )

If `true`, returned values will be based on the comparison operation defined in `compare_op`. This is a hardware-based approach and is therefore faster than performing this manually in a shader. For example, compare operations are used for shadow map rendering by comparing depth values from a shadow sampler.


----





- |void| **set_lod_bias**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_lod_bias**\ (\ )

The mipmap LOD bias to use. Positive values will make the sampler blurrier at a given distance, while negative values will make the sampler sharper at a given distance (at the risk of looking grainy). Recommended values are between `-0.5` and `0.0`. Only effective if the sampler has mipmaps available.


----





- |void| **set_mag_filter**\ (\ value\: [SamplerFilter](class_renderingdevice.md)\ )
- [SamplerFilter](class_renderingdevice.md) **get_mag_filter**\ (\ )

The sampler's magnification filter. It is the filtering method used when sampling texels that appear bigger than on-screen pixels.


----





- |void| **set_max_lod**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_max_lod**\ (\ )

The maximum mipmap LOD bias to display (lowest resolution). Only effective if the sampler has mipmaps available.


----





- |void| **set_min_filter**\ (\ value\: [SamplerFilter](class_renderingdevice.md)\ )
- [SamplerFilter](class_renderingdevice.md) **get_min_filter**\ (\ )

The sampler's minification filter. It is the filtering method used when sampling texels that appear smaller than on-screen pixels.


----





- |void| **set_min_lod**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min_lod**\ (\ )

The minimum mipmap LOD bias to display (highest resolution). Only effective if the sampler has mipmaps available.


----





- |void| **set_mip_filter**\ (\ value\: [SamplerFilter](class_renderingdevice.md)\ )
- [SamplerFilter](class_renderingdevice.md) **get_mip_filter**\ (\ )

The filtering method to use for mipmaps.


----





- |void| **set_repeat_u**\ (\ value\: [SamplerRepeatMode](class_renderingdevice.md)\ )
- [SamplerRepeatMode](class_renderingdevice.md) **get_repeat_u**\ (\ )

The repeat mode to use along the U axis of UV coordinates. This affects the returned values if sampling outside the UV bounds.


----





- |void| **set_repeat_v**\ (\ value\: [SamplerRepeatMode](class_renderingdevice.md)\ )
- [SamplerRepeatMode](class_renderingdevice.md) **get_repeat_v**\ (\ )

The repeat mode to use along the V axis of UV coordinates. This affects the returned values if sampling outside the UV bounds.


----





- |void| **set_repeat_w**\ (\ value\: [SamplerRepeatMode](class_renderingdevice.md)\ )
- [SamplerRepeatMode](class_renderingdevice.md) **get_repeat_w**\ (\ )

The repeat mode to use along the W axis of UV coordinates. This affects the returned values if sampling outside the UV bounds. Only effective for 3D samplers.


----





- |void| **set_unnormalized_uvw**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_unnormalized_uvw**\ (\ )

If `true`, the texture will be sampled with coordinates ranging from 0 to the texture's resolution. Otherwise, the coordinates will be normalized and range from 0 to 1.


----





- |void| **set_use_anisotropy**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_use_anisotropy**\ (\ )

If `true`, perform anisotropic sampling. See `anisotropy_max`.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [float](class_float.md) · [bool](class_bool.md)

---
title: "Godot 4.7 - RDPipelineMultisampleState"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdpipelinemultisamplestate.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdpipelinemultisamplestate.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdpipelinemultisamplestate.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDPipelineMultisampleState


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Pipeline multisample state (used by [RenderingDevice](class_renderingdevice.md)).



## Description


**RDPipelineMultisampleState** is used to control how multisample or supersample antialiasing is being performed when rendering using [RenderingDevice](class_renderingdevice.md).



## Properties




```text
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`enable_alpha_to_coverage<class_RDPipelineMultisampleState_property_enable_alpha_to_coverage>` | ``false`` |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`enable_alpha_to_one<class_RDPipelineMultisampleState_property_enable_alpha_to_one>`           | ``false`` |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`enable_sample_shading<class_RDPipelineMultisampleState_property_enable_sample_shading>`       | ``false`` |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                  | :ref:`min_sample_shading<class_RDPipelineMultisampleState_property_min_sample_shading>`             | ``0.0``   |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-----------+
| :ref:`TextureSamples<enum_RenderingDevice_TextureSamples>` | :ref:`sample_count<class_RDPipelineMultisampleState_property_sample_count>`                         | ``0``     |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-----------+
| :ref:`Array<class_Array>`\[:ref:`int<class_int>`\]         | :ref:`sample_masks<class_RDPipelineMultisampleState_property_sample_masks>`                         | ``[]``    |
+------------------------------------------------------------+-----------------------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_enable_alpha_to_coverage**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_alpha_to_coverage**\ (\ )

If `true`, alpha to coverage is enabled. This generates a temporary coverage value based on the alpha component of the fragment's first color output. This allows alpha transparency to make use of multisample antialiasing.


----





- |void| **set_enable_alpha_to_one**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_alpha_to_one**\ (\ )

If `true`, alpha is forced to either `0.0` or `1.0`. This allows hardening the edges of antialiased alpha transparencies. Only relevant if `enable_alpha_to_coverage` is `true`.


----





- |void| **set_enable_sample_shading**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_sample_shading**\ (\ )

If `true`, enables per-sample shading which replaces MSAA by SSAA. This provides higher quality antialiasing that works with transparent (alpha scissor) edges. This has a very high performance cost. See also `min_sample_shading`. See the [per-sample shading Vulkan documentation](https://registry.khronos.org/vulkan/specs/1.3-extensions/html/vkspec.html#primsrast-sampleshading) for more details.


----





- |void| **set_min_sample_shading**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_min_sample_shading**\ (\ )

The multiplier of `sample_count` that determines how many samples are performed for each fragment. Must be between `0.0` and `1.0` (inclusive). Only effective if `enable_sample_shading` is `true`. If `min_sample_shading` is `1.0`, fragment invocation must only read from the coverage index sample. Tile image access must not be used if `enable_sample_shading` is *not* `1.0`.


----





- |void| **set_sample_count**\ (\ value\: [TextureSamples](class_renderingdevice.md)\ )
- [TextureSamples](class_renderingdevice.md) **get_sample_count**\ (\ )

The number of MSAA samples (or SSAA samples if `enable_sample_shading` is `true`) to perform. Higher values result in better antialiasing, at the cost of performance.


----





- |void| **set_sample_masks**\ (\ value\: [Array](class_array.md)\[[int](class_int.md)\]\ )
- [Array](class_array.md)\[[int](class_int.md)\] **get_sample_masks**\ (\ )

The sample mask array. See the [sample mask Vulkan documentation](https://registry.khronos.org/vulkan/specs/1.3-extensions/html/vkspec.html#fragops-samplemask) for more details.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [bool](class_bool.md) · [float](class_float.md) · [Array](class_array.md) · [int](class_int.md)

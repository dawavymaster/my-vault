---
title: "Godot 4.7 - RDPipelineColorBlendStateAttachment"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "mathematics"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdpipelinecolorblendstateattachment.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdpipelinecolorblendstateattachment.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdpipelinecolorblendstateattachment.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDPipelineColorBlendStateAttachment


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Pipeline color blend state attachment (used by [RenderingDevice](class_renderingdevice.md)).



## Description


Controls how blending between source and destination fragments is performed when using [RenderingDevice](class_renderingdevice.md).

For reference, this is how common user-facing blend modes are implemented in Godot's 2D renderer:

**Mix:**\ 


```text
var attachment = RDPipelineColorBlendStateAttachment.new()
attachment.enable_blend = true
attachment.color_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.src_color_blend_factor = RenderingDevice.BLEND_FACTOR_SRC_ALPHA
attachment.dst_color_blend_factor = RenderingDevice.BLEND_FACTOR_ONE_MINUS_SRC_ALPHA
attachment.alpha_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.src_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_ONE
attachment.dst_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_ONE_MINUS_SRC_ALPHA
```

**Add:**\ 


```text
var attachment = RDPipelineColorBlendStateAttachment.new()
attachment.enable_blend = true
attachment.alpha_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.color_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.src_color_blend_factor = RenderingDevice.BLEND_FACTOR_SRC_ALPHA
attachment.dst_color_blend_factor = RenderingDevice.BLEND_FACTOR_ONE
attachment.src_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_SRC_ALPHA
attachment.dst_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_ONE
```

**Subtract:**\ 


```text
var attachment = RDPipelineColorBlendStateAttachment.new()
attachment.enable_blend = true
attachment.alpha_blend_op = RenderingDevice.BLEND_OP_REVERSE_SUBTRACT
attachment.color_blend_op = RenderingDevice.BLEND_OP_REVERSE_SUBTRACT
attachment.src_color_blend_factor = RenderingDevice.BLEND_FACTOR_SRC_ALPHA
attachment.dst_color_blend_factor = RenderingDevice.BLEND_FACTOR_ONE
attachment.src_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_SRC_ALPHA
attachment.dst_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_ONE
```

**Multiply:**\ 


```text
var attachment = RDPipelineColorBlendStateAttachment.new()
attachment.enable_blend = true
attachment.alpha_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.color_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.src_color_blend_factor = RenderingDevice.BLEND_FACTOR_DST_COLOR
attachment.dst_color_blend_factor = RenderingDevice.BLEND_FACTOR_ZERO
attachment.src_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_DST_ALPHA
attachment.dst_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_ZERO
```

**Pre-multiplied alpha:**\ 


```text
var attachment = RDPipelineColorBlendStateAttachment.new()
attachment.enable_blend = true
attachment.alpha_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.color_blend_op = RenderingDevice.BLEND_OP_ADD
attachment.src_color_blend_factor = RenderingDevice.BLEND_FACTOR_ONE
attachment.dst_color_blend_factor = RenderingDevice.BLEND_FACTOR_ONE_MINUS_SRC_ALPHA
attachment.src_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_ONE
attachment.dst_alpha_blend_factor = RenderingDevice.BLEND_FACTOR_ONE_MINUS_SRC_ALPHA
```



## Properties




```text
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`BlendOperation<enum_RenderingDevice_BlendOperation>` | :ref:`alpha_blend_op<class_RDPipelineColorBlendStateAttachment_property_alpha_blend_op>`                 | ``0``     |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`BlendOperation<enum_RenderingDevice_BlendOperation>` | :ref:`color_blend_op<class_RDPipelineColorBlendStateAttachment_property_color_blend_op>`                 | ``0``     |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`BlendFactor<enum_RenderingDevice_BlendFactor>`       | :ref:`dst_alpha_blend_factor<class_RDPipelineColorBlendStateAttachment_property_dst_alpha_blend_factor>` | ``0``     |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`BlendFactor<enum_RenderingDevice_BlendFactor>`       | :ref:`dst_color_blend_factor<class_RDPipelineColorBlendStateAttachment_property_dst_color_blend_factor>` | ``0``     |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`enable_blend<class_RDPipelineColorBlendStateAttachment_property_enable_blend>`                     | ``false`` |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`BlendFactor<enum_RenderingDevice_BlendFactor>`       | :ref:`src_alpha_blend_factor<class_RDPipelineColorBlendStateAttachment_property_src_alpha_blend_factor>` | ``0``     |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`BlendFactor<enum_RenderingDevice_BlendFactor>`       | :ref:`src_color_blend_factor<class_RDPipelineColorBlendStateAttachment_property_src_color_blend_factor>` | ``0``     |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`write_a<class_RDPipelineColorBlendStateAttachment_property_write_a>`                               | ``true``  |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`write_b<class_RDPipelineColorBlendStateAttachment_property_write_b>`                               | ``true``  |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`write_g<class_RDPipelineColorBlendStateAttachment_property_write_g>`                               | ``true``  |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                    | :ref:`write_r<class_RDPipelineColorBlendStateAttachment_property_write_r>`                               | ``true``  |
+------------------------------------------------------------+----------------------------------------------------------------------------------------------------------+-----------+
```




## Methods




```text
+--------+--------------------------------------------------------------------------------------+
| |void| | :ref:`set_as_mix<class_RDPipelineColorBlendStateAttachment_method_set_as_mix>`\ (\ ) |
+--------+--------------------------------------------------------------------------------------+
```



----



## Property Descriptions






- |void| **set_alpha_blend_op**\ (\ value\: [BlendOperation](class_renderingdevice.md)\ )
- [BlendOperation](class_renderingdevice.md) **get_alpha_blend_op**\ (\ )

The blend mode to use for the alpha channel.


----





- |void| **set_color_blend_op**\ (\ value\: [BlendOperation](class_renderingdevice.md)\ )
- [BlendOperation](class_renderingdevice.md) **get_color_blend_op**\ (\ )

The blend mode to use for the red/green/blue color channels.


----





- |void| **set_dst_alpha_blend_factor**\ (\ value\: [BlendFactor](class_renderingdevice.md)\ )
- [BlendFactor](class_renderingdevice.md) **get_dst_alpha_blend_factor**\ (\ )

Controls how the blend factor for the alpha channel is determined based on the destination's fragments.


----





- |void| **set_dst_color_blend_factor**\ (\ value\: [BlendFactor](class_renderingdevice.md)\ )
- [BlendFactor](class_renderingdevice.md) **get_dst_color_blend_factor**\ (\ )

Controls how the blend factor for the color channels is determined based on the destination's fragments.


----





- |void| **set_enable_blend**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_blend**\ (\ )

If `true`, performs blending between the source and destination according to the factors defined in `src_color_blend_factor`, `dst_color_blend_factor`, `src_alpha_blend_factor` and `dst_alpha_blend_factor`. The blend modes `color_blend_op` and `alpha_blend_op` are also taken into account, with `write_r`, `write_g`, `write_b` and `write_a` controlling the output.


----





- |void| **set_src_alpha_blend_factor**\ (\ value\: [BlendFactor](class_renderingdevice.md)\ )
- [BlendFactor](class_renderingdevice.md) **get_src_alpha_blend_factor**\ (\ )

Controls how the blend factor for the alpha channel is determined based on the source's fragments.


----





- |void| **set_src_color_blend_factor**\ (\ value\: [BlendFactor](class_renderingdevice.md)\ )
- [BlendFactor](class_renderingdevice.md) **get_src_color_blend_factor**\ (\ )

Controls how the blend factor for the color channels is determined based on the source's fragments.


----





- |void| **set_write_a**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_write_a**\ (\ )

If `true`, writes the new alpha channel to the final result.


----





- |void| **set_write_b**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_write_b**\ (\ )

If `true`, writes the new blue color channel to the final result.


----





- |void| **set_write_g**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_write_g**\ (\ )

If `true`, writes the new green color channel to the final result.


----





- |void| **set_write_r**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_write_r**\ (\ )

If `true`, writes the new red color channel to the final result.


----



## Method Descriptions




|void| **set_as_mix**\ (\ ) `🔗`

Convenience method to perform standard mix blending with straight (non-premultiplied) alpha. This sets `enable_blend` to `true`, `src_color_blend_factor` to [RenderingDevice.BLEND_FACTOR_SRC_ALPHA](class_renderingdevice.md), `dst_color_blend_factor` to [RenderingDevice.BLEND_FACTOR_ONE_MINUS_SRC_ALPHA](class_renderingdevice.md), `src_alpha_blend_factor` to [RenderingDevice.BLEND_FACTOR_SRC_ALPHA](class_renderingdevice.md) and `dst_alpha_blend_factor` to [RenderingDevice.BLEND_FACTOR_ONE_MINUS_SRC_ALPHA](class_renderingdevice.md).

Related: [Mathematics hub](../../Topic%20Hubs/Mathematics.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [bool](class_bool.md)

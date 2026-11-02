---
title: "Godot 4.7 - RDPipelineDepthStencilState"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdpipelinedepthstencilstate.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdpipelinedepthstencilstate.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdpipelinedepthstencilstate.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDPipelineDepthStencilState


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Pipeline depth/stencil state (used by [RenderingDevice](class_renderingdevice.md)).



## Description


**RDPipelineDepthStencilState** controls the way depth and stencil comparisons are performed when sampling those values using [RenderingDevice](class_renderingdevice.md).



## Properties




```text
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`CompareOperator<enum_RenderingDevice_CompareOperator>`   | :ref:`back_op_compare<class_RDPipelineDepthStencilState_property_back_op_compare>`               | ``7``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                          | :ref:`back_op_compare_mask<class_RDPipelineDepthStencilState_property_back_op_compare_mask>`     | ``0``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`StencilOperation<enum_RenderingDevice_StencilOperation>` | :ref:`back_op_depth_fail<class_RDPipelineDepthStencilState_property_back_op_depth_fail>`         | ``1``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`StencilOperation<enum_RenderingDevice_StencilOperation>` | :ref:`back_op_fail<class_RDPipelineDepthStencilState_property_back_op_fail>`                     | ``1``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`StencilOperation<enum_RenderingDevice_StencilOperation>` | :ref:`back_op_pass<class_RDPipelineDepthStencilState_property_back_op_pass>`                     | ``1``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                          | :ref:`back_op_reference<class_RDPipelineDepthStencilState_property_back_op_reference>`           | ``0``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                          | :ref:`back_op_write_mask<class_RDPipelineDepthStencilState_property_back_op_write_mask>`         | ``0``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`CompareOperator<enum_RenderingDevice_CompareOperator>`   | :ref:`depth_compare_operator<class_RDPipelineDepthStencilState_property_depth_compare_operator>` | ``7``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                      | :ref:`depth_range_max<class_RDPipelineDepthStencilState_property_depth_range_max>`               | ``0.0``   |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                      | :ref:`depth_range_min<class_RDPipelineDepthStencilState_property_depth_range_min>`               | ``0.0``   |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`enable_depth_range<class_RDPipelineDepthStencilState_property_enable_depth_range>`         | ``false`` |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`enable_depth_test<class_RDPipelineDepthStencilState_property_enable_depth_test>`           | ``false`` |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`enable_depth_write<class_RDPipelineDepthStencilState_property_enable_depth_write>`         | ``false`` |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`enable_stencil<class_RDPipelineDepthStencilState_property_enable_stencil>`                 | ``false`` |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`CompareOperator<enum_RenderingDevice_CompareOperator>`   | :ref:`front_op_compare<class_RDPipelineDepthStencilState_property_front_op_compare>`             | ``7``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                          | :ref:`front_op_compare_mask<class_RDPipelineDepthStencilState_property_front_op_compare_mask>`   | ``0``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`StencilOperation<enum_RenderingDevice_StencilOperation>` | :ref:`front_op_depth_fail<class_RDPipelineDepthStencilState_property_front_op_depth_fail>`       | ``1``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`StencilOperation<enum_RenderingDevice_StencilOperation>` | :ref:`front_op_fail<class_RDPipelineDepthStencilState_property_front_op_fail>`                   | ``1``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`StencilOperation<enum_RenderingDevice_StencilOperation>` | :ref:`front_op_pass<class_RDPipelineDepthStencilState_property_front_op_pass>`                   | ``1``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                          | :ref:`front_op_reference<class_RDPipelineDepthStencilState_property_front_op_reference>`         | ``0``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                          | :ref:`front_op_write_mask<class_RDPipelineDepthStencilState_property_front_op_write_mask>`       | ``0``     |
+----------------------------------------------------------------+--------------------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_back_op_compare**\ (\ value\: [CompareOperator](class_renderingdevice.md)\ )
- [CompareOperator](class_renderingdevice.md) **get_back_op_compare**\ (\ )

The method used for comparing the previous back stencil value and `back_op_reference`.


----





- |void| **set_back_op_compare_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_back_op_compare_mask**\ (\ )

Selects which bits from the back stencil value will be compared.


----





- |void| **set_back_op_depth_fail**\ (\ value\: [StencilOperation](class_renderingdevice.md)\ )
- [StencilOperation](class_renderingdevice.md) **get_back_op_depth_fail**\ (\ )

The operation to perform on the stencil buffer for back pixels that pass the stencil test but fail the depth test.


----





- |void| **set_back_op_fail**\ (\ value\: [StencilOperation](class_renderingdevice.md)\ )
- [StencilOperation](class_renderingdevice.md) **get_back_op_fail**\ (\ )

The operation to perform on the stencil buffer for back pixels that fail the stencil test.


----





- |void| **set_back_op_pass**\ (\ value\: [StencilOperation](class_renderingdevice.md)\ )
- [StencilOperation](class_renderingdevice.md) **get_back_op_pass**\ (\ )

The operation to perform on the stencil buffer for back pixels that pass the stencil test.


----





- |void| **set_back_op_reference**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_back_op_reference**\ (\ )

The value the previous back stencil value will be compared to.


----





- |void| **set_back_op_write_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_back_op_write_mask**\ (\ )

Selects which bits from the back stencil value will be changed.


----





- |void| **set_depth_compare_operator**\ (\ value\: [CompareOperator](class_renderingdevice.md)\ )
- [CompareOperator](class_renderingdevice.md) **get_depth_compare_operator**\ (\ )

The method used for comparing the previous and current depth values.


----





- |void| **set_depth_range_max**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth_range_max**\ (\ )

The maximum depth that returns `true` for `enable_depth_range`.


----





- |void| **set_depth_range_min**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth_range_min**\ (\ )

The minimum depth that returns `true` for `enable_depth_range`.


----





- |void| **set_enable_depth_range**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_depth_range**\ (\ )

If `true`, each depth value will be tested to see if it is between `depth_range_min` and `depth_range_max`. If it is outside of these values, it is discarded.


----





- |void| **set_enable_depth_test**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_depth_test**\ (\ )

If `true`, enables depth testing which allows objects to be automatically occluded by other objects based on their depth. This also allows objects to be partially occluded by other objects. If `false`, objects will appear in the order they were drawn (like in Godot's 2D renderer).


----





- |void| **set_enable_depth_write**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_depth_write**\ (\ )

If `true`, writes to the depth buffer whenever the depth test returns `true`. Only works when enable_depth_test is also `true`.


----





- |void| **set_enable_stencil**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_stencil**\ (\ )

If `true`, enables stencil testing. There are separate stencil buffers for front-facing triangles and back-facing triangles. See properties that begin with "front_op" and properties with "back_op" for each.


----





- |void| **set_front_op_compare**\ (\ value\: [CompareOperator](class_renderingdevice.md)\ )
- [CompareOperator](class_renderingdevice.md) **get_front_op_compare**\ (\ )

The method used for comparing the previous front stencil value and `front_op_reference`.


----





- |void| **set_front_op_compare_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_front_op_compare_mask**\ (\ )

Selects which bits from the front stencil value will be compared.


----





- |void| **set_front_op_depth_fail**\ (\ value\: [StencilOperation](class_renderingdevice.md)\ )
- [StencilOperation](class_renderingdevice.md) **get_front_op_depth_fail**\ (\ )

The operation to perform on the stencil buffer for front pixels that pass the stencil test but fail the depth test.


----





- |void| **set_front_op_fail**\ (\ value\: [StencilOperation](class_renderingdevice.md)\ )
- [StencilOperation](class_renderingdevice.md) **get_front_op_fail**\ (\ )

The operation to perform on the stencil buffer for front pixels that fail the stencil test.


----





- |void| **set_front_op_pass**\ (\ value\: [StencilOperation](class_renderingdevice.md)\ )
- [StencilOperation](class_renderingdevice.md) **get_front_op_pass**\ (\ )

The operation to perform on the stencil buffer for front pixels that pass the stencil test.


----





- |void| **set_front_op_reference**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_front_op_reference**\ (\ )

The value the previous front stencil value will be compared to.


----





- |void| **set_front_op_write_mask**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_front_op_write_mask**\ (\ )

Selects which bits from the front stencil value will be changed.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [int](class_int.md) · [float](class_float.md) · [bool](class_bool.md)

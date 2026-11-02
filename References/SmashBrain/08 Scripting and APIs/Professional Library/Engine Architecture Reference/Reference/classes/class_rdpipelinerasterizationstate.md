---
title: "Godot 4.7 - RDPipelineRasterizationState"
date: "2026-10-24"
tags: ["godot", "imported-reference", "engine-architecture", "core-architecture"]
note_kind: "class-reference"
implementation_tested: false
source_commit: "9adca4c1c72917bfe1b7be3108abed5ce26696a6"
source_path: "classes/class_rdpipelinerasterizationstate.rst"
license: "MIT"
review_status: "automated-conversion-not-manually-studied"
source_outdated: false
---

> **Imported reference — automated conversion, not manually studied.** Native Godot APIs and examples are not drop-in Roblox code. Source statements are preserved as reference, not certified by this import. Member links target their containing whole page; find the member name within that page.

Attribution: Juan Linietsky, Ariel Manzur and the Godot community. [Original pinned source](https://github.com/godotengine/godot-docs/blob/9adca4c1c72917bfe1b7be3108abed5ce26696a6/classes/class_rdpipelinerasterizationstate.rst) · [Unmodified local source](../../Source%20Files/classes/class_rdpipelinerasterizationstate.rst) · [MIT license](../../Licenses/Godot-engine-MIT.txt). Converted from reStructuredText to Markdown; code and grid tables retained in fenced blocks, media linked to source, unsupported directives retained as raw reStructuredText.

# RDPipelineRasterizationState


**Inherits:** [RefCounted](class_refcounted.md) **<** [Object](class_object.md)

Pipeline rasterization state (used by [RenderingDevice](class_renderingdevice.md)).



## Description


This object is used by [RenderingDevice](class_renderingdevice.md).



## Properties




```text
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`PolygonCullMode<enum_RenderingDevice_PolygonCullMode>`   | :ref:`cull_mode<class_RDPipelineRasterizationState_property_cull_mode>`                                   | ``0``     |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                      | :ref:`depth_bias_clamp<class_RDPipelineRasterizationState_property_depth_bias_clamp>`                     | ``0.0``   |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                      | :ref:`depth_bias_constant_factor<class_RDPipelineRasterizationState_property_depth_bias_constant_factor>` | ``0.0``   |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`depth_bias_enabled<class_RDPipelineRasterizationState_property_depth_bias_enabled>`                 | ``false`` |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                      | :ref:`depth_bias_slope_factor<class_RDPipelineRasterizationState_property_depth_bias_slope_factor>`       | ``0.0``   |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`discard_primitives<class_RDPipelineRasterizationState_property_discard_primitives>`                 | ``false`` |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`enable_depth_clamp<class_RDPipelineRasterizationState_property_enable_depth_clamp>`                 | ``false`` |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`PolygonFrontFace<enum_RenderingDevice_PolygonFrontFace>` | :ref:`front_face<class_RDPipelineRasterizationState_property_front_face>`                                 | ``0``     |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`float<class_float>`                                      | :ref:`line_width<class_RDPipelineRasterizationState_property_line_width>`                                 | ``1.0``   |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`int<class_int>`                                          | :ref:`patch_control_points<class_RDPipelineRasterizationState_property_patch_control_points>`             | ``1``     |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
| :ref:`bool<class_bool>`                                        | :ref:`wireframe<class_RDPipelineRasterizationState_property_wireframe>`                                   | ``false`` |
+----------------------------------------------------------------+-----------------------------------------------------------------------------------------------------------+-----------+
```



----



## Property Descriptions






- |void| **set_cull_mode**\ (\ value\: [PolygonCullMode](class_renderingdevice.md)\ )
- [PolygonCullMode](class_renderingdevice.md) **get_cull_mode**\ (\ )

The cull mode to use when drawing polygons, which determines whether front faces or backfaces are hidden.


----





- |void| **set_depth_bias_clamp**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth_bias_clamp**\ (\ )

A limit for how much each depth value can be offset. If negative, it serves as a minimum value, but if positive, it serves as a maximum value.


----





- |void| **set_depth_bias_constant_factor**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth_bias_constant_factor**\ (\ )

A constant offset added to each depth value. Applied after `depth_bias_slope_factor`.


----





- |void| **set_depth_bias_enabled**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_depth_bias_enabled**\ (\ )

If `true`, each generated depth value will by offset by some amount. The specific amount is generated per polygon based on the values of `depth_bias_slope_factor` and `depth_bias_constant_factor`.


----





- |void| **set_depth_bias_slope_factor**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_depth_bias_slope_factor**\ (\ )

A constant scale applied to the slope of each polygons' depth. Applied before `depth_bias_constant_factor`.


----





- |void| **set_discard_primitives**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_discard_primitives**\ (\ )

If `true`, primitives are discarded immediately before the rasterization stage.


----





- |void| **set_enable_depth_clamp**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_enable_depth_clamp**\ (\ )

If `true`, clamps depth values according to the minimum and maximum depth of the associated viewport.


----





- |void| **set_front_face**\ (\ value\: [PolygonFrontFace](class_renderingdevice.md)\ )
- [PolygonFrontFace](class_renderingdevice.md) **get_front_face**\ (\ )

The winding order to use to determine which face of a triangle is considered its front face.


----





- |void| **set_line_width**\ (\ value\: [float](class_float.md)\ )
- [float](class_float.md) **get_line_width**\ (\ )

The line width to use when drawing lines (in pixels). Thick lines may not be supported on all hardware.


----





- |void| **set_patch_control_points**\ (\ value\: [int](class_int.md)\ )
- [int](class_int.md) **get_patch_control_points**\ (\ )

The number of control points to use when drawing a patch with tessellation enabled. Higher values result in higher quality at the cost of performance.


----





- |void| **set_wireframe**\ (\ value\: [bool](class_bool.md)\ )
- [bool](class_bool.md) **get_wireframe**\ (\ )

If `true`, performs wireframe rendering for triangles instead of flat or textured rendering.

Related: [Core Architecture hub](../../Topic%20Hubs/Core%20Architecture.md) · [Library index](../../INDEX.md) · [RefCounted](class_refcounted.md) · [Object](class_object.md) · [RenderingDevice](class_renderingdevice.md) · [float](class_float.md) · [bool](class_bool.md) · [int](class_int.md)

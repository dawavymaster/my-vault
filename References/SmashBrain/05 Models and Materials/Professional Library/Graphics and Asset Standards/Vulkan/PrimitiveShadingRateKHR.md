---
title: "PrimitiveShadingRateKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# PrimitiveShadingRateKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
PrimitiveShadingRateKHR - Primitive contribution to fragment shading rate

## Description

`PrimitiveShadingRateKHR`::

Decorating a variable with the `PrimitiveShadingRateKHR` built-in
decoration will make that variable contain the
[primitive fragment shading
rate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-primitive).
The value written to the variable decorated with
`PrimitiveShadingRateKHR` by the last
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) in the pipeline is used as the
[primitive fragment shading
rate](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-primitive).
Outputs in previous shader stages are ignored.
If the last active
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) shader entry point's interface does not include a variable decorated
with `PrimitiveShadingRateKHR`, then it is as if the shader specified a
fragment shading rate value of 0, indicating a horizontal and vertical rate
of 1 pixel.

### Valid Usage
  * 
    The `PrimitiveShadingRateKHR` decoration must be used only within
    the `MeshEXT`, `MeshNV`, `Vertex`, or `Geometry`
    {ExecutionModel}
  * 
    The variable decorated with `PrimitiveShadingRateKHR` must be
    declared using the `Output` {StorageClass}
  * 
    The variable decorated with `PrimitiveShadingRateKHR` must be
    declared as a scalar 32-bit integer value for all supported execution
    models except `MeshEXT`
  * 
    The value written to `PrimitiveShadingRateKHR` must include no more
    than one of `Vertical2Pixels` and `Vertical4Pixels`
  * 
    The value written to `PrimitiveShadingRateKHR` must include no more
    than one of `Horizontal2Pixels` and `Horizontal4Pixels`
  * 
    The value written to `PrimitiveShadingRateKHR` must not have any
    bits set other than those defined by *Fragment Shading Rate Flags*
    enumerants in the SPIR-V specification
  * 
    The variable decorated with `PrimitiveShadingRateKHR` within the
    `MeshEXT` {ExecutionModel} must also be decorated with the
    `PerPrimitiveEXT` decoration
  * 
    `PrimitiveShadingRateKHR` within the `MeshEXT` {ExecutionModel}
    must decorate a scalar 32-bit integer member of a structure decorated
    as `Block`, or decorate a variable of type `OpTypeArray` of 32-bit
    integer values
  * 
    If `PrimitiveShadingRateKHR` is declared as an array of 32-bit
    integer values, within the `MeshEXT` {ExecutionModel}, the size of
    the array must match the value specified by `OutputPrimitivesEXT`
  * 
    If `PrimitiveShadingRateKHR` decorates a member of a structure, the
    variable declaration of the containing `Block` type must have an
    array size that matches the value specified by `OutputPrimitivesEXT`
  * 
    If `PrimitiveShadingRateKHR` is declared in the `MeshEXT`
    {ExecutionModel}, the [primitiveFragmentShadingRateMeshShader](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-primitiveFragmentShadingRateMeshShader) feature must be enabled

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#PrimitiveShadingRateKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

---
title: "PositionPerViewNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# PositionPerViewNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
PositionPerViewNV - Vertex position per view

## Description

`PositionPerViewNV`::

Decorating a variable with the `PositionPerViewNV` built-in decoration
will make that variable contain the position of the current vertex, for each
view.
Elements of the array correspond to views in a multiview subpass, and those
elements corresponding to views in the view mask of the subpass the shader
is compiled against will be used as the position value for those views.
For the final
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) in the pipeline, values written to an output variable decorated with
`PositionPerViewNV` are used in subsequent primitive assembly, clipping,
and rasterization operations, as with `Position`.
`PositionPerViewNV` output in an earlier
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) is available as an input in the subsequent
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization).
If a shader is compiled against a subpass that has the
`VK_SUBPASS_DESCRIPTION_PER_VIEW_POSITION_X_ONLY_BIT_NVX` bit set, then
the position values for each view must not differ in any component other
than the X component.
If the values do differ, one will be chosen in an implementation-dependent
manner.

### Valid Usage
  * 
    The `PositionPerViewNV` decoration must be used only within the
    `MeshNV`, `Vertex`, `TessellationControl`,
    `TessellationEvaluation`, or `Geometry` {ExecutionModel}
  * 
    The variable decorated with `PositionPerViewNV` within the
    `Vertex`, or `MeshNV` {ExecutionModel} must be declared using the
    `Output` {StorageClass}
  * 
    The variable decorated with `PositionPerViewNV` within the
    `TessellationControl`, `TessellationEvaluation`, or `Geometry`
    {ExecutionModel} must not be declared using a {StorageClass} other than
    `Input` or `Output`
  * 
    The variable decorated with `PositionPerViewNV` must be declared as
    an array of four-component vectors of 32-bit floating-point values with
    at least as many elements as the maximum view in the subpass's view mask
    plus one
  * 
    The array variable decorated with `PositionPerViewNV` must only be
    indexed by a constant or specialization constant

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#PositionPerViewNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

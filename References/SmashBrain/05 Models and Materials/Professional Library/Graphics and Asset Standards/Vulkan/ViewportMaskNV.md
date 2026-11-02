---
title: "ViewportMaskNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# ViewportMaskNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
ViewportMaskNV - Mask of the viewports used

## Description

`ViewportMaskNV`::

Decorating a variable with the `ViewportMaskNV` built-in decoration will
make that variable contain the viewport mask.
In a
mesh,
vertex, tessellation evaluation, or geometry shader, the variable decorated
with `ViewportMaskNV` can be written to with the mask of which viewports
the primitive produced by that shader will be directed.
The `ViewportMaskNV` variable must be an array that has
${lceil}([VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports` / 32){rceil}$
elements.
When a shader writes to this variable, bit B of element M controls whether a
primitive is emitted to viewport $32 {times} M {plus} B$.
The viewports indicated by the mask are used to select the
viewport transform, scissor rectangle, and exclusive
scissor rectangle that a primitive will be transformed by.
The last active
_[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)_ (in pipeline order) controls the `ViewportMaskNV` that is used.
Outputs in previous shader stages are not used, even if the last stage fails
to write the `ViewportMaskNV`.
When `ViewportMaskNV` is written by the final
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), any variable decorated with `ViewportIndex` in the fragment
shader will have the index of the viewport that was used in generating that
fragment.
If a [pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) shader entry point's interface includes a variable decorated with
`ViewportMaskNV`, it must write the same value to `ViewportMaskNV`
for all output vertices of a given primitive.

### Valid Usage
  * 
    The `ViewportMaskNV` decoration must be used only within the
    `Vertex`, `MeshNV`, `TessellationEvaluation`, or `Geometry`
    {ExecutionModel}
  * 
    The variable decorated with `ViewportMaskNV` must be declared using
    the `Output` {StorageClass}
  * 
    The variable decorated with `ViewportMaskNV` must be declared as an
    array of 32-bit integer values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ViewportMaskNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md).

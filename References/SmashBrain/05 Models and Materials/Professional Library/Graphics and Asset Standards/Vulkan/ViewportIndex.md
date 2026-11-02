---
title: "ViewportIndex"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# ViewportIndex

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
ViewportIndex - Viewport index used

## Description

`ViewportIndex`::

Decorating a variable with the `ViewportIndex` built-in decoration will
make that variable contain the index of the viewport.
In a
mesh,
vertex, tessellation evaluation, or
geometry shader, the variable decorated with `ViewportIndex` can be
written to with the viewport index to which the primitive produced by that
shader will be directed.
The selected viewport index is used to select the
viewport transform, scissor rectangle, and exclusive
scissor rectangle.
The last active
_[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)_ (in pipeline order) controls the `ViewportIndex` that is used.
Outputs in previous shader stages are not used, even if the last stage fails
to write the `ViewportIndex`.
If the last active
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) shader entry point's interface does not include a variable decorated
with `ViewportIndex`
, and if the [multiviewPerViewViewports](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewViewports) feature is not enabled,
then the first viewport is used.
If a [pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) shader entry point's interface includes a variable decorated with
`ViewportIndex`, it must write the same value to `ViewportIndex` for
all output vertices of a given primitive.
In a fragment shader, the variable decorated with `ViewportIndex`
contains the viewport index of the primitive that the fragment invocation
belongs to.
If the [`multiviewPerViewViewports`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiviewPerViewViewports) feature is enabled, and if the last active
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization) shader entry point's interface does not include a variable decorated
with `ViewportIndex`, then the value of `ViewIndex` is used as an
index to select the viewport transform and scissor rectangle, and the value
of `ViewportIndex` in the fragment shader is poison.

### Valid Usage
  * 
    The `ViewportIndex` decoration must be used only within the
    `MeshEXT`, `MeshNV`, `Vertex`, `TessellationEvaluation`,
    `Geometry`, or `Fragment` {ExecutionModel}
  * 
    If the [`shaderOutputViewportIndex`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderOutputViewportIndex) feature is not enabled then the
    `ViewportIndex` decoration must be used only within the
    `Geometry` or `Fragment` {ExecutionModel}
  * 
    The variable decorated with `ViewportIndex` within the `MeshEXT`,
    `MeshNV`, `Vertex`, `TessellationEvaluation`, or `Geometry`
    {ExecutionModel} must be declared using the `Output` {StorageClass}
  * 
    The variable decorated with `ViewportIndex` within the `Fragment`
    {ExecutionModel} must be declared using the `Input` {StorageClass}
  * 
    The variable decorated with `ViewportIndex` must be declared as a
    scalar 32-bit integer value for all supported execution models except
    `MeshEXT`
  * 
    The variable decorated with `ViewportIndex` within the `MeshEXT`
    {ExecutionModel} must also be decorated with the `PerPrimitiveEXT`
    decoration
  * 
    `ViewportIndex` within the `MeshEXT` {ExecutionModel} must
    decorate a scalar 32-bit integer member of a structure decorated as
    `Block`, or decorate a variable of type `OpTypeArray` of scalar
    32-bit integer values
  * 
    If `ViewportIndex` is declared as an array of 32-bit integer values,
    within the `MeshEXT` {ExecutionModel}, the size of the array must
    match the value specified by `OutputPrimitivesEXT`
  * 
    If `ViewportIndex` decorates a member of a structure, the variable
    declaration of the containing `Block` type must have an array size
    that matches the value specified by `OutputPrimitivesEXT`

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ViewportIndex).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

---
title: "ClipDistance"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# ClipDistance

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
ClipDistance - Application-specified clip distances

## Description

`ClipDistance`::

Decorating a variable with the `ClipDistance` built-in decoration will
make that variable contain the mechanism for controlling user clipping.
`ClipDistance` is an array such that the i^th^ element of the array
specifies the clip distance for plane i.
A clip distance of 0 means the vertex is on the plane, a positive distance
means the vertex is inside the clip half-space, and a negative distance
means the vertex is outside the clip half-space.

**NOTE**
The array variable decorated with `ClipDistance` is explicitly sized by
the shader.

**NOTE**
In the last [pre-rasterization
shader stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), these values will be linearly interpolated across the
primitive and the portion of the primitive with interpolated distances less
than 0 will be considered outside the clip volume.
If `ClipDistance` is then used by a fragment shader, `ClipDistance`
contains these linearly interpolated values.

### Valid Usage
  * 
    The `ClipDistance` decoration must be used only within the
    `MeshEXT`, `MeshNV`, `Vertex`, `Fragment`,
    `TessellationControl`, `TessellationEvaluation`, or `Geometry`
    {ExecutionModel}
  * 
    The variable decorated with `ClipDistance` within the `MeshEXT`,
    `MeshNV`, or `Vertex` {ExecutionModel} must be declared using the
    `Output` {StorageClass}
  * 
    The variable decorated with `ClipDistance` within the `Fragment`
    {ExecutionModel} must be declared using the `Input` {StorageClass}
  * 
    The variable decorated with `ClipDistance` within the
    `TessellationControl`, `TessellationEvaluation`, or `Geometry`
    {ExecutionModel} must not be declared in a {StorageClass} other than
    `Input` or `Output`
  * 
    The variable decorated with `ClipDistance` must be declared as an
    array of 32-bit floating-point values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ClipDistance).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

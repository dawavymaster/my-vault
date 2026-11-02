---
title: "Position"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# Position

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
Position - Vertex position

## Description

`Position`::

Decorating a variable with the `Position` built-in decoration will make
that variable contain the position of the current vertex.
In the last [pre-rasterization
shader stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization), the value of the variable decorated with `Position` is
used in subsequent primitive assembly, clipping, and rasterization
operations.

**NOTE**
When `Position` decorates a variable in the `Input` {StorageClass}, it
contains the data written to the output variable decorated with
`Position` from the previous shader stage.

### Valid Usage
  * 
    The `Position` decoration must be used only within the `MeshEXT`,
    `MeshNV`, `Vertex`, `TessellationControl`,
    `TessellationEvaluation`, or `Geometry` {ExecutionModel}
  * 
    The variable decorated with `Position` within the `MeshEXT`,
    `MeshNV`, or `Vertex` {ExecutionModel} must be declared using the
    `Output` {StorageClass}
  * 
    The variable decorated with `Position` within the
    `TessellationControl`, `TessellationEvaluation`, or `Geometry`
    {ExecutionModel} must not be declared using a {StorageClass} other than
    `Input` or `Output`
  * 
    The variable decorated with `Position` must be declared as a
    four-component vector of 32-bit floating-point values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#Position).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

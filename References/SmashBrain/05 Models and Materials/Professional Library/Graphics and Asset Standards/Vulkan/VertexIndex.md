---
title: "VertexIndex"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# VertexIndex

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VertexIndex - Vertex index of a shader invocation

## Description

`VertexIndex`::

Decorating a variable with the `VertexIndex` built-in decoration will
make that variable contain the index of the vertex that is being processed
by the current vertex shader invocation.
For non-indexed draws, this variable begins at the `firstVertex`
parameter to [vkCmdDraw](vkCmdDraw.md) or the `firstVertex` member of a structure
consumed by [vkCmdDrawIndirect](vkCmdDrawIndirect.md) and increments by one for each vertex in
the draw.
For indexed draws, its value is the content of the index buffer for the
vertex plus the `vertexOffset` parameter to [vkCmdDrawIndexed](vkCmdDrawIndexed.md) or
the `vertexOffset` member of the structure consumed by
[vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md).

**NOTE**
`VertexIndex` starts at the same starting value for each instance.

### Valid Usage
  * 
    The `VertexIndex` decoration must be used only within the
    `Vertex` {ExecutionModel}
  * 
    The variable decorated with `VertexIndex` must be declared using the
    `Input` {StorageClass}
  * 
    The variable decorated with `VertexIndex` must be declared as a
    scalar 32-bit integer value

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VertexIndex).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdDraw](vkCmdDraw.md), [vkCmdDrawIndexed](vkCmdDrawIndexed.md), [vkCmdDrawIndexedIndirect](vkCmdDrawIndexedIndirect.md), [vkCmdDrawIndirect](vkCmdDrawIndirect.md).

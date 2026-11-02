---
title: "InvocationId"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# InvocationId

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
InvocationId - Invocation ID in a geometry or tessellation control shader

## Description

`InvocationId`::

Decorating a variable with the `InvocationId` built-in decoration will
make that variable contain the index of the current shader invocation in a
geometry shader, or the index of the output patch vertex in a tessellation
control shader.
In a geometry shader, the index of the current shader invocation ranges from
zero to the number of [instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#geometry-invocations) declared in the
shader minus one.
If the instance count of the geometry shader is one or is not specified,
then `InvocationId` will be zero.

### Valid Usage
  * 
    The `InvocationId` decoration must be used only within the
    `TessellationControl` or `Geometry` {ExecutionModel}
  * 
    The variable decorated with `InvocationId` must be declared using
    the `Input` {StorageClass}
  * 
    The variable decorated with `InvocationId` must be declared as a
    scalar 32-bit integer value

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#InvocationId).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

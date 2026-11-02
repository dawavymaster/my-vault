---
title: "TessLevelOuter"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# TessLevelOuter

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
TessLevelOuter - Outer tessellation levels

## Description

`TessLevelOuter`::

Decorating a variable with the `TessLevelOuter` built-in decoration will
make that variable contain the outer tessellation levels for the current
patch.
In tessellation control shaders, the variable decorated with
`TessLevelOuter` can be written to, controlling the tessellation factors
for the resulting patch.
These values are used by the tessellator to control primitive tessellation
and can be read by tessellation evaluation shaders.
In tessellation evaluation shaders, the variable decorated with
`TessLevelOuter` can read the values written by the tessellation control
shader.

### Valid Usage
  * 
    The `TessLevelOuter` decoration must be used only within the
    `TessellationControl` or `TessellationEvaluation` {ExecutionModel}
  * 
    The variable decorated with `TessLevelOuter` within the
    `TessellationControl` {ExecutionModel} must be declared using the
    `Output` {StorageClass}
  * 
    The variable decorated with `TessLevelOuter` within the
    `TessellationEvaluation` {ExecutionModel} must be declared using the
    `Input` {StorageClass}
  * 
    The variable decorated with `TessLevelOuter` must be declared as an
    array of size four, containing 32-bit floating-point values

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#TessLevelOuter).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

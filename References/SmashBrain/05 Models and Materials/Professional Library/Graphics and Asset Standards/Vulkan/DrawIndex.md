---
title: "DrawIndex"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# DrawIndex

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
DrawIndex - Index of the current draw

## Description

`DrawIndex`::

Decorating a variable with the `DrawIndex` built-in will make that
variable contain the integer value corresponding to the zero-based index of
the draw that invoked the current
task, mesh, or
vertex shader invocation.
For _indirect drawing commands_, `DrawIndex` begins at zero and
increments by one for each draw executed.
The number of draws is given by the `drawCount` parameter.
For _direct drawing commands_,
if [vkCmdDrawMultiEXT](vkCmdDrawMultiEXT.md) or [vkCmdDrawMultiIndexedEXT](vkCmdDrawMultiIndexedEXT.md) is used, this
variable contains the integer value corresponding to the zero-based index of
the draw.
Otherwise
`DrawIndex` is always zero.
`DrawIndex` is dynamically uniform.

When task or mesh shaders are used, only the first active stage will have
proper access to the variable.
The value read by other stages is poison.

### Valid Usage
  * 
    The `DrawIndex` decoration must be used only within the `Vertex`,
    `MeshEXT`, `TaskEXT`, `MeshNV`, or `TaskNV` {ExecutionModel}
  * 
    The variable decorated with `DrawIndex` must be declared using the
    `Input` {StorageClass}
  * 
    The variable decorated with `DrawIndex` must be declared as a scalar
    32-bit integer value

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#DrawIndex).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdDrawMultiEXT](vkCmdDrawMultiEXT.md), [vkCmdDrawMultiIndexedEXT](vkCmdDrawMultiIndexedEXT.md).

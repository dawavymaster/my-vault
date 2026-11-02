---
title: "WorkgroupSize"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# WorkgroupSize

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
WorkgroupSize - Size of a workgroup

## Description

`WorkgroupSize`::

**NOTE**
SPIR-V 1.6 deprecated `WorkgroupSize` in favor of using the
`LocalSizeId` Execution Mode instead.
Support for `LocalSizeId` was added with ``VK_KHR_maintenance4`` and
promoted to core in Version 1.3.

Decorating an object with the `WorkgroupSize` built-in decoration will
make that object contain the dimensions of a local workgroup.
If an object is decorated with the `WorkgroupSize` decoration, this takes
precedence over any `LocalSize`
or `LocalSizeId`
execution mode.

### Valid Usage
  * 
    The `WorkgroupSize` decoration must be used only within the
    `GLCompute`, `MeshEXT`, `TaskEXT`, `MeshNV`, or `TaskNV`
    {ExecutionModel}
  * 
    The variable decorated with `WorkgroupSize` must be a specialization
    constant or a constant
  * 
    The variable decorated with `WorkgroupSize` must be declared as a
    three-component vector of 32-bit integer values
  * 
    If the `TileShadingRateQCOM` `Execution` `Mode` is used,
    variables decorated with `WorkgroupSize` must be declared using the
    `Input` {StorageClass}

## See Also

No cross-references are available

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#WorkgroupSize).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md).

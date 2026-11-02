---
title: "vkCreateAccelerationStructureNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkCreateAccelerationStructureNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateAccelerationStructureNV - Create a new acceleration structure object

## C Specification

To create acceleration structures, call:

```c
VkResult vkCreateAccelerationStructureNV(
    VkDevice                                    device,
    const VkAccelerationStructureCreateInfoNV*  pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkAccelerationStructureNV*                  pAccelerationStructure);
```

## Parameters

  * `device` is the logical device that creates the buffer object.
  * `pCreateInfo` is a pointer to a
    [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md) structure containing
    parameters affecting creation of the acceleration structure.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pAccelerationStructure` is a pointer to a
    `VkAccelerationStructureNV` handle in which the resulting
    acceleration structure object is returned.

## Description

Similarly to other objects in Vulkan, the acceleration structure creation
merely creates an object with a specific "`shape`" as specified by the
information in [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md) and `compactedSize`
in `pCreateInfo`.

Once memory has been bound to the acceleration structure using
`vkBindAccelerationStructureMemoryNV`, that memory is populated by calls
to [vkCmdBuildAccelerationStructureNV](vkCmdBuildAccelerationStructureNV.md) and
[vkCmdCopyAccelerationStructureNV](vkCmdCopyAccelerationStructureNV.md).

Acceleration structure creation uses the count and type information from the
geometries, but does not use the data references in the structures.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pAccelerationStructure` must be a valid pointer to a `VkAccelerationStructureNV` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_ray_tracing, [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md), `VkAccelerationStructureNV`, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateAccelerationStructureNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfoNV](VkAccelerationStructureCreateInfoNV.md), [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md), [vkCmdBuildAccelerationStructureNV](vkCmdBuildAccelerationStructureNV.md), [vkCmdCopyAccelerationStructureNV](vkCmdCopyAccelerationStructureNV.md).

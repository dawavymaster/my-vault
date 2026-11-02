---
title: "vkGetAccelerationStructureHandleNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetAccelerationStructureHandleNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetAccelerationStructureHandleNV - Get opaque acceleration structure handle

## C Specification

To allow constructing geometry instances with device code if desired, we
need to be able to query an opaque handle for an acceleration structure.
This handle is a value of 8 bytes.
To get this handle, call:

```c
VkResult vkGetAccelerationStructureHandleNV(
    VkDevice                                    device,
    VkAccelerationStructureNV                   accelerationStructure,
    size_t                                      dataSize,
    void*                                       pData);
```

## Parameters

  * `device` is the logical device that owns the acceleration
    structures.
  * `accelerationStructure` is the acceleration structure.
  * `dataSize` is the size in bytes of the buffer pointed to by
    `pData`.
  * `pData` is a pointer to an application-allocated buffer where the
    results will be written.

## Description

### Valid Usage
  * 
    `dataSize` must be large enough to contain the result of the query,
    as described above
  * 
    `accelerationStructure` must be bound completely and contiguously
    to a single `VkDeviceMemory` object via
    `vkBindAccelerationStructureMemoryNV`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `accelerationStructure` must be a valid `VkAccelerationStructureNV` handle
*  `pData` must be a valid pointer to an array of `dataSize` bytes
*  `dataSize` must be greater than `0`
*  `accelerationStructure` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_NV_ray_tracing, `VkAccelerationStructureNV`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetAccelerationStructureHandleNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).

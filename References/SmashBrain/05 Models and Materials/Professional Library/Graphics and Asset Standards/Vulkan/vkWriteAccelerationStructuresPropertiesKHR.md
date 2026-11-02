---
title: "vkWriteAccelerationStructuresPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkWriteAccelerationStructuresPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkWriteAccelerationStructuresPropertiesKHR - Query acceleration structure meta-data on the host

## C Specification

To query acceleration structure size parameters on the host, call:

WARNING: This functionality is superseded by vkCmdWriteAccelerationStructuresPropertiesKHR. See Legacy Functionality for more information.

```c
VkResult vkWriteAccelerationStructuresPropertiesKHR(
    VkDevice                                    device,
    uint32_t                                    accelerationStructureCount,
    const VkAccelerationStructureKHR*           pAccelerationStructures,
    VkQueryType                                 queryType,
    size_t                                      dataSize,
    void*                                       pData,
    size_t                                      stride);
```

## Parameters

  * `device` is the device which owns the acceleration structures in
    `pAccelerationStructures`.
  * `accelerationStructureCount` is the count of acceleration structures
    for which to query the property.
  * `pAccelerationStructures` is a pointer to an array of existing
    previously built acceleration structures.
  * `queryType` is a [VkQueryType](VkQueryType.md) value specifying the property to
    be queried.
  * `dataSize` is the size in bytes of the buffer pointed to by
    `pData`.
  * `pData` is a pointer to an application-allocated buffer where the
    results will be written.
  * `stride` is the stride in bytes between results for individual
    queries within `pData`.

## Description

This command fulfills the same task as
[vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md) but is executed by the
host.

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructureHostCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructureHostCommands)
    feature must be enabled

  * 
    All acceleration structures in `pAccelerationStructures` must have
    been built with
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_COMPACTION_BIT_KHR` if
    `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_KHR`
  * 
    `queryType` must be
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SIZE_KHR`,
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_BOTTOM_LEVEL_POINTERS_KHR`,
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_KHR`, or
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_SIZE_KHR`
  * 
    All acceleration structures in `pAccelerationStructures` must have
    been built with `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR` if
    `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_BOTTOM_LEVEL_POINTERS_KHR`
  * 
    Each element of `pAccelerationStructures` must be fully backed by
    physical memory
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_KHR`, then
    `stride` must be a multiple of the size of `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_KHR`, then
    `pData` must point to a `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_SIZE_KHR`, then
    `stride` must be a multiple of the size of `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_SIZE_KHR`, then
    `pData` must point to a `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SIZE_KHR`, then `stride`
    must be a multiple of the size of `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SIZE_KHR`, then `pData`
    must point to a `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_BOTTOM_LEVEL_POINTERS_KHR`,
    then `stride` must be a multiple of the size of
    `VkDeviceSize`
  * 
    If `queryType` is
    `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_SERIALIZATION_BOTTOM_LEVEL_POINTERS_KHR`,
    then `pData` must point to a `VkDeviceSize`
  * 
    `dataSize` must be greater than or equal to
    $`accelerationStructureCount`*`stride`$
  * 
    Each element of `pAccelerationStructures` must be bound to
    host-visible device memory
  * 
    Each acceleration structure in `pAccelerationStructures` must have
    been created with [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md)
  * 
    Each element of `pAccelerationStructures` must be bound to memory
    that was not allocated with multiple instances
  * 
    All acceleration structures in `pAccelerationStructures` must have
    been constructed prior to the execution of this command

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pAccelerationStructures` must be a valid pointer to an array of `accelerationStructureCount` valid `VkAccelerationStructureKHR` handles
*  `queryType` must be a valid [VkQueryType](VkQueryType.md) value
*  `pData` must be a valid pointer to an array of `dataSize` bytes
*  `accelerationStructureCount` must be greater than `0`
*  `dataSize` must be greater than `0`
*  Each element of `pAccelerationStructures` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_acceleration_structure, `VkAccelerationStructureKHR`, `VkDevice`, [VkQueryType](VkQueryType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWriteAccelerationStructuresPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkQueryType](VkQueryType.md), [VkResult](VkResult.md), [vkCmdWriteAccelerationStructuresPropertiesKHR](vkCmdWriteAccelerationStructuresPropertiesKHR.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md).

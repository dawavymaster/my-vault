---
title: "VkQueryPoolPerformanceCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# VkQueryPoolPerformanceCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkQueryPoolPerformanceCreateInfoKHR - Structure specifying parameters of a newly created performance query pool

## C Specification

The `VkQueryPoolPerformanceCreateInfoKHR` structure is defined as:

```c
typedef struct VkQueryPoolPerformanceCreateInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           queueFamilyIndex;
    uint32_t           counterIndexCount;
    const uint32_t*    pCounterIndices;
} VkQueryPoolPerformanceCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `queueFamilyIndex` is the queue family index to create this
    performance query pool for.
  * `counterIndexCount` is the length of the `pCounterIndices`
    array.
  * `pCounterIndices` is a pointer to an array of indices into the
    [vkEnumeratePhysicalDeviceQueueFamilyPerformanceQueryCountersKHR](vkEnumeratePhysicalDeviceQueueFamilyPerformanceQueryCountersKHR.md)::`pCounters`
    to enable in this performance query pool.

## Description

### Valid Usage
  * 
    `queueFamilyIndex` must be a valid queue family index of the device
  * 
    The [`performanceCounterQueryPools`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-performanceCounterQueryPools) feature must be enabled
  * 
    Each element of `pCounterIndices` must be in the range of counters
    reported by
    [vkEnumeratePhysicalDeviceQueueFamilyPerformanceQueryCountersKHR](vkEnumeratePhysicalDeviceQueueFamilyPerformanceQueryCountersKHR.md)
    for the queue family specified in `queueFamilyIndex`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_QUERY_POOL_PERFORMANCE_CREATE_INFO_KHR`
*  `pCounterIndices` must be a valid pointer to an array of `counterIndexCount` `uint32_t` values
*  `counterIndexCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md)

## See Also

reflink:VK_KHR_performance_query, [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR](vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkQueryPoolPerformanceCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueryPoolCreateInfo](VkQueryPoolCreateInfo.md), [VkStructureType](VkStructureType.md), [vkEnumeratePhysicalDeviceQueueFamilyPerformanceQueryCountersKHR](vkEnumeratePhysicalDeviceQueueFamilyPerformanceQueryCountersKHR.md), [vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR](vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR.md).

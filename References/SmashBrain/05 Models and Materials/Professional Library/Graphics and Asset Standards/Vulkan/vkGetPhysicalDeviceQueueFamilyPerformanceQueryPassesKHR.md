---
title: "vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR - Reports the number of passes required for a performance query pool type

## C Specification

To query the number of passes required to query a performance query pool on
a physical device, call:

```c
void vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR(
    VkPhysicalDevice                            physicalDevice,
    const VkQueryPoolPerformanceCreateInfoKHR*  pPerformanceQueryCreateInfo,
    uint32_t*                                   pNumPasses);
```

## Parameters

  * `physicalDevice` is the handle to the physical device whose queue
    family performance query counter properties will be queried.
  * `pPerformanceQueryCreateInfo` is a pointer to a
    [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md) of the performance query that
    is to be created.
  * `pNumPasses` is a pointer to an integer related to the number of
    passes required to query the performance query pool, as described below.

## Description

The `pPerformanceQueryCreateInfo` member
[VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md)::`queueFamilyIndex` must be a
queue family of `physicalDevice`.
The number of passes required to capture the counters specified in the
`pPerformanceQueryCreateInfo` member
[VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md)::`pCounterIndices` is returned
in `pNumPasses`.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pPerformanceQueryCreateInfo` must be a valid pointer to a valid [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md) structure
*  `pNumPasses` must be a valid pointer to a `uint32_t` value

## See Also

reflink:VK_KHR_performance_query, [VkPhysicalDevice](VkPhysicalDevice.md), [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceQueueFamilyPerformanceQueryPassesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkQueryPoolPerformanceCreateInfoKHR](VkQueryPoolPerformanceCreateInfoKHR.md).

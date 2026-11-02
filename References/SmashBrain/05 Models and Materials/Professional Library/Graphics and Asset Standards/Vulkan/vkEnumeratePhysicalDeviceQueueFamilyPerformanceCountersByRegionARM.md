---
title: "vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM - Reports properties of the by region performance counters available on a queue family of a device

## C Specification

To enumerate the by region performance counters available on a queue family
of a physical device, call:

```c
VkResult vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM(
    VkPhysicalDevice                            physicalDevice,
    uint32_t                                    queueFamilyIndex,
    uint32_t*                                   pCounterCount,
    VkPerformanceCounterARM*                    pCounters,
    VkPerformanceCounterDescriptionARM*         pCounterDescriptions);
```

## Parameters

  * `physicalDevice` is the handle to the physical device whose queue
    family by region performance counter properties will be queried.
  * `queueFamilyIndex` is the index into the queue family of the
    physical device we want to get properties for.
  * `pCounterCount` is a pointer to an integer related to the number of
    counters available or queried, as described below.
  * `pCounters` is either `NULL` or a pointer to an array of
    `VkPerformanceCounterARM` structures.
  * `pCounterDescriptions` is either `NULL` or a pointer to an array of
    `VkPerformanceCounterDescriptionARM` structures.

## Description

If `pCounters` is `NULL` and `pCounterDescriptions` is `NULL`, then
the number of counters available is returned in `pCounterCount`.
Otherwise, `pCounterCount` must point to a variable set by the
application to the number of elements in the `pCounters`,
`pCounterDescriptions`, or both arrays and on return the variable is
overwritten with the number of structures actually written out.
If `pCounterCount` is less than the number of counters available, at
most `pCounterCount` structures will be written, and `VK_INCOMPLETE`
will be returned instead of `VK_SUCCESS`, to indicate that not all the
available counters were returned.

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pCounterCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pCounterCount` is not `0`, and `pCounters` is not `NULL`, `pCounters` must be a valid pointer to an array of `pCounterCount` `VkPerformanceCounterARM` structures
*  If the value referenced by `pCounterCount` is not `0`, and `pCounterDescriptions` is not `NULL`, `pCounterDescriptions` must be a valid pointer to an array of `pCounterCount` `VkPerformanceCounterDescriptionARM` structures

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INITIALIZATION_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_ARM_performance_counters_by_region, `VkPerformanceCounterARM`, `VkPerformanceCounterDescriptionARM`, [VkPhysicalDevice](VkPhysicalDevice.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkEnumeratePhysicalDeviceQueueFamilyPerformanceCountersByRegionARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).

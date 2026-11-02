---
title: "vkGetPastPresentationTimingEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPastPresentationTimingEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPastPresentationTimingEXT - Obtain timing of previously-presented images

## C Specification

Because of the asynchronous nature of the presentation engine, the timing
information for a given [vkQueuePresentKHR](vkQueuePresentKHR.md) command may only become
available some time after the presentation has occurred.
These time values should be asynchronously queried, and are returned if
available.
All time values are in nanoseconds, according to the time-domain being used.

To asynchronously query the presentation engine for newly-available timing
information about one or more previous presents to a given swapchain, call:

```c
VkResult vkGetPastPresentationTimingEXT(
    VkDevice                                    device,
    const VkPastPresentationTimingInfoEXT*      pPastPresentationTimingInfo,
    VkPastPresentationTimingPropertiesEXT*      pPastPresentationTimingProperties);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `pPastPresentationTimingInfo` is a pointer to an instance of the
    `VkPastPresentationTimingInfoEXT` structure.
  * `pPastPresentationTimingProperties` is a pointer to an instance of
    the [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md) structure.

## Description

If upon return the value of
[VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md)::`presentationTimingCount`
is less than the number of available timing records for the given
`VkPastPresentationTimingInfoEXT`::`swapchain`, `VK_INCOMPLETE`
is returned instead of `VK_SUCCESS` to indicate that not all the
available values were returned.

Upon return, zero or more slots of the `swapchain` internal timing
results queue, equal to the number of entries written to
[VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md)::`pPresentationTimings` for
which `reportComplete` is `VK_TRUE`, are made available for future
[vkQueuePresentKHR](vkQueuePresentKHR.md) calls.
Elements of `pPresentationTimings` are arranged in ascending order of
present ids.

Timing information may become available out of order with regards to their
associated [vkQueuePresentKHR](vkQueuePresentKHR.md) order.
`VK_PAST_PRESENTATION_TIMING_ALLOW_OUT_OF_ORDER_RESULTS_BIT_EXT` can be
set in `VkPastPresentationTimingInfoEXT`::`flags` to allow
`vkGetPastPresentationTimingEXT` to return results in that same order.
Otherwise, results are returned in the order of their associated
[vkQueuePresentKHR](vkQueuePresentKHR.md) calls.

There is no requirement for any precise timing relationship between the
completion of a present stage and the availability of any associated timing
information.
However, results must be made available in finite time.

As an exception to the normal rules for objects which are externally
synchronized, `swapchain` may be simultaneously used by other threads
in calls to functions other than [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md) and
[vkCreateSwapchainKHR](vkCreateSwapchainKHR.md) with `swapchain` used as an
`oldSwapchain`.
Access to the swapchain timing information must be atomic within the
implementation.

### Valid Usage
  * 
    If `VK_PAST_PRESENTATION_TIMING_ALLOW_OUT_OF_ORDER_RESULTS_BIT_EXT`
    is set in `VkPastPresentationTimingInfoEXT`::`flags`, the
    `presentStageCount` value of each element of
    [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md)::`pPresentationTimings`
    must be at least the maximum number of present stages set in
    [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md)::`presentStageQueries` among all
    [vkQueuePresentKHR](vkQueuePresentKHR.md) calls, with a non-zero
    `presentStageQueries`, for which complete results have not been
    returned yet by a previous call
  * 
    If `VK_PAST_PRESENTATION_TIMING_ALLOW_OUT_OF_ORDER_RESULTS_BIT_EXT`
    is not set in `VkPastPresentationTimingInfoEXT`::`flags`, the
    `presentStageCount` value of each element of
    [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md)::`pPresentationTimings`
    must be at least the number of present stages set in
    [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md)::`presentStageQueries` for the earliest
    call to [vkQueuePresentKHR](vkQueuePresentKHR.md), with a non-zero
    `presentStageQueries`, that corresponds to that element's index and
    for which complete results have not been returned yet by a previous call

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pPastPresentationTimingInfo` must be a valid pointer to a valid `VkPastPresentationTimingInfoEXT` structure
*  `pPastPresentationTimingProperties` must be a valid pointer to a [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md) structure

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_OUT_OF_DATE_KHR`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_present_timing, `VkDevice`, `VkPastPresentationTimingInfoEXT`, [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPastPresentationTimingEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPastPresentationTimingPropertiesEXT](VkPastPresentationTimingPropertiesEXT.md), [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md), [VkResult](VkResult.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

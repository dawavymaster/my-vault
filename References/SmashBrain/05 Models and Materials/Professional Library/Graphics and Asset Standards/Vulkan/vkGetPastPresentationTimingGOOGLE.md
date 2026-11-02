---
title: "vkGetPastPresentationTimingGOOGLE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPastPresentationTimingGOOGLE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPastPresentationTimingGOOGLE - Obtain timing of a previously-presented image

## C Specification

The implementation will maintain a limited amount of history of timing
information about previous presents.
Because of the asynchronous nature of the presentation engine, the timing
information for a given [vkQueuePresentKHR](vkQueuePresentKHR.md) command will become
available some time later.
These time values can be asynchronously queried, and will be returned if
available.
All time values are in nanoseconds, relative to a monotonically-increasing
clock (e.g. `CLOCK_MONOTONIC` (see clock_gettime(2)) on Android and Linux).

To asynchronously query the presentation engine, for newly-available timing
information about one or more previous presents to a given swapchain, call:

```c
VkResult vkGetPastPresentationTimingGOOGLE(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    uint32_t*                                   pPresentationTimingCount,
    VkPastPresentationTimingGOOGLE*             pPresentationTimings);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the swapchain to obtain presentation timing
    information duration for.
  * `pPresentationTimingCount` is a pointer to an integer related to the
    number of [VkPastPresentationTimingGOOGLE](VkPastPresentationTimingGOOGLE.md) structures to query, as
    described below.
  * `pPresentationTimings` is either `NULL` or a pointer to an array of
    [VkPastPresentationTimingGOOGLE](VkPastPresentationTimingGOOGLE.md) structures.

## Description

If `pPresentationTimings` is `NULL`, then the number of newly-available
timing records for the given `swapchain` is returned in
`pPresentationTimingCount`.
Otherwise, `pPresentationTimingCount` must point to a variable set by
the user to the number of elements in the `pPresentationTimings` array,
and on return the variable is overwritten with the number of structures
actually written to `pPresentationTimings`.
If the value of `pPresentationTimingCount` is less than the number of
newly-available timing records, at most `pPresentationTimingCount`
structures will be written, and `VK_INCOMPLETE` will be returned instead
of `VK_SUCCESS`, to indicate that not all the available timing records
were returned.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `pPresentationTimingCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPresentationTimingCount` is not `0`, and `pPresentationTimings` is not `NULL`, `pPresentationTimings` must be a valid pointer to an array of `pPresentationTimingCount` [VkPastPresentationTimingGOOGLE](VkPastPresentationTimingGOOGLE.md) structures
*  `swapchain` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_OUT_OF_DATE_KHR`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_GOOGLE_display_timing, `VkDevice`, [VkPastPresentationTimingGOOGLE](VkPastPresentationTimingGOOGLE.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPastPresentationTimingGOOGLE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPastPresentationTimingGOOGLE](VkPastPresentationTimingGOOGLE.md), [VkResult](VkResult.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

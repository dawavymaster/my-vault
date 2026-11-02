---
title: "vkSetSwapchainPresentTimingQueueSizeEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkSetSwapchainPresentTimingQueueSizeEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkSetSwapchainPresentTimingQueueSizeEXT - Allocate memory for the swapchain-internal timing results queue

## C Specification

In order to collect timing information about presentation, a swapchain needs
an internal queue to store asynchronously updated results until applications
collect them.

To allocate the swapchain's internal timing results queue, call:

```c
VkResult vkSetSwapchainPresentTimingQueueSizeEXT(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    uint32_t                                    size);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the swapchain to allocate a results queue for.
  * `size` is the requested number of slots in the internal results
    queue.

## Description

If this function is called multiple times, the internal queue is reallocated
to fit the new `size`.
If the new `size` is less than the current number of outstanding
results, `VK_NOT_READY` is returned and no allocation is performed.

### Valid Usage
  * 
    `swapchain` must have been created with
    [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`flags` containing
    `VK_SWAPCHAIN_CREATE_PRESENT_TIMING_BIT_EXT`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `swapchain` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

### Return Codes
Success::
* `VK_NOT_READY`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_present_timing, `VkDevice`, [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkSetSwapchainPresentTimingQueueSizeEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [VkSwapchainKHR](VkSwapchainKHR.md).

---
title: "vkWaitForPresentKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkWaitForPresentKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkWaitForPresentKHR - Wait for presentation

## C Specification

When the [`presentWait`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentWait) feature is enabled, an
application can wait for an image to be presented to the user by first
specifying a presentId for the target presentation by adding a
[VkPresentIdKHR](VkPresentIdKHR.md) structure to the `pNext` chain of the
[VkPresentInfoKHR](VkPresentInfoKHR.md) structure and then waiting for that presentation to
complete by calling:

```c
VkResult vkWaitForPresentKHR(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    uint64_t                                    presentId,
    uint64_t                                    timeout);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the non-retired swapchain on which an image was
    queued for presentation.
  * `presentId` is the presentation presentId to wait for.
  * `timeout` is the timeout period in units of nanoseconds.
    `timeout` is adjusted to the closest value allowed by the
    implementation-dependent timeout accuracy, which may be substantially
    longer than one nanosecond, and may be longer than the requested
    period.

## Description

The call to `vkWaitForPresentKHR` will block until either the presentId
associated with `swapchain` is greater than or equal to `presentId`,
or `timeout` nanoseconds passes.
When the swapchain becomes OUT_OF_DATE, the call will either return
`VK_SUCCESS` (if the image was delivered to the presentation engine and
may have been presented to the user) or will return early with status
`VK_ERROR_OUT_OF_DATE_KHR` (if the image could not be presented to the
user).

There is no requirement for any precise timing relationship between the
presentation of the image to the user and the update of the presentId value,
but implementations should make this as close as possible to the
presentation of the first pixel in the next image being presented to the
user.

For `VK_PRESENT_MODE_MAILBOX_KHR` (or other present mode where images
may be replaced in the presentation queue) any wait of this type associated
with such an image must be signaled no later than a wait associated with
the replacing image would be signaled.

As an exception to the normal rules for objects which are externally
synchronized, the `swapchain` passed to `vkWaitForPresentKHR` may
be simultaneously used by other threads in calls to functions other than
[vkDestroySwapchainKHR](vkDestroySwapchainKHR.md).
Access to the swapchain data associated with this extension must be atomic
within the implementation.

### Valid Usage
  * 
    `swapchain` must not be in the retired state
  * 
    The [`presentWait`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentWait) feature must be enabled

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `swapchain` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

### Return Codes
Success::
* `VK_SUBOPTIMAL_KHR`
* `VK_SUCCESS`
* `VK_TIMEOUT`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_FULL_SCREEN_EXCLUSIVE_MODE_LOST_EXT`
* `VK_ERROR_OUT_OF_DATE_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_present_wait, `VkDevice`, [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWaitForPresentKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentIdKHR](VkPresentIdKHR.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkResult](VkResult.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md).

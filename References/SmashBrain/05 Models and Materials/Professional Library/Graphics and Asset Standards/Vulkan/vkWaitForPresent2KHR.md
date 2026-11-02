---
title: "vkWaitForPresent2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkWaitForPresent2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkWaitForPresent2KHR - Wait for presentation

## C Specification

When the `VkSurfaceCapabilitiesPresentWait2KHR` surface capability is
present for a given surface, an application can wait for an image to be
presented to the user by first specifying a `presentId` for the target
presentation by adding a [VkPresentId2KHR](VkPresentId2KHR.md) structure to the `pNext`
chain of the [VkPresentInfoKHR](VkPresentInfoKHR.md) structure and then waiting for that
presentation to complete by calling:

```c
VkResult vkWaitForPresent2KHR(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    const VkPresentWait2InfoKHR*                pPresentWait2Info);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the non-retired swapchain on which an image was
    queued for presentation.
  * `pPresentWait2Info` is a pointer to a `VkPresentWait2InfoKHR`
    structure specifying the parameters of the wait.

## Description

`vkWaitForPresent2KHR` waits for the presentation engine to have begun
presentation of the presentation request associated with the
`VkPresentWait2InfoKHR`::`presentId` on `swapchain`, or for
`VkPresentWait2InfoKHR`::`timeout` to have expired.

The wait request will complete when the timeout expires, or after the
corresponding presentation request has either taken effect within the
presentation engine or has been replaced without presentation.

The timing relationship between the presentation of the image to the user
and the wait request completing is implementation-dependent due to
variations in window system implementations.

If the `swapchain` becomes `VK_ERROR_OUT_OF_DATE_KHR` either before
or during this call, the call may either return `VK_SUCCESS` (if the
image was delivered to the presentation engine and may have been presented
to the user) or return early with status `VK_ERROR_OUT_OF_DATE_KHR` (if
the image could not be presented to the user).

As an exception to the normal rules for objects which are externally
synchronized, the `swapchain` passed to `vkWaitForPresent2KHR` may
be simultaneously used by other threads in calls to functions other than
[vkDestroySwapchainKHR](vkDestroySwapchainKHR.md).
Access to the swapchain data associated with this extension must be atomic
within the implementation.

### Valid Usage
  * 
    The [`presentWait2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentWait2) feature must be
    enabled
  * 
    The `VkSurfaceCapabilitiesPresentWait2KHR` surface capability must
    be present for the underlying surface
  * 
    The swapchain must have been created with
    `VK_SWAPCHAIN_CREATE_PRESENT_WAIT_2_BIT_KHR` bit set in the
    [VkSwapchainCreateFlagBitsKHR](VkSwapchainCreateFlagBitsKHR.md) field
  * 
    The `presentId` value must have been associated with a
    [vkQueuePresentKHR](vkQueuePresentKHR.md) request on the `swapchain` which returned a
    non-error value

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `pPresentWait2Info` must be a valid pointer to a valid `VkPresentWait2InfoKHR` structure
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

reflink:VK_KHR_present_wait2, `VkDevice`, `VkPresentWait2InfoKHR`, [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWaitForPresent2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentId2KHR](VkPresentId2KHR.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkResult](VkResult.md), [VkSwapchainCreateFlagBitsKHR](VkSwapchainCreateFlagBitsKHR.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

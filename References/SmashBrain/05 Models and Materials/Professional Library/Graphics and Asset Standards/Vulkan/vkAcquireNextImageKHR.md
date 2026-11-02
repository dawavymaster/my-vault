---
title: "vkAcquireNextImageKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkAcquireNextImageKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkAcquireNextImageKHR - Retrieve the index of the next available presentable image

## C Specification

To acquire an available presentable image to use, and retrieve the index of
that image, call:

```c
VkResult vkAcquireNextImageKHR(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    uint64_t                                    timeout,
    VkSemaphore                                 semaphore,
    VkFence                                     fence,
    uint32_t*                                   pImageIndex);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the non-retired swapchain from which an image is
    being acquired.
  * `timeout` specifies how long the function waits, in nanoseconds, if
    no image is available.
  * `semaphore` is dlink:VK_NULL_HANDLE or a semaphore defining a
    [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling).
  * `fence` is dlink:VK_NULL_HANDLE or a fence to signal.
  * `pImageIndex` is a pointer to a `uint32_t` in which the index of
    the next image to use (i.e. an index into the array of images returned
    by [vkGetSwapchainImagesKHR](vkGetSwapchainImagesKHR.md)) is returned.

## Description

If the `swapchain` has been created with the
`VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_KHR` flag, the image
whose index is returned in `pImageIndex` will be fully backed by memory
before this call returns to the application, as if it is bound completely
and contiguously to a single `VkDeviceMemory` object.

If `semaphore` defines a
[semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling), its
first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes acquisition of the image.

### Valid Usage
  * 
    `swapchain` must not be in the retired state
  * 
    If `semaphore` is not dlink:VK_NULL_HANDLE, it must be unsignaled
  * 
    If `semaphore` is not dlink:VK_NULL_HANDLE, it must not have any
    uncompleted signal or wait operations pending
  * 
    If `fence` is not dlink:VK_NULL_HANDLE, `fence` must be
    unsignaled
  * 
    If `fence` is not dlink:VK_NULL_HANDLE, `fence` must not be
    associated with any other queue command that has not yet completed
    execution on that queue
  * 
    `semaphore` and `fence` must not both be equal to
    dlink:VK_NULL_HANDLE
  * 
    If [forward progress](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#swapchain-acquire-forward-progress) cannot be
    guaranteed for the `surface` used to create the `swapchain`
    member of `pAcquireInfo`, `timeout` must not be `UINT64_MAX`
  * 
    `semaphore` must have a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_BINARY`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  If `semaphore` is not dlink:VK_NULL_HANDLE, `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `fence` is not dlink:VK_NULL_HANDLE, `fence` must be a valid [VkFence](VkFence.md) handle
*  `pImageIndex` must be a valid pointer to a `uint32_t` value
*  `swapchain` must have been created, allocated, or retrieved from `device`
*  If `semaphore` is a valid handle, it must have been created, allocated, or retrieved from `device`
*  If `fence` is a valid handle, it must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized
* {externsyncprefix} `semaphore` must be externally synchronized
* {externsyncprefix} `fence` must be externally synchronized

### Return Codes
Success::
* `VK_NOT_READY`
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

reflink:VK_KHR_swapchain, `VkDevice`, [VkFence](VkFence.md), [VkSemaphore](VkSemaphore.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkAcquireNextImageKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFence](VkFence.md), [VkResult](VkResult.md), [VkSemaphore](VkSemaphore.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkGetSwapchainImagesKHR](vkGetSwapchainImagesKHR.md).

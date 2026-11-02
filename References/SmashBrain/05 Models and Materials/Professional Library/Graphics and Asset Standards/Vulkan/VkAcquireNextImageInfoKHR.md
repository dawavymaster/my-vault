---
title: "VkAcquireNextImageInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkAcquireNextImageInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAcquireNextImageInfoKHR - Structure specifying parameters of the acquire

## C Specification

The `VkAcquireNextImageInfoKHR` structure is defined as:

```c
typedef struct VkAcquireNextImageInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkSwapchainKHR     swapchain;
    uint64_t           timeout;
    VkSemaphore        semaphore;
    VkFence            fence;
    uint32_t           deviceMask;
} VkAcquireNextImageInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchain` is a non-retired swapchain from which an image is
    acquired.
  * `timeout` specifies how long the function waits, in nanoseconds, if
    no image is available.
  * `semaphore` is dlink:VK_NULL_HANDLE or a semaphore that defines a
    [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling).
  * `fence` is dlink:VK_NULL_HANDLE or a fence to signal.
  * `deviceMask` is a mask of physical devices for which the swapchain
    image will be ready to use when the semaphore or fence is signaled.

## Description

If [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md) is used, the device mask is considered to
include all physical devices in the logical device.

**NOTE**
[vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md) signals at most one semaphore, even if the
application requests waiting for multiple physical devices to be ready via
the `deviceMask`.
However, only a single physical device can wait on that semaphore, since
the semaphore becomes unsignaled when the wait succeeds.
For other physical devices to wait for the image to be ready, it is
necessary for the application to submit semaphore signal operation(s) to
that first physical device to signal additional semaphore(s) after the wait
succeeds, which the other physical device(s) can wait upon.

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
    `deviceMask` must be a valid device mask
  * 
    `deviceMask` must not be zero
  * 
    `semaphore` must have a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_BINARY`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACQUIRE_NEXT_IMAGE_INFO_KHR`
*  `pNext` must be `NULL`
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  If `semaphore` is not dlink:VK_NULL_HANDLE, `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `fence` is not dlink:VK_NULL_HANDLE, `fence` must be a valid [VkFence](VkFence.md) handle
*  Each of `fence`, `semaphore`, and `swapchain` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized
* {externsyncprefix} `semaphore` must be externally synchronized
* {externsyncprefix} `fence` must be externally synchronized

## See Also

reflink:VK_KHR_device_group, reflink:VK_KHR_swapchain, reflink:VK_VERSION_1_1, [VkFence](VkFence.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAcquireNextImageInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFence](VkFence.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md).

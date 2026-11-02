---
title: "vkCreateWin32SurfaceKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkCreateWin32SurfaceKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateWin32SurfaceKHR - Create a VkSurfaceKHR object for a Win32 native window

## C Specification

To create a `VkSurfaceKHR` object for a Win32 window, call:

```c
VkResult vkCreateWin32SurfaceKHR(
    VkInstance                                  instance,
    const VkWin32SurfaceCreateInfoKHR*          pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkSurfaceKHR*                               pSurface);
```

## Parameters

  * `instance` is the instance to associate the surface with.
  * `pCreateInfo` is a pointer to a `VkWin32SurfaceCreateInfoKHR`
    structure containing parameters affecting the creation of the surface
    object.
  * `pAllocator` is the allocator used for host memory allocated for the
    surface object when there is no more specific allocator available (see
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation)).
  * `pSurface` is a pointer to a `VkSurfaceKHR` handle in which the
    created surface object is returned.

## Description

### Valid Usage (Implicit)
*  `instance` must be a valid `VkInstance` handle
*  `pCreateInfo` must be a valid pointer to a valid `VkWin32SurfaceCreateInfoKHR` structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pSurface` must be a valid pointer to a `VkSurfaceKHR` handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

Some Vulkan functions may call the `SendMessage` system API when
interacting with a `VkSurfaceKHR` through a [VkSwapchainKHR](VkSwapchainKHR.md).
In a multithreaded environment, calling `SendMessage` from a thread that is
not the thread associated with `pCreateInfo`->hwnd will block until the
application has processed the window message.
Thus, applications should either call these Vulkan functions on the message
pump thread, or make sure their message pump is actively running.
Failing to do so may result in deadlocks.

The functions subject to this requirement are:

  * [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md)
  * [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md)
  * [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md) and [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md)
  * [vkQueuePresentKHR](vkQueuePresentKHR.md)
  * [vkReleaseSwapchainImagesKHR](vkReleaseSwapchainImagesKHR.md)
  * `vkAcquireFullScreenExclusiveModeEXT`
  * [vkReleaseFullScreenExclusiveModeEXT](vkReleaseFullScreenExclusiveModeEXT.md)
  * [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md)

## See Also

reflink:VK_KHR_win32_surface, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkInstance`, `VkSurfaceKHR`, `VkWin32SurfaceCreateInfoKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateWin32SurfaceKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkDestroySwapchainKHR](vkDestroySwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md), [vkReleaseFullScreenExclusiveModeEXT](vkReleaseFullScreenExclusiveModeEXT.md), [vkReleaseSwapchainImagesKHR](vkReleaseSwapchainImagesKHR.md), [vkSetHdrMetadataEXT](vkSetHdrMetadataEXT.md).

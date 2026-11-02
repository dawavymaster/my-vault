---
title: "vkDestroySwapchainKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkDestroySwapchainKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDestroySwapchainKHR - Destroy a swapchain object

## C Specification

To destroy a swapchain object call:

```c
void vkDestroySwapchainKHR(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    const VkAllocationCallbacks*                pAllocator);
```

## Parameters

  * `device` is the `VkDevice` associated with `swapchain`.
  * `swapchain` is the swapchain to destroy.
  * `pAllocator` is the allocator used for host memory allocated for the
    swapchain object when there is no more specific allocator available (see
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation)).

## Description

The application must not destroy a swapchain until after completion of all
outstanding operations on images that were acquired from the swapchain.
`swapchain` and all associated `VkImage` handles are destroyed, and
must not be acquired or used any more by the application.
The memory of each `VkImage` will only be freed after that image is no
longer used by the presentation engine.
For example, if one image of the swapchain is being displayed in a window,
the memory for that image may not be freed until the window is destroyed,
or another swapchain is created for the window.
Destroying the swapchain does not invalidate the parent `VkSurfaceKHR`,
and a new swapchain can be created with it.

When a swapchain associated with a display surface is destroyed, if the
image most recently presented to the display surface is from the swapchain
being destroyed, then either any display resources modified by presenting
images from any swapchain associated with the display surface must be
reverted by the implementation to their state prior to the first present
performed on one of these swapchains, or such resources must be left in
their current state.

If `swapchain` has exclusive full-screen access, it is released before
the swapchain is destroyed.

### Valid Usage
  * 
    All uses of presentable images acquired from `swapchain` must have
    completed execution
  * 
    If [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `swapchain` was
    created, a compatible set of callbacks must be provided here
  * 
    If no [VkAllocationCallbacks](VkAllocationCallbacks.md) were provided when `swapchain` was
    created, `pAllocator` must be `NULL`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `swapchain` is not dlink:VK_NULL_HANDLE, `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  If `swapchain` is a valid handle, it must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

## See Also

reflink:VK_KHR_swapchain, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDestroySwapchainKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkSwapchainKHR](VkSwapchainKHR.md).

---
title: "vkCreateSharedSwapchainsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkCreateSharedSwapchainsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateSharedSwapchainsKHR - Create multiple swapchains that share presentable images

## C Specification

When the ``VK_KHR_display_swapchain`` extension is enabled, multiple
swapchains that share presentable images are created by calling:

```c
VkResult vkCreateSharedSwapchainsKHR(
    VkDevice                                    device,
    uint32_t                                    swapchainCount,
    const VkSwapchainCreateInfoKHR*             pCreateInfos,
    const VkAllocationCallbacks*                pAllocator,
    VkSwapchainKHR*                             pSwapchains);
```

## Parameters

  * `device` is the device to create the swapchains for.
  * `swapchainCount` is the number of swapchains to create.
  * `pCreateInfos` is a pointer to an array of
    [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structures specifying the parameters of
    the created swapchains.
  * `pAllocator` is the allocator used for host memory allocated for the
    swapchain objects when there is no more specific allocator available
    (see [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation)).
  * `pSwapchains` is a pointer to an array of [VkSwapchainKHR](VkSwapchainKHR.md)
    handles in which the created swapchain objects will be returned.

## Description

`vkCreateSharedSwapchainsKHR` is similar to [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md),
except that it takes an array of [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structures,
and returns an array of swapchain objects.

The swapchain creation parameters that affect the properties and number of
presentable images must match between all the swapchains.
If the displays used by any of the swapchains do not use the same
presentable image layout or are incompatible in a way that prevents sharing
images, swapchain creation will fail with the result code
`VK_ERROR_INCOMPATIBLE_DISPLAY_KHR`.
If any error occurs, no swapchains will be created.
Images presented to multiple swapchains must be re-acquired from all of
them before being modified.
After destroying one or more of the swapchains, the remaining swapchains and
the presentable images can continue to be used.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfos` must be a valid pointer to an array of `swapchainCount` valid [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structures
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pSwapchains` must be a valid pointer to an array of `swapchainCount` [VkSwapchainKHR](VkSwapchainKHR.md) handles
*  The device must have been created with at least `1` queue
*  `swapchainCount` must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_INCOMPATIBLE_DISPLAY_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_display_swapchain, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateSharedSwapchainsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkResult](VkResult.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).

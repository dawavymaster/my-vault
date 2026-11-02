---
title: "vkGetPhysicalDeviceSurfacePresentModes2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSurfacePresentModes2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSurfacePresentModes2EXT - Query supported presentation modes

## C Specification

To query the supported presentation modes for a surface combined with select
other fixed swapchain creation parameters, call:

```c
VkResult vkGetPhysicalDeviceSurfacePresentModes2EXT(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceSurfaceInfo2KHR*      pSurfaceInfo,
    uint32_t*                                   pPresentModeCount,
    VkPresentModeKHR*                           pPresentModes);
```

## Parameters

  * `physicalDevice` is the physical device that will be associated with
    the swapchain to be created, as described for
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `pSurfaceInfo` is a pointer to a
    [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) structure describing the surface
    and other fixed parameters that would be consumed by
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `pPresentModeCount` is a pointer to an integer related to the number
    of presentation modes available or queried, as described below.
  * `pPresentModes` is either `NULL` or a pointer to an array of
    [VkPresentModeKHR](VkPresentModeKHR.md) values, indicating the supported presentation
    modes.

## Description

`vkGetPhysicalDeviceSurfacePresentModes2EXT` behaves similarly to
[vkGetPhysicalDeviceSurfacePresentModesKHR](vkGetPhysicalDeviceSurfacePresentModesKHR.md), with the ability to specify
extended inputs via chained input structures.

### Valid Usage

  * 
    If the ``VK_GOOGLE_surfaceless_query`` extension is not enabled,
    `pSurfaceInfo`->surface must be a valid `VkSurfaceKHR` handle
  * 
    If `pSurfaceInfo`->surface is not dlink:VK_NULL_HANDLE,
    `pSurfaceInfo`->surface must be supported by `physicalDevice`,
    as reported by `vkGetPhysicalDeviceSurfaceSupportKHR` or an
    equivalent platform-specific mechanism

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pSurfaceInfo` must be a valid pointer to a valid [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) structure
*  `pPresentModeCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPresentModeCount` is not `0`, and `pPresentModes` is not `NULL`, `pPresentModes` must be a valid pointer to an array of `pPresentModeCount` [VkPresentModeKHR](VkPresentModeKHR.md) values

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_full_screen_exclusive, [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkPresentModeKHR](VkPresentModeKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSurfacePresentModes2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkResult](VkResult.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkGetPhysicalDeviceSurfacePresentModesKHR](vkGetPhysicalDeviceSurfacePresentModesKHR.md).

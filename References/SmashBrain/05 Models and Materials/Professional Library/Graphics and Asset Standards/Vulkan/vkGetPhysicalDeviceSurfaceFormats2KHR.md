---
title: "vkGetPhysicalDeviceSurfaceFormats2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSurfaceFormats2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSurfaceFormats2KHR - Query color formats supported by surface

## C Specification

To query the supported swapchain format tuples for a surface, call:

```c
VkResult vkGetPhysicalDeviceSurfaceFormats2KHR(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceSurfaceInfo2KHR*      pSurfaceInfo,
    uint32_t*                                   pSurfaceFormatCount,
    VkSurfaceFormat2KHR*                        pSurfaceFormats);
```

## Parameters

  * `physicalDevice` is the physical device that will be associated with
    the swapchain to be created, as described for
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `pSurfaceInfo` is a pointer to a
    [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) structure describing the surface
    and other fixed parameters that would be consumed by
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `pSurfaceFormatCount` is a pointer to an integer related to the
    number of format tuples available or queried, as described below.
  * `pSurfaceFormats` is either `NULL` or a pointer to an array of
    [VkSurfaceFormat2KHR](VkSurfaceFormat2KHR.md) structures.

## Description

`vkGetPhysicalDeviceSurfaceFormats2KHR` behaves similarly to
[vkGetPhysicalDeviceSurfaceFormatsKHR](vkGetPhysicalDeviceSurfaceFormatsKHR.md), with the ability to be extended
via `pNext` chains.

If `pSurfaceFormats` is `NULL`, then the number of format tuples
supported for the given `surface` is returned in
`pSurfaceFormatCount`.
Otherwise, `pSurfaceFormatCount` must point to a variable set by the
application to the number of elements in the `pSurfaceFormats` array,
and on return the variable is overwritten with the number of structures
actually written to `pSurfaceFormats`.
If the value of `pSurfaceFormatCount` is less than the number of format
tuples supported, at most `pSurfaceFormatCount` structures will be
written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available values were
returned.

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
*  `pSurfaceFormatCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pSurfaceFormatCount` is not `0`, and `pSurfaceFormats` is not `NULL`, `pSurfaceFormats` must be a valid pointer to an array of `pSurfaceFormatCount` [VkSurfaceFormat2KHR](VkSurfaceFormat2KHR.md) structures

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

reflink:VK_KHR_get_surface_capabilities2, [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkSurfaceFormat2KHR](VkSurfaceFormat2KHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSurfaceFormats2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkResult](VkResult.md), [VkSurfaceFormat2KHR](VkSurfaceFormat2KHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkGetPhysicalDeviceSurfaceFormatsKHR](vkGetPhysicalDeviceSurfaceFormatsKHR.md).

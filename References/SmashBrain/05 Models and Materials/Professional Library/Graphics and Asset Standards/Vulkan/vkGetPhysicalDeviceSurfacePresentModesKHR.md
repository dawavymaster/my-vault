---
title: "vkGetPhysicalDeviceSurfacePresentModesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSurfacePresentModesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSurfacePresentModesKHR - Query supported presentation modes

## C Specification

To query the supported presentation modes for a surface, call:

```c
VkResult vkGetPhysicalDeviceSurfacePresentModesKHR(
    VkPhysicalDevice                            physicalDevice,
    VkSurfaceKHR                                surface,
    uint32_t*                                   pPresentModeCount,
    VkPresentModeKHR*                           pPresentModes);
```

## Parameters

  * `physicalDevice` is the physical device that will be associated with
    the swapchain to be created.
    See [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md) for details of swapchain creation.
  * `surface` is the surface that will be associated with the swapchain.
  * `pPresentModeCount` is a pointer to an integer related to the number
    of presentation modes available or queried, as described below.
  * `pPresentModes` is either `NULL` or a pointer to an array of
    [VkPresentModeKHR](VkPresentModeKHR.md) values, indicating the supported presentation
    modes.

## Description

If `pPresentModes` is `NULL`, then the number of presentation modes
supported for the given `surface` is returned in
`pPresentModeCount`.
Otherwise, `pPresentModeCount` must point to a variable set by the
application to the number of elements in the `pPresentModes` array, and
on return the variable is overwritten with the number of values actually
written to `pPresentModes`.
If the value of `pPresentModeCount` is less than the number of
presentation modes supported, at most `pPresentModeCount` values will be
written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available modes were
returned.

If the ``VK_GOOGLE_surfaceless_query`` extension is enabled and
`surface` is dlink:VK_NULL_HANDLE, the values returned in
`pPresentModes` will only indicate support for
`VK_PRESENT_MODE_FIFO_KHR`,
`VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR`, and
`VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR`.
To query support for any other present mode, a valid handle must be
provided in `surface`.

### Valid Usage

  * 
    If the ``VK_GOOGLE_surfaceless_query`` extension is not enabled,
    `surface` must be a valid `VkSurfaceKHR` handle
  * 
    If `surface` is not dlink:VK_NULL_HANDLE,
    `surface` must be supported by `physicalDevice`, as reported by
    `vkGetPhysicalDeviceSurfaceSupportKHR` or an equivalent
    platform-specific mechanism

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  If `surface` is not dlink:VK_NULL_HANDLE, `surface` must be a valid `VkSurfaceKHR` handle
*  `pPresentModeCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pPresentModeCount` is not `0`, and `pPresentModes` is not `NULL`, `pPresentModes` must be a valid pointer to an array of `pPresentModeCount` [VkPresentModeKHR](VkPresentModeKHR.md) values
*  Both of `physicalDevice`, and `surface` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkInstance`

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

reflink:VK_KHR_surface, [VkPhysicalDevice](VkPhysicalDevice.md), [VkPresentModeKHR](VkPresentModeKHR.md), `VkSurfaceKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSurfacePresentModesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkResult](VkResult.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).

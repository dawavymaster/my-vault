---
title: "vkGetPhysicalDeviceSurfaceFormatsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSurfaceFormatsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSurfaceFormatsKHR - Query color formats supported by surface

## C Specification

To query the supported swapchain format-color space pairs for a surface,
call:

WARNING: This functionality is superseded by vkGetPhysicalDeviceSurfaceFormats2KHR. See Legacy Functionality for more information.

```c
VkResult vkGetPhysicalDeviceSurfaceFormatsKHR(
    VkPhysicalDevice                            physicalDevice,
    VkSurfaceKHR                                surface,
    uint32_t*                                   pSurfaceFormatCount,
    VkSurfaceFormatKHR*                         pSurfaceFormats);
```

## Parameters

  * `physicalDevice` is the physical device that will be associated with
    the swapchain to be created.
    See [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md) for details of swapchain creation.
  * `surface` is the surface that will be associated with the swapchain.
  * `pSurfaceFormatCount` is a pointer to an integer related to the
    number of format pairs available or queried, as described below.
  * `pSurfaceFormats` is either `NULL` or a pointer to an array of
    `VkSurfaceFormatKHR` structures.

## Description

If `pSurfaceFormats` is `NULL`, then the number of format pairs
supported for the given `surface` is returned in
`pSurfaceFormatCount`.
Otherwise, `pSurfaceFormatCount` must point to a variable set by the
application to the number of elements in the `pSurfaceFormats` array,
and on return the variable is overwritten with the number of structures
actually written to `pSurfaceFormats`.
If the value of `pSurfaceFormatCount` is less than the number of format
pairs supported, at most `pSurfaceFormatCount` structures will be
written, and `VK_INCOMPLETE` will be returned instead of
`VK_SUCCESS`, to indicate that not all the available format pairs were
returned.

The number of format pairs supported must be greater than or equal to 1.
`pSurfaceFormats` must not contain an entry whose value for
`format` is `VK_FORMAT_UNDEFINED`.

If `pSurfaceFormats` includes an entry whose value for `colorSpace`
is `VK_COLOR_SPACE_SRGB_NONLINEAR_KHR` and whose value for `format`
is a UNORM (or SRGB) format and the corresponding SRGB (or UNORM) format is
a color renderable format for `VK_IMAGE_TILING_OPTIMAL`, then
`pSurfaceFormats` must also contain an entry with the same value for
`colorSpace` and `format` equal to the corresponding SRGB (or UNORM)
format.

If the ``VK_GOOGLE_surfaceless_query`` extension is enabled, the values
returned in `pSurfaceFormats` will be identical for every valid surface
created on this physical device, and so `surface` can be
dlink:VK_NULL_HANDLE.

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
*  `pSurfaceFormatCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pSurfaceFormatCount` is not `0`, and `pSurfaceFormats` is not `NULL`, `pSurfaceFormats` must be a valid pointer to an array of `pSurfaceFormatCount` `VkSurfaceFormatKHR` structures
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

reflink:VK_KHR_surface, [VkPhysicalDevice](VkPhysicalDevice.md), `VkSurfaceFormatKHR`, `VkSurfaceKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSurfaceFormatsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkGetPhysicalDeviceSurfaceFormats2KHR](vkGetPhysicalDeviceSurfaceFormats2KHR.md).

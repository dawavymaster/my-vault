---
title: "vkGetPhysicalDevicePresentRectanglesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDevicePresentRectanglesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDevicePresentRectanglesKHR - Query present rectangles for a surface on a physical device

## C Specification

When using `VK_DEVICE_GROUP_PRESENT_MODE_LOCAL_MULTI_DEVICE_BIT_KHR`,
the application may need to know which regions of the surface are used when
presenting locally on each physical device.
Presentation of swapchain images to this surface need only have valid
contents in the regions returned by this command.

To query a set of rectangles used in presentation on the physical device,
call:

```c
VkResult vkGetPhysicalDevicePresentRectanglesKHR(
    VkPhysicalDevice                            physicalDevice,
    VkSurfaceKHR                                surface,
    uint32_t*                                   pRectCount,
    VkRect2D*                                   pRects);
```

## Parameters

  * `physicalDevice` is the physical device.
  * `surface` is the surface.
  * `pRectCount` is a pointer to an integer related to the number of
    rectangles available or queried, as described below.
  * `pRects` is either `NULL` or a pointer to an array of `VkRect2D`
    structures.

## Description

If `pRects` is `NULL`, then the number of rectangles used when
presenting the given `surface` is returned in `pRectCount`.
Otherwise, `pRectCount` must point to a variable set by the application
to the number of elements in the `pRects` array, and on return the
variable is overwritten with the number of structures actually written to
`pRects`.
If the value of `pRectCount` is less than the number of rectangles, at
most `pRectCount` structures will be written, and `VK_INCOMPLETE`
will be returned instead of `VK_SUCCESS`, to indicate that not all the
available rectangles were returned.

The values returned by this command are not invariant, and may change in
response to the surface being moved, resized, or occluded.

The rectangles returned by this command must not overlap.

### Valid Usage

  * 
    `surface` must be supported by `physicalDevice`, as reported by
    `vkGetPhysicalDeviceSurfaceSupportKHR` or an equivalent
    platform-specific mechanism

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `surface` must be a valid `VkSurfaceKHR` handle
*  `pRectCount` must be a valid pointer to a `uint32_t` value
*  If the value referenced by `pRectCount` is not `0`, and `pRects` is not `NULL`, `pRects` must be a valid pointer to an array of `pRectCount` `VkRect2D` structures
*  Both of `physicalDevice`, and `surface` must have been created, allocated, or retrieved from the same `VkInstance`

### {externsynctitle}
* {externsyncprefix} `surface` must be externally synchronized

### Return Codes
Success::
* `VK_INCOMPLETE`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_device_group, reflink:VK_KHR_surface, reflink:VK_KHR_swapchain, reflink:VK_VERSION_1_1, [VkPhysicalDevice](VkPhysicalDevice.md), `VkRect2D`, `VkSurfaceKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDevicePresentRectanglesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md).

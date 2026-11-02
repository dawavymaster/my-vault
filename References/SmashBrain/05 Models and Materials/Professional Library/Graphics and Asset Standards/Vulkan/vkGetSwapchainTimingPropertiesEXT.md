---
title: "vkGetSwapchainTimingPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetSwapchainTimingPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetSwapchainTimingPropertiesEXT - Obtain the display timing properties of the PE's display

## C Specification

The implementation maintains an internal monotonically increasing counter
which updates when the presentation engine's timing properties are modified.

To query the presentation engine's current timing properties for a given
swapchain, call:

```c
VkResult vkGetSwapchainTimingPropertiesEXT(
    VkDevice                                    device,
    VkSwapchainKHR                              swapchain,
    VkSwapchainTimingPropertiesEXT*             pSwapchainTimingProperties,
    uint64_t*                                   pSwapchainTimingPropertiesCounter);
```

## Parameters

  * `device` is the device associated with `swapchain`.
  * `swapchain` is the swapchain to obtain timing properties for.
  * `pSwapchainTimingProperties` is a pointer to an instance of the
    [VkSwapchainTimingPropertiesEXT](VkSwapchainTimingPropertiesEXT.md) structure.
  * `pSwapchainTimingPropertiesCounter` is `NULL` or a pointer to a
    64-bit unsigned integer set by the implementation to the current value
    of the swapchain's internal timing properties counter.

## Description

If `vkGetSwapchainTimingPropertiesEXT` returns `VK_NOT_READY`, the
implementation was not able to determine the current refresh cycle duration.
Some platforms may not provide timing properties until after at least one
image has been presented to the `swapchain`.
If timing properties change for the `swapchain`, these platforms may
not provide updated results until after at least one additional image has
been presented to the `swapchain`.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `pSwapchainTimingProperties` must be a valid pointer to a [VkSwapchainTimingPropertiesEXT](VkSwapchainTimingPropertiesEXT.md) structure
*  If `pSwapchainTimingPropertiesCounter` is not `NULL`, `pSwapchainTimingPropertiesCounter` must be a valid pointer to a `uint64_t` value
*  `swapchain` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

### Return Codes
Success::
* `VK_NOT_READY`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_present_timing, `VkDevice`, [VkSwapchainKHR](VkSwapchainKHR.md), [VkSwapchainTimingPropertiesEXT](VkSwapchainTimingPropertiesEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetSwapchainTimingPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSwapchainKHR](VkSwapchainKHR.md), [VkSwapchainTimingPropertiesEXT](VkSwapchainTimingPropertiesEXT.md).

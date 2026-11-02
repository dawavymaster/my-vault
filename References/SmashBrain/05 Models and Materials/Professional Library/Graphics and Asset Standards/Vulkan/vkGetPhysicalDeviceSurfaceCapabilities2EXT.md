---
title: "vkGetPhysicalDeviceSurfaceCapabilities2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSurfaceCapabilities2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSurfaceCapabilities2EXT - Query surface capabilities

## C Specification

To query the basic capabilities of a surface, needed in order to create a
swapchain, call:

```c
VkResult vkGetPhysicalDeviceSurfaceCapabilities2EXT(
    VkPhysicalDevice                            physicalDevice,
    VkSurfaceKHR                                surface,
    VkSurfaceCapabilities2EXT*                  pSurfaceCapabilities);
```

## Parameters

  * `physicalDevice` is the physical device that will be associated with
    the swapchain to be created, as described for
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `surface` is the surface that will be associated with the swapchain.
  * `pSurfaceCapabilities` is a pointer to a
    `VkSurfaceCapabilities2EXT` structure in which the capabilities are
    returned.

## Description

`vkGetPhysicalDeviceSurfaceCapabilities2EXT` behaves similarly to
[vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md), with the ability to return
extended information by adding extending structures to the `pNext` chain
of its `pSurfaceCapabilities` parameter.

### Valid Usage

  * 
    `surface` must be supported by `physicalDevice`, as reported by
    `vkGetPhysicalDeviceSurfaceSupportKHR` or an equivalent
    platform-specific mechanism

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `surface` must be a valid `VkSurfaceKHR` handle
*  `pSurfaceCapabilities` must be a valid pointer to a `VkSurfaceCapabilities2EXT` structure
*  Both of `physicalDevice`, and `surface` must have been created, allocated, or retrieved from the same `VkInstance`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_SURFACE_LOST_KHR`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_EXT_display_surface_counter, [VkPhysicalDevice](VkPhysicalDevice.md), `VkSurfaceCapabilities2EXT`, `VkSurfaceKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSurfaceCapabilities2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md).

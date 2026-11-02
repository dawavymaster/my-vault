---
title: "vkGetPhysicalDeviceSurfaceCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSurfaceCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSurfaceCapabilitiesKHR - Query surface capabilities

## C Specification

To query the basic capabilities of a surface, needed in order to create a
swapchain, call:

WARNING: This functionality is superseded by vkGetPhysicalDeviceSurfaceCapabilities2KHR. See Legacy Functionality for more information.

```c
VkResult vkGetPhysicalDeviceSurfaceCapabilitiesKHR(
    VkPhysicalDevice                            physicalDevice,
    VkSurfaceKHR                                surface,
    VkSurfaceCapabilitiesKHR*                   pSurfaceCapabilities);
```

## Parameters

  * `physicalDevice` is the physical device that will be associated with
    the swapchain to be created.
    See [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md) for details of swapchain creation.
  * `surface` is the surface that will be associated with the swapchain.
  * `pSurfaceCapabilities` is a pointer to a
    [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md) structure in which the capabilities are
    returned.

## Description

### Valid Usage

  * 
    `surface` must be supported by `physicalDevice`, as reported by
    `vkGetPhysicalDeviceSurfaceSupportKHR` or an equivalent
    platform-specific mechanism

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `surface` must be a valid `VkSurfaceKHR` handle
*  `pSurfaceCapabilities` must be a valid pointer to a [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md) structure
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

reflink:VK_KHR_surface, [VkPhysicalDevice](VkPhysicalDevice.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), `VkSurfaceKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSurfaceCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkResult](VkResult.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md).

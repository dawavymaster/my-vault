---
title: "vkGetPhysicalDeviceSurfaceCapabilities2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetPhysicalDeviceSurfaceCapabilities2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetPhysicalDeviceSurfaceCapabilities2KHR - Reports capabilities of a surface on a physical device

## C Specification

To query the basic capabilities of a surface defined by the core or
extensions, call:

```c
VkResult vkGetPhysicalDeviceSurfaceCapabilities2KHR(
    VkPhysicalDevice                            physicalDevice,
    const VkPhysicalDeviceSurfaceInfo2KHR*      pSurfaceInfo,
    VkSurfaceCapabilities2KHR*                  pSurfaceCapabilities);
```

## Parameters

  * `physicalDevice` is the physical device that will be associated with
    the swapchain to be created, as described for
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `pSurfaceInfo` is a pointer to a
    [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) structure describing the surface
    and other fixed parameters that would be consumed by
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `pSurfaceCapabilities` is a pointer to a
    [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md) structure in which the capabilities are
    returned.

## Description

`vkGetPhysicalDeviceSurfaceCapabilities2KHR` behaves similarly to
[vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md), with the ability to specify
extended inputs via chained input structures, and to return extended
information via chained output structures.

### Valid Usage

  * 
    If the ``VK_GOOGLE_surfaceless_query`` extension is not enabled,
    `pSurfaceInfo`->surface must be a valid `VkSurfaceKHR` handle
  * 
    If `pSurfaceInfo`->surface is not dlink:VK_NULL_HANDLE,
    `pSurfaceInfo`->surface must be supported by `physicalDevice`,
    as reported by `vkGetPhysicalDeviceSurfaceSupportKHR` or an
    equivalent platform-specific mechanism

  * 
    If a [VkSurfaceCapabilitiesFullScreenExclusiveEXT](VkSurfaceCapabilitiesFullScreenExclusiveEXT.md) structure is
    included in the `pNext` chain of `pSurfaceCapabilities`, a
    [VkSurfaceFullScreenExclusiveWin32InfoEXT](VkSurfaceFullScreenExclusiveWin32InfoEXT.md) structure must be
    included in the `pNext` chain of `pSurfaceInfo`
  * 
    If a [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md) structure is included in
    the `pNext` chain of `pSurfaceCapabilities`, a
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md) structure must be included in the
    `pNext` chain of `pSurfaceInfo`
  * 
    If a [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md) structure is included
    in the `pNext` chain of `pSurfaceCapabilities`, a
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md) structure must be included in the
    `pNext` chain of `pSurfaceInfo`
  * 
    If a [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md) structure is included in
    the `pNext` chain of `pSurfaceCapabilities`,
    `pSurfaceInfo`->surface must be a valid `VkSurfaceKHR` handle
  * 
    If a [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md) structure is included
    in the `pNext` chain of `pSurfaceCapabilities`,
    `pSurfaceInfo`->surface must be a valid `VkSurfaceKHR` handle
  * 
    If a `VkSwapchainFlagsSurfaceCapabilitiesEXT` structure is included
    in the `pNext` chain of `pSurfaceCapabilities`,
    `pSurfaceInfo`->surface must be a valid `VkSurfaceKHR` handle

### Valid Usage (Implicit)
*  `physicalDevice` must be a valid [VkPhysicalDevice](VkPhysicalDevice.md) handle
*  `pSurfaceInfo` must be a valid pointer to a valid [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) structure
*  `pSurfaceCapabilities` must be a valid pointer to a [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md) structure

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

reflink:VK_KHR_get_surface_capabilities2, [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetPhysicalDeviceSurfaceCapabilities2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkResult](VkResult.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md), [VkSurfaceCapabilitiesFullScreenExclusiveEXT](VkSurfaceCapabilitiesFullScreenExclusiveEXT.md), [VkSurfaceFullScreenExclusiveWin32InfoEXT](VkSurfaceFullScreenExclusiveWin32InfoEXT.md), [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md), [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md), [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkGetPhysicalDeviceSurfaceCapabilitiesKHR](vkGetPhysicalDeviceSurfaceCapabilitiesKHR.md).

---
title: "vkGetDeviceGroupSurfacePresentModes2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# vkGetDeviceGroupSurfacePresentModes2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDeviceGroupSurfacePresentModes2EXT - Query device group present capabilities for a surface

## C Specification

To query the supported device group presentation modes for a surface
combined with select other fixed swapchain creation parameters, call:

```c
VkResult vkGetDeviceGroupSurfacePresentModes2EXT(
    VkDevice                                    device,
    const VkPhysicalDeviceSurfaceInfo2KHR*      pSurfaceInfo,
    VkDeviceGroupPresentModeFlagsKHR*           pModes);
```

## Parameters

  * `device` is the logical device.
  * `pSurfaceInfo` is a pointer to a
    [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) structure describing the surface
    and other fixed parameters that would be consumed by
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md).
  * `pModes` is a pointer to a tlink:VkDeviceGroupPresentModeFlagsKHR in
    which the supported device group present modes for the surface are
    returned.

## Description

`vkGetDeviceGroupSurfacePresentModes2EXT` behaves similarly to
[vkGetDeviceGroupSurfacePresentModesKHR](vkGetDeviceGroupSurfacePresentModesKHR.md), with the ability to specify
extended inputs via chained input structures.

### Valid Usage
  * 
    `pSurfaceInfo`->surface must be supported by all physical devices
    associated with `device`, as reported by
    `vkGetPhysicalDeviceSurfaceSupportKHR` or an equivalent
    platform-specific mechanism

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pSurfaceInfo` must be a valid pointer to a valid [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) structure
*  `pModes` must be a valid pointer to a tlink:VkDeviceGroupPresentModeFlagsKHR value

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

reflink:VK_EXT_full_screen_exclusive, reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, `VkDevice`, tlink:VkDeviceGroupPresentModeFlagsKHR, [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeviceGroupSurfacePresentModes2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkResult](VkResult.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkGetDeviceGroupSurfacePresentModesKHR](vkGetDeviceGroupSurfacePresentModesKHR.md).

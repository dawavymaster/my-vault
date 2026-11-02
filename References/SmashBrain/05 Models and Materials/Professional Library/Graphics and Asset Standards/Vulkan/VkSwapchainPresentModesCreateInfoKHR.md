---
title: "VkSwapchainPresentModesCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainPresentModesCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSwapchainPresentModesCreateInfoKHR - All presentation modes usable by the swapchain

## C Specification

Applications can modify the presentation mode used by the swapchain on a
per-presentation basis.
However, all presentation modes the application intends to use with the
swapchain must be specified at swapchain creation time.
To specify more than one presentation mode when creating a swapchain,
include the `VkSwapchainPresentModesCreateInfoKHR` structure in the
`pNext` chain of the [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structure.

The `VkSwapchainPresentModesCreateInfoKHR` structure is defined as:

```c
typedef struct VkSwapchainPresentModesCreateInfoKHR {
    VkStructureType            sType;
    const void*                pNext;
    uint32_t                   presentModeCount;
    const VkPresentModeKHR*    pPresentModes;
} VkSwapchainPresentModesCreateInfoKHR;
```

```c
typedef VkSwapchainPresentModesCreateInfoKHR VkSwapchainPresentModesCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentModeCount` is the number of presentation modes provided.
  * `pPresentModes` is a list of presentation modes with
    `presentModeCount` entries.

## Description

### Valid Usage
  * 
    Each entry in pPresentModes must be one of the [VkPresentModeKHR](VkPresentModeKHR.md)
    values returned by [vkGetPhysicalDeviceSurfacePresentModesKHR](vkGetPhysicalDeviceSurfacePresentModesKHR.md) for
    the surface
  * 
    If the [`presentModeFifoLatestReady`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentModeFifoLatestReady) feature is not enabled, pPresentModes
    must not contain `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`
  * 
    The entries in pPresentModes must be a subset of the present modes
    returned in
    [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md)::`pPresentModes`, given
    [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`presentMode` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`presentMode` must be included in
    `pPresentModes`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_PRESENT_MODES_CREATE_INFO_KHR`
*  `pPresentModes` must be a valid pointer to an array of `presentModeCount` valid [VkPresentModeKHR](VkPresentModeKHR.md) values
*  `presentModeCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)

## See Also

reflink:VK_EXT_swapchain_maintenance1, reflink:VK_KHR_swapchain_maintenance1, [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainPresentModesCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md), [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md), [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [vkGetPhysicalDeviceSurfacePresentModesKHR](vkGetPhysicalDeviceSurfacePresentModesKHR.md).

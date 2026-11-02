---
title: "VkSurfacePresentModeKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSurfacePresentModeKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSurfacePresentModeKHR - Structure describing present mode of a surface

## C Specification

The `VkSurfacePresentModeKHR` structure is defined as:

```c
typedef struct VkSurfacePresentModeKHR {
    VkStructureType     sType;
    void*               pNext;
    VkPresentModeKHR    presentMode;
} VkSurfacePresentModeKHR;
```

```c
typedef VkSurfacePresentModeKHR VkSurfacePresentModeEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `presentMode` is the presentation mode the swapchain will use.

## Description

If the `VkSurfacePresentModeKHR` structure is included in the
`pNext` chain of [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), the values
returned in [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`minImageCount`,
[VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`maxImageCount`,
[VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`minScaledImageExtent`,
and [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`maxScaledImageExtent`
are valid only for the specified `presentMode`.
If `presentMode` is `VK_PRESENT_MODE_SHARED_DEMAND_REFRESH_KHR` or
`VK_PRESENT_MODE_SHARED_CONTINUOUS_REFRESH_KHR`, the per-present mode
image counts must both be one.
The per-present mode image counts may be less-than or greater-than the
image counts returned when `VkSurfacePresentModeKHR` is not provided.

**NOTE**
If [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md) is provided to swapchain
creation, the requirements for forward progress may be less strict.
For example, a FIFO swapchain might only require 2 images to guarantee
forward progress, but a MAILBOX one might require 4.
Without the per-present image counts, such an implementation would have to
return 4 in [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`minImageCount`, which
pessimizes FIFO.
Conversely, an implementation may return a low number for minImageCount, but
internally bump the image count when the application queries
[vkGetSwapchainImagesKHR](vkGetSwapchainImagesKHR.md), which can surprise applications, and is not
discoverable until swapchain creation.
Using `VkSurfacePresentModeKHR` and
[VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md) together effectively removes this
problem.

[VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md) is required for the specification
to be backwards compatible with applications that do not know about, or make
use of this feature.

### Valid Usage
  * 
    `presentMode` must be a value reported by
    [vkGetPhysicalDeviceSurfacePresentModesKHR](vkGetPhysicalDeviceSurfacePresentModesKHR.md) for the specified
    surface

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SURFACE_PRESENT_MODE_KHR`
*  `presentMode` must be a valid [VkPresentModeKHR](VkPresentModeKHR.md) value

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md)

## See Also

reflink:VK_EXT_surface_maintenance1, reflink:VK_KHR_surface_maintenance1, [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSurfacePresentModeKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkPresentModeKHR](VkPresentModeKHR.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md), [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), [vkGetPhysicalDeviceSurfacePresentModesKHR](vkGetPhysicalDeviceSurfacePresentModesKHR.md), [vkGetSwapchainImagesKHR](vkGetSwapchainImagesKHR.md).

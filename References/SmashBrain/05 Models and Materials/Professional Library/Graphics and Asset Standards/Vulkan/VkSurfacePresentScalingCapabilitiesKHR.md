---
title: "VkSurfacePresentScalingCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSurfacePresentScalingCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSurfacePresentScalingCapabilitiesKHR - Structure describing the presentation scaling capabilities of the surface

## C Specification

The `VkSurfacePresentScalingCapabilitiesKHR` structure is defined as:

```c
typedef struct VkSurfacePresentScalingCapabilitiesKHR {
    VkStructureType             sType;
    void*                       pNext;
    VkPresentScalingFlagsKHR    supportedPresentScaling;
    VkPresentGravityFlagsKHR    supportedPresentGravityX;
    VkPresentGravityFlagsKHR    supportedPresentGravityY;
    VkExtent2D                  minScaledImageExtent;
    VkExtent2D                  maxScaledImageExtent;
} VkSurfacePresentScalingCapabilitiesKHR;
```

```c
typedef VkSurfacePresentScalingCapabilitiesKHR VkSurfacePresentScalingCapabilitiesEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `supportedPresentScaling` is a bitmask of
    [VkPresentScalingFlagBitsKHR](VkPresentScalingFlagBitsKHR.md) representing the scaling methods
    supported by the surface, or `0` if application-defined scaling is not
    supported.
  * `supportedPresentGravityX` is a bitmask of
    `VkPresentGravityFlagBitsKHR` representing the X-axis pixel gravity
    supported by the surface, or `0` if Vulkan-defined pixel gravity is not
    supported for the X axis.
  * `supportedPresentGravityY` is a bitmask of
    `VkPresentGravityFlagBitsKHR` representing the Y-axis pixel gravity
    supported by the surface, or `0` if Vulkan-defined pixel gravity is not
    supported for the Y axis.
  * `minScaledImageExtent` contains the smallest valid swapchain extent
    for the surface on the specified device when one of the scaling methods
    specified in `supportedPresentScaling` is used, or the special value
    $(0xFFFFFFFF, 0xFFFFFFFF)$ indicating that the surface size will be
    determined by the extent of a swapchain targeting the surface.
    The `width` and `height` of the extent will each be less than or
    equal to the corresponding `width` and `height` of
    [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`minImageExtent`.
  * `maxScaledImageExtent` contains the largest valid swapchain extent
    for the surface on the specified device when one of the scaling methods
    specified in `supportedPresentScaling` is used, or the special value
    described above for `minScaledImageExtent`.
    The `width` and `height` of the extent will each be greater than
    or equal to the corresponding `width` and `height` of
    [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`maxImageExtent`.

## Description

To query the set of supported scaling modes for a given present mode, add a
[VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md) structure in the `pNext` chain of
[VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md) when calling
[vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md).
The implementation must return the same values in
`VkSurfacePresentScalingCapabilitiesKHR` for any of the compatible
present modes as obtained through
[VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md).

The application can specify the scaling mode when creating a swapchain
through the use of [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SURFACE_PRESENT_SCALING_CAPABILITIES_KHR`
*  If `supportedPresentScaling` is not `0`, `supportedPresentScaling` must be a valid combination of [VkPresentScalingFlagBitsKHR](VkPresentScalingFlagBitsKHR.md) values
*  If `supportedPresentGravityX` is not `0`, `supportedPresentGravityX` must be a valid combination of `VkPresentGravityFlagBitsKHR` values
*  If `supportedPresentGravityY` is not `0`, `supportedPresentGravityY` must be a valid combination of `VkPresentGravityFlagBitsKHR` values

### Structure Chaining
Extends the structure::
  * [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md)

## See Also

reflink:VK_EXT_surface_maintenance1, reflink:VK_KHR_surface_maintenance1, `VkExtent2D`, tlink:VkPresentGravityFlagsKHR, tlink:VkPresentScalingFlagsKHR, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSurfacePresentScalingCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceSurfaceInfo2KHR](VkPhysicalDeviceSurfaceInfo2KHR.md), [VkPresentScalingFlagBitsKHR](VkPresentScalingFlagBitsKHR.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [VkSurfacePresentModeCompatibilityKHR](VkSurfacePresentModeCompatibilityKHR.md), [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md), [VkSwapchainPresentScalingCreateInfoKHR](VkSwapchainPresentScalingCreateInfoKHR.md), [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md).

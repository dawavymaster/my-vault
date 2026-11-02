---
title: "VkDisplaySurfaceCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkDisplaySurfaceCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDisplaySurfaceCreateInfoKHR - Structure specifying parameters of a newly created display plane surface object

## C Specification

The `VkDisplaySurfaceCreateInfoKHR` structure is defined as:

```c
typedef struct VkDisplaySurfaceCreateInfoKHR {
    VkStructureType                   sType;
    const void*                       pNext;
    VkDisplaySurfaceCreateFlagsKHR    flags;
    VkDisplayModeKHR                  displayMode;
    uint32_t                          planeIndex;
    uint32_t                          planeStackIndex;
    VkSurfaceTransformFlagBitsKHR     transform;
    float                             globalAlpha;
    VkDisplayPlaneAlphaFlagBitsKHR    alphaMode;
    VkExtent2D                        imageExtent;
} VkDisplaySurfaceCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use, and must be zero.
  * `displayMode` is a `VkDisplayModeKHR` handle specifying the mode
    to use when displaying this surface.
  * `planeIndex` is the plane on which this surface appears.
  * `planeStackIndex` is the z-order of the plane.
  * `transform` is a [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
    specifying the transformation to apply to images as part of the scanout
    operation.
  * `globalAlpha` is the global alpha value.
    This value is ignored if `alphaMode` is not
    `VK_DISPLAY_PLANE_ALPHA_GLOBAL_BIT_KHR`.
  * `alphaMode` is a [VkDisplayPlaneAlphaFlagBitsKHR](VkDisplayPlaneAlphaFlagBitsKHR.md) value
    specifying the type of alpha blending to use.
  * `imageExtent` is the size of the presentable images to use with the
    surface.

## Description

**NOTE**
Creating a display surface must not modify the state of the displays,
planes, or other resources it names.
For example, it must not apply the specified mode to be set on the
associated display.
Application of display configuration occurs as a side effect of presenting
to a display surface.

### Valid Usage
  * 
    `planeIndex` must be less than the number of display planes
    supported by the device as determined by calling
    [vkGetPhysicalDeviceDisplayPlanePropertiesKHR](vkGetPhysicalDeviceDisplayPlanePropertiesKHR.md)
  * 
    If the `planeReorderPossible` member of the
    [VkDisplayPropertiesKHR](VkDisplayPropertiesKHR.md) structure returned by
    [vkGetPhysicalDeviceDisplayPropertiesKHR](vkGetPhysicalDeviceDisplayPropertiesKHR.md) for the display
    corresponding to `displayMode` is `VK_TRUE` then
    `planeStackIndex` must be less than the number of display planes
    supported by the device as determined by calling
    [vkGetPhysicalDeviceDisplayPlanePropertiesKHR](vkGetPhysicalDeviceDisplayPlanePropertiesKHR.md); otherwise
    `planeStackIndex` must equal the `currentStackIndex` member of
    `VkDisplayPlanePropertiesKHR` returned by
    [vkGetPhysicalDeviceDisplayPlanePropertiesKHR](vkGetPhysicalDeviceDisplayPlanePropertiesKHR.md) for the display plane
    corresponding to `displayMode`
  * 
    If `alphaMode` is `VK_DISPLAY_PLANE_ALPHA_GLOBAL_BIT_KHR` then
    `globalAlpha` must be between `0` and `1`, inclusive
  * 
    `alphaMode` must be one of the bits present in the
    `supportedAlpha` member of [VkDisplayPlaneCapabilitiesKHR](VkDisplayPlaneCapabilitiesKHR.md) for
    the display plane corresponding to `displayMode`
  * 
    `transform` must be one of the bits present in the
    `supportedTransforms` member of [VkDisplayPropertiesKHR](VkDisplayPropertiesKHR.md) for the
    display corresponding to `displayMode`
  * 
    The `width` and `height` members of `imageExtent` must be
    less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxImageDimension2D`
  * 
    If the `pNext` chain includes a
    `VkDisplaySurfaceStereoCreateInfoNV` structure whose
    `stereoType` member is
    `VK_DISPLAY_SURFACE_STEREO_TYPE_HDMI_3D_NV`, then the
    `hdmi3DSupported` member of the
    `VkDisplayModeStereoPropertiesNV` structure in the `pNext` chain
    of the `VkDisplayModeProperties2KHR` structure returned by
    [vkGetDisplayModeProperties2KHR](vkGetDisplayModeProperties2KHR.md) for the display mode corresponding
    to `displayMode` must be `VK_TRUE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DISPLAY_SURFACE_CREATE_INFO_KHR`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkDisplaySurfaceStereoCreateInfoNV`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `flags` must be `0`
*  `displayMode` must be a valid `VkDisplayModeKHR` handle
*  `transform` must be a valid [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md) value
*  `alphaMode` must be a valid [VkDisplayPlaneAlphaFlagBitsKHR](VkDisplayPlaneAlphaFlagBitsKHR.md) value

## See Also

reflink:VK_KHR_display, `VkDisplayModeKHR`, [VkDisplayPlaneAlphaFlagBitsKHR](VkDisplayPlaneAlphaFlagBitsKHR.md), tlink:VkDisplaySurfaceCreateFlagsKHR, `VkExtent2D`, [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), [vkCreateDisplayPlaneSurfaceKHR](vkCreateDisplayPlaneSurfaceKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDisplaySurfaceCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDisplayPlaneAlphaFlagBitsKHR](VkDisplayPlaneAlphaFlagBitsKHR.md), [VkDisplayPlaneCapabilitiesKHR](VkDisplayPlaneCapabilitiesKHR.md), [VkDisplayPropertiesKHR](VkDisplayPropertiesKHR.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkStructureType](VkStructureType.md), [VkSurfaceTransformFlagBitsKHR](VkSurfaceTransformFlagBitsKHR.md), [vkCreateDisplayPlaneSurfaceKHR](vkCreateDisplayPlaneSurfaceKHR.md), [vkGetDisplayModeProperties2KHR](vkGetDisplayModeProperties2KHR.md), [vkGetPhysicalDeviceDisplayPlanePropertiesKHR](vkGetPhysicalDeviceDisplayPlanePropertiesKHR.md), [vkGetPhysicalDeviceDisplayPropertiesKHR](vkGetPhysicalDeviceDisplayPropertiesKHR.md).

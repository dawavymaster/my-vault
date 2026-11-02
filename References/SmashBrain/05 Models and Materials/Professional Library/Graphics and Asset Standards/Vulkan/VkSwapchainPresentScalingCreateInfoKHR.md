---
title: "VkSwapchainPresentScalingCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkSwapchainPresentScalingCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSwapchainPresentScalingCreateInfoKHR - Scaling behavior when presenting to the surface

## C Specification

When an application presents a swapchain image with dimensions different
than those of the target surface, different behavior is possible on
different platforms per their respective specifications:

  * Presentation fails and `VK_ERROR_OUT_OF_DATE_KHR` is returned
  * Scaling is done and `VK_SUCCESS` or `VK_SUBOPTIMAL_KHR` is
    returned
  * Unspecified scaling using an arbitrary combination of stretching,
    centering and/or clipping.

Applications can define specific behavior when creating a swapchain by
including the `VkSwapchainPresentScalingCreateInfoKHR` structure in the
`pNext` chain of the [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structure.

The `VkSwapchainPresentScalingCreateInfoKHR` structure is defined as:

```c
typedef struct VkSwapchainPresentScalingCreateInfoKHR {
    VkStructureType             sType;
    const void*                 pNext;
    VkPresentScalingFlagsKHR    scalingBehavior;
    VkPresentGravityFlagsKHR    presentGravityX;
    VkPresentGravityFlagsKHR    presentGravityY;
} VkSwapchainPresentScalingCreateInfoKHR;
```

```c
typedef VkSwapchainPresentScalingCreateInfoKHR VkSwapchainPresentScalingCreateInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `scalingBehavior` is `0` or the scaling method to use when the
    dimensions of the surface and swapchain images differ.
  * `presentGravityX` is `0` or the x-axis direction in which swapchain
    image pixels gravitate relative to the surface when
    `scalingBehavior` does not result in a one-to-one pixel mapping
    between the scaled swapchain image and the surface.
  * `presentGravityY` is `0` or the y-axis direction in which swapchain
    image pixels gravitate relative to the surface when
    `scalingBehavior` does not result in a one-to-one pixel mapping
    between the scaled swapchain image and the surface.

## Description

If `scalingBehavior` is `0`, the result of presenting a swapchain image
with dimensions that do not match the surface dimensions is implementation
and platform-dependent.
If `presentGravityX` or `presentGravityY` are `0`, the presentation
gravity must match that defined by the native platform surface on platforms
which define surface gravity.

### Valid Usage
  * 
    If `presentGravityX` is `0`, `presentGravityY` must be `0`
  * 
    If `presentGravityX` is not `0`, `presentGravityY` must not be
    `0`
  * 
    `scalingBehavior` must not have more than one bit set
  * 
    `presentGravityX` must not have more than one bit set
  * 
    `presentGravityY` must not have more than one bit set
  * 
    `scalingBehavior` must be `0` or a valid scaling method for the
    surface as returned in
    [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`supportedPresentScaling`,
    given [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`presentMode` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    If the swapchain is created with
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), `scalingBehavior` must
    be `0` or a valid scaling method for the surface as returned in
    [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`supportedPresentScaling`,
    given each present mode in
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md)::`pPresentModes` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    `presentGravityX` must be `0` or a valid x-axis present gravity for
    the surface as returned in
    [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`supportedPresentGravityX`,
    given [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`presentMode` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    If the swapchain is created with
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), `presentGravityX` must
    be `0` or a valid x-axis present gravity for the surface as returned in
    [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`supportedPresentGravityX`,
    given each present mode in
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md)::`pPresentModes` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    `presentGravityY` must be `0` or a valid y-axis present gravity for
    the surface as returned in
    [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`supportedPresentGravityY`,
    given [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`presentMode` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    If the swapchain is created with
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), `presentGravityY` must
    be `0` or a valid y-axis present gravity for the surface as returned in
    [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`supportedPresentGravityY`,
    given each present mode in
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md)::`pPresentModes` in
    [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md)
  * 
    If the [`swapchainMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-swapchainMaintenance1)
    feature is not enabled, then `scalingBehavior`,
    `presentGravityX`, and `presentGravityY` must be `0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SWAPCHAIN_PRESENT_SCALING_CREATE_INFO_KHR`
*  If `scalingBehavior` is not `0`, `scalingBehavior` must be a valid combination of [VkPresentScalingFlagBitsKHR](VkPresentScalingFlagBitsKHR.md) values
*  If `presentGravityX` is not `0`, `presentGravityX` must be a valid combination of `VkPresentGravityFlagBitsKHR` values
*  If `presentGravityY` is not `0`, `presentGravityY` must be a valid combination of `VkPresentGravityFlagBitsKHR` values

### Structure Chaining
Extends the structure::
  * [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)

## See Also

reflink:VK_EXT_swapchain_maintenance1, reflink:VK_KHR_swapchain_maintenance1, tlink:VkPresentGravityFlagsKHR, tlink:VkPresentScalingFlagsKHR, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSwapchainPresentScalingCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentScalingFlagBitsKHR](VkPresentScalingFlagBitsKHR.md), [VkStructureType](VkStructureType.md), [VkSurfacePresentModeKHR](VkSurfacePresentModeKHR.md), [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md).

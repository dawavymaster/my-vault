---
title: "VkPresentScalingFlagBitsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentScalingFlagBitsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPresentScalingFlagBitsKHR - Bitmask specifying presentation scaling methods

## C Specification

Bits which may be set in
[VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md)::`supportedPresentScaling`,
specifying scaling modes supported by the surface, are:

```c
typedef enum VkPresentScalingFlagBitsKHR {
    VK_PRESENT_SCALING_ONE_TO_ONE_BIT_KHR = 0x00000001,
    VK_PRESENT_SCALING_ASPECT_RATIO_STRETCH_BIT_KHR = 0x00000002,
    VK_PRESENT_SCALING_STRETCH_BIT_KHR = 0x00000004,
    VK_PRESENT_SCALING_ONE_TO_ONE_BIT_EXT = VK_PRESENT_SCALING_ONE_TO_ONE_BIT_KHR,
    VK_PRESENT_SCALING_ASPECT_RATIO_STRETCH_BIT_EXT = VK_PRESENT_SCALING_ASPECT_RATIO_STRETCH_BIT_KHR,
    VK_PRESENT_SCALING_STRETCH_BIT_EXT = VK_PRESENT_SCALING_STRETCH_BIT_KHR,
} VkPresentScalingFlagBitsKHR;
```

```c
typedef VkPresentScalingFlagBitsKHR VkPresentScalingFlagBitsEXT;

```

## Description

  * `VK_PRESENT_SCALING_ONE_TO_ONE_BIT_KHR` specifies that no scaling
    occurs, and pixels in the swapchain image are mapped to one and only one
    pixel in the surface.
    The mapping between pixels is defined by the chosen presentation
    gravity.
  * `VK_PRESENT_SCALING_ASPECT_RATIO_STRETCH_BIT_KHR` specifies that the
    swapchain image will be minified or magnified such that at least one of
    the resulting width or height is equal to the corresponding surface
    dimension, and the other resulting dimension is less than or equal to
    the corresponding surface dimension, with the aspect ratio of the
    resulting image being identical to that of the original swapchain image.
  * `VK_PRESENT_SCALING_STRETCH_BIT_KHR` specifies that the swapchain
    image will be minified or magnified such that the resulting image
    dimensions are equal to those of the surface.

## See Also

reflink:VK_EXT_surface_maintenance1, reflink:VK_KHR_surface_maintenance1, tlink:VkPresentScalingFlagsKHR

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentScalingFlagBitsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkSurfacePresentScalingCapabilitiesKHR](VkSurfacePresentScalingCapabilitiesKHR.md).

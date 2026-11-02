---
title: "VkDisplayPlaneCapabilitiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkDisplayPlaneCapabilitiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDisplayPlaneCapabilitiesKHR - Structure describing capabilities of a mode and plane combination

## C Specification

The `VkDisplayPlaneCapabilitiesKHR` structure is defined as:

```c
typedef struct VkDisplayPlaneCapabilitiesKHR {
    VkDisplayPlaneAlphaFlagsKHR    supportedAlpha;
    VkOffset2D                     minSrcPosition;
    VkOffset2D                     maxSrcPosition;
    VkExtent2D                     minSrcExtent;
    VkExtent2D                     maxSrcExtent;
    VkOffset2D                     minDstPosition;
    VkOffset2D                     maxDstPosition;
    VkExtent2D                     minDstExtent;
    VkExtent2D                     maxDstExtent;
} VkDisplayPlaneCapabilitiesKHR;
```

## Members

  * `supportedAlpha` is a bitmask of
    [VkDisplayPlaneAlphaFlagBitsKHR](VkDisplayPlaneAlphaFlagBitsKHR.md) describing the supported alpha
    blending modes.
  * `minSrcPosition` is the minimum source rectangle offset supported by
    this plane using the specified mode.
  * `maxSrcPosition` is the maximum source rectangle offset supported by
    this plane using the specified mode.
    The `x` and `y` components of `maxSrcPosition` must each be
    greater than or equal to the `x` and `y` components of
    `minSrcPosition`, respectively.
  * `minSrcExtent` is the minimum source rectangle size supported by
    this plane using the specified mode.
  * `maxSrcExtent` is the maximum source rectangle size supported by
    this plane using the specified mode.
  * `minDstPosition`, `maxDstPosition`, `minDstExtent`,
    `maxDstExtent` all have similar semantics to their corresponding
    ptext:*Src* equivalents, but apply to the output region within the mode
    rather than the input region within the source image.
    Unlike the ptext:*Src* offsets, `minDstPosition` and
    `maxDstPosition` may contain negative values.

## Description

The minimum and maximum position and extent fields describe the
implementation limits, if any, as they apply to the specified display mode
and plane.
Vendors may support displaying a subset of a swapchain's presentable images
on the specified display plane.
This is expressed by returning `minSrcPosition`, `maxSrcPosition`,
`minSrcExtent`, and `maxSrcExtent` values that indicate a range of
possible positions and sizes which may be used to specify the region within
the presentable images that source pixels will be read from when creating a
swapchain on the specified display mode and plane.

Vendors may also support mapping the presentable images`' content to a
subset or superset of the visible region in the specified display mode.
This is expressed by returning `minDstPosition`, `maxDstPosition`,
`minDstExtent` and `maxDstExtent` values that indicate a range of
possible positions and sizes which may be used to describe the region
within the display mode that the source pixels will be mapped to.

Other vendors may support only a 1-1 mapping between pixels in the
presentable images and the display mode.
This may be indicated by returning $(0,0)$ for `minSrcPosition`,
`maxSrcPosition`, `minDstPosition`, and `maxDstPosition`, and
(display mode width, display mode height) for `minSrcExtent`,
`maxSrcExtent`, `minDstExtent`, and `maxDstExtent`.

The value `supportedAlpha` must contain at least one valid
[VkDisplayPlaneAlphaFlagBitsKHR](VkDisplayPlaneAlphaFlagBitsKHR.md) bit.

These values indicate the limits of the implementation's individual fields.
Not all combinations of values within the offset and extent ranges returned
in `VkDisplayPlaneCapabilitiesKHR` are guaranteed to be supported.
Presentation requests specifying unsupported combinations may fail.

## See Also

reflink:VK_KHR_display, tlink:VkDisplayPlaneAlphaFlagsKHR, `VkDisplayPlaneCapabilities2KHR`, `VkExtent2D`, `VkOffset2D`, [vkGetDisplayPlaneCapabilitiesKHR](vkGetDisplayPlaneCapabilitiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDisplayPlaneCapabilitiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDisplayPlaneAlphaFlagBitsKHR](VkDisplayPlaneAlphaFlagBitsKHR.md), [vkGetDisplayPlaneCapabilitiesKHR](vkGetDisplayPlaneCapabilitiesKHR.md).

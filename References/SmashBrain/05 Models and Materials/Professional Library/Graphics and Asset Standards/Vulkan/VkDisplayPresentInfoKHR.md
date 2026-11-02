---
title: "VkDisplayPresentInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkDisplayPresentInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDisplayPresentInfoKHR - Structure describing parameters of a queue presentation to a swapchain

## C Specification

The `VkDisplayPresentInfoKHR` structure is defined as:

```c
typedef struct VkDisplayPresentInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkRect2D           srcRect;
    VkRect2D           dstRect;
    VkBool32           persistent;
} VkDisplayPresentInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcRect` is a rectangular region of pixels to present.
    It must be a subset of the image being presented.
    If `VkDisplayPresentInfoKHR` is not specified, this region will be
    assumed to be the entire presentable image.
  * `dstRect` is a rectangular region within the visible region of the
    swapchain's display mode.
    If `VkDisplayPresentInfoKHR` is not specified, this region will be
    assumed to be the entire visible region of the swapchain's mode.
    If the specified rectangle is a subset of the display mode's visible
    region, content from display planes below the swapchain's plane will be
    visible outside the rectangle.
    If there are no planes below the swapchain's, the area outside the
    specified rectangle will be black.
    If portions of the specified rectangle are outside of the display's
    visible region, pixels mapping only to those portions of the rectangle
    will be discarded.
  * `persistent`: If this is `VK_TRUE`, the display engine will
    enable buffered mode on displays that support it.
    This allows the display engine to stop sending content to the display
    until a new image is presented.
    The display will instead maintain a copy of the last presented image.
    This allows less power to be used, but may increase presentation
    latency.
    If `VkDisplayPresentInfoKHR` is not specified, persistent mode will
    not be used.

## Description

If the extent of the `srcRect` and `dstRect` are not equal, the
presented pixels will be scaled accordingly.

### Valid Usage
  * 
    `srcRect` must specify a rectangular region that is a subset of the
    image being presented
  * 
    `dstRect` must specify a rectangular region that is a subset of the
    `visibleRegion` parameter of the display mode the swapchain being
    presented uses
  * 
    If the `persistentContent` member of the
    [VkDisplayPropertiesKHR](VkDisplayPropertiesKHR.md) structure returned by
    [vkGetPhysicalDeviceDisplayPropertiesKHR](vkGetPhysicalDeviceDisplayPropertiesKHR.md) for the display the
    present operation targets is `VK_FALSE`, then `persistent` must
    be `VK_FALSE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DISPLAY_PRESENT_INFO_KHR`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_KHR_display_swapchain, `VkBool32`, `VkRect2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDisplayPresentInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDisplayPropertiesKHR](VkDisplayPropertiesKHR.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceDisplayPropertiesKHR](vkGetPhysicalDeviceDisplayPropertiesKHR.md).

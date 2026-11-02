---
title: "VkRectLayerKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkRectLayerKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRectLayerKHR - Structure containing a rectangle, including layer, changed by vkQueuePresentKHR for a given VkImage

## C Specification

The `VkRectLayerKHR` structure is defined as:

```c
typedef struct VkRectLayerKHR {
    VkOffset2D    offset;
    VkExtent2D    extent;
    uint32_t      layer;
} VkRectLayerKHR;
```

## Members

  * `offset` is the origin of the rectangle, in pixels.
  * `extent` is the size of the rectangle, in pixels.
  * `layer` is the layer of the image.
    For images with only one layer, the value of `layer` must be 0.

## Description

Some platforms allow the size of a surface to change, and then scale the
pixels of the image to fit the surface.
`VkRectLayerKHR` specifies pixels of the swapchain's image(s), which
will be constant for the life of the swapchain.

### Valid Usage
  * 
    The sum of `offset` and `extent`, after being transformed
    according to the `preTransform` member of the
    [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structure, must be no greater than the
    `imageExtent` member of the [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structure
    passed to [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md)
  * 
    `layer` must be less than the `imageArrayLayers` member of the
    [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md) structure passed to
    [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md)

## See Also

reflink:VK_KHR_incremental_present, `VkExtent2D`, `VkOffset2D`, [VkPresentRegionKHR](VkPresentRegionKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRectLayerKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentRegionKHR](VkPresentRegionKHR.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [vkCreateSwapchainKHR](vkCreateSwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

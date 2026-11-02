---
title: "VkPresentRegionKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentRegionKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentRegionKHR - Structure containing rectangular region changed by vkQueuePresentKHR for a given VkImage

## C Specification

For a given image and swapchain, the region to present is specified by the
`VkPresentRegionKHR` structure, which is defined as:

```c
typedef struct VkPresentRegionKHR {
    uint32_t                 rectangleCount;
    const VkRectLayerKHR*    pRectangles;
} VkPresentRegionKHR;
```

## Members

  * `rectangleCount` is the number of rectangles in `pRectangles`,
    or zero if the entire image has changed and should be presented.
  * `pRectangles` is either `NULL` or a pointer to an array of
    [VkRectLayerKHR](VkRectLayerKHR.md) structures.
    The [VkRectLayerKHR](VkRectLayerKHR.md) structure is the framebuffer coordinates, plus
    layer, of a portion of a presentable image that has changed and must be
    presented.
    If non-`NULL`, each entry in `pRectangles` is a rectangle of the
    given image that has changed since the last image was presented to the
    given swapchain.
    The rectangles must be specified relative to
    [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md)::`currentTransform`, regardless of
    the swapchain's `preTransform`.
    The presentation engine will apply the `preTransform` transformation
    to the rectangles, along with any further transformation it applies to
    the image content.

## Description

### Valid Usage (Implicit)
*  If `rectangleCount` is not `0`, and `pRectangles` is not `NULL`, `pRectangles` must be a valid pointer to an array of `rectangleCount` valid [VkRectLayerKHR](VkRectLayerKHR.md) structures

## See Also

reflink:VK_KHR_incremental_present, [VkPresentRegionsKHR](VkPresentRegionsKHR.md), [VkRectLayerKHR](VkRectLayerKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentRegionKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentRegionsKHR](VkPresentRegionsKHR.md), [VkRectLayerKHR](VkRectLayerKHR.md), [VkSurfaceCapabilitiesKHR](VkSurfaceCapabilitiesKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

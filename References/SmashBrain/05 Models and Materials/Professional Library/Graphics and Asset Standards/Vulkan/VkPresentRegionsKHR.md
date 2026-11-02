---
title: "VkPresentRegionsKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentRegionsKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentRegionsKHR - Structure hint of rectangular regions changed by vkQueuePresentKHR

## C Specification

When the ``VK_KHR_incremental_present`` extension is enabled,
additional fields can be specified that allow an application to specify
that only certain rectangular regions of the presentable images of a
swapchain are changed.
This is an optimization hint that a presentation engine may use to only
update the region of a surface that is actually changing.
The application still must ensure that all pixels of a presented image
contain the desired values, in case the presentation engine ignores this
hint.
An application can provide this hint by adding a `VkPresentRegionsKHR`
structure to the `pNext` chain of the [VkPresentInfoKHR](VkPresentInfoKHR.md) structure.

The `VkPresentRegionsKHR` structure is defined as:

```c
typedef struct VkPresentRegionsKHR {
    VkStructureType              sType;
    const void*                  pNext;
    uint32_t                     swapchainCount;
    const VkPresentRegionKHR*    pRegions;
} VkPresentRegionsKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is the number of swapchains being presented to by
    this command.
  * `pRegions` is `NULL` or a pointer to an array of
    [VkPresentRegionKHR](VkPresentRegionKHR.md) elements with `swapchainCount` entries.
    If not `NULL`, each element of `pRegions` contains the region that
    has changed since the last present to the swapchain in the corresponding
    entry in the [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pSwapchains` array.

## Description

### Valid Usage
  * 
    `swapchainCount` must be the same value as
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`, where
    [VkPresentInfoKHR](VkPresentInfoKHR.md) is included in the `pNext` chain of this
    `VkPresentRegionsKHR` structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_REGIONS_KHR`
*  If `pRegions` is not `NULL`, `pRegions` must be a valid pointer to an array of `swapchainCount` valid [VkPresentRegionKHR](VkPresentRegionKHR.md) structures
*  `swapchainCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_KHR_incremental_present, [VkPresentRegionKHR](VkPresentRegionKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentRegionsKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkPresentRegionKHR](VkPresentRegionKHR.md), [VkStructureType](VkStructureType.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

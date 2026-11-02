---
title: "VkPresentTimingsInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentTimingsInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentTimingsInfoEXT - Array of VkPresentTimingInfoEXT to chain with VkPresentInfoKHR

## C Specification

When the [`presentAtAbsoluteTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtAbsoluteTime) or
[`presentAtRelativeTime`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentAtRelativeTime) feature is
enabled, an application can instruct the presentation engine to attempt to
display an image at a specified time, or for a minimum duration, by
including the `VkPresentTimingsInfoEXT` structure in the `pNext`
chain of the [VkPresentInfoKHR](VkPresentInfoKHR.md) structure.

The `VkPresentTimingsInfoEXT` structure is defined as:

```c
typedef struct VkPresentTimingsInfoEXT {
    VkStructureType                  sType;
    const void*                      pNext;
    uint32_t                         swapchainCount;
    const VkPresentTimingInfoEXT*    pTimingInfos;
} VkPresentTimingsInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is the number of swapchains being presented to by
    this command.
  * `pTimingInfos` is `NULL` or a pointer to an array of
    [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md) elements with `swapchainCount` entries.
    If not `NULL`, each element of `pTimingInfos` contains timing
    information for the presentation of the image corresponding to the entry
    in the [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pImageIndices` array.

## Description

### Valid Usage
  * 
    `swapchainCount` must be equal to
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`
  * 
    All swapchains in [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pSwapchains` must have
    been created with the [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)::`flags` field
    containing `VK_SWAPCHAIN_CREATE_PRESENT_TIMING_BIT_EXT`
  * 
    For each member of [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pSwapchains`, if the
    associated [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md)::`targetTime` is not zero,
    the swapchain's current present mode must be
    `VK_PRESENT_MODE_FIFO_LATEST_READY_KHR`,
    `VK_PRESENT_MODE_FIFO_KHR` or `VK_PRESENT_MODE_FIFO_RELAXED_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_TIMINGS_INFO_EXT`
*  If `pTimingInfos` is not `NULL`, `pTimingInfos` must be a valid pointer to an array of `swapchainCount` valid [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md) structures
*  `swapchainCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_EXT_present_timing, [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentTimingsInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkPresentTimingInfoEXT](VkPresentTimingInfoEXT.md), [VkStructureType](VkStructureType.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md).

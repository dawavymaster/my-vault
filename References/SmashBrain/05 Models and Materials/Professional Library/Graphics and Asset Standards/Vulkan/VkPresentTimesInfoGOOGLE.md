---
title: "VkPresentTimesInfoGOOGLE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentTimesInfoGOOGLE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentTimesInfoGOOGLE - The earliest time each image should be presented

## C Specification

When the ``VK_GOOGLE_display_timing`` extension is enabled, additional
fields can be specified that allow an application to specify the earliest
time that an image should be displayed.
This allows an application to avoid stutter that is caused by an image being
displayed earlier than planned.
Such stuttering can occur with both fixed and variable-refresh-rate
displays, because stuttering occurs when the geometry is not correctly
positioned for when the image is displayed.
An application can instruct the presentation engine that an image should
not be displayed earlier than a specified time by adding a
`VkPresentTimesInfoGOOGLE` structure to the `pNext` chain of the
[VkPresentInfoKHR](VkPresentInfoKHR.md) structure.

The `VkPresentTimesInfoGOOGLE` structure is defined as:

```c
typedef struct VkPresentTimesInfoGOOGLE {
    VkStructureType               sType;
    const void*                   pNext;
    uint32_t                      swapchainCount;
    const VkPresentTimeGOOGLE*    pTimes;
} VkPresentTimesInfoGOOGLE;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is the number of swapchains being presented to by
    this command.
  * `pTimes` is `NULL` or a pointer to an array of
    [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md) elements with `swapchainCount` entries.
    If not `NULL`, each element of `pTimes` contains the earliest time
    to present the image corresponding to the entry in the
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pImageIndices` array.

## Description

### Valid Usage
  * 
    `swapchainCount` must be the same value as
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`, where
    [VkPresentInfoKHR](VkPresentInfoKHR.md) is included in the `pNext` chain of this
    `VkPresentTimesInfoGOOGLE` structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_TIMES_INFO_GOOGLE`
*  If `pTimes` is not `NULL`, `pTimes` must be a valid pointer to an array of `swapchainCount` [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md) structures
*  `swapchainCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_GOOGLE_display_timing, [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentTimesInfoGOOGLE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkPresentTimeGOOGLE](VkPresentTimeGOOGLE.md), [VkStructureType](VkStructureType.md).

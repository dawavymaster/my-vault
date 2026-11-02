---
title: "VkPresentIdKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentIdKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentIdKHR - The list of presentation identifiers

## C Specification

The `VkPresentIdKHR` structure is defined as:

```c
typedef struct VkPresentIdKHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           swapchainCount;
    const uint64_t*    pPresentIds;
} VkPresentIdKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is the number of swapchains being presented to the
    [vkQueuePresentKHR](vkQueuePresentKHR.md) command.
  * `pPresentIds` is `NULL` or a pointer to an array of `uint64_t`
    with `swapchainCount` entries.
    If not `NULL`, each non-zero value in `pPresentIds` specifies the
    present id to be associated with the presentation of the swapchain with
    the same index in the [vkQueuePresentKHR](vkQueuePresentKHR.md) call.

## Description

For applications to be able to reference specific presentation events queued
by a call to [vkQueuePresentKHR](vkQueuePresentKHR.md), an identifier needs to be associated
with them.
When the [`presentId`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentId) feature is enabled,
applications can include the `VkPresentIdKHR` structure in the
`pNext` chain of the [VkPresentInfoKHR](VkPresentInfoKHR.md) structure to supply
identifiers.

Each [VkSwapchainKHR](VkSwapchainKHR.md) has a presentId associated with it.
This value is initially zero when the [VkSwapchainKHR](VkSwapchainKHR.md) is created.

When a `VkPresentIdKHR` structure with a non-NULL `pPresentIds` is
included in the `pNext` chain of a [VkPresentInfoKHR](VkPresentInfoKHR.md) structure,
each `pSwapchains` entry has a presentId associated in the
`pPresentIds` array at the same index as the swapchain in the
`pSwapchains` array.
If this presentId is non-zero, then the application can later use this
value to refer to that image presentation.
A value of zero indicates that this presentation has no associated
presentId.
A non-zero presentId must be greater than any non-zero presentId passed
previously by the application for the same swapchain.

There is no requirement for any precise timing relationship between the
presentation of the image to the user and the update of the presentId value,
but implementations should make this as close as possible to the
presentation of the first pixel in the new image to the user.

### Valid Usage
  * 
    `swapchainCount` must be the same value as
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`, where this
    `VkPresentIdKHR` is in the `pNext` chain of the
    [VkPresentInfoKHR](VkPresentInfoKHR.md) structure
  * 
    Each non-zero entry in `pPresentIds` must be greater than all
    previously submitted present ids for the associated swapchain in
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pSwapchains`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_ID_KHR`
*  If `pPresentIds` is not `NULL`, `pPresentIds` must be a valid pointer to an array of `swapchainCount` `uint64_t` values
*  `swapchainCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_KHR_present_id, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentIdKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

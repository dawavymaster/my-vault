---
title: "VkPresentId2KHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentId2KHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentId2KHR - The list of presentation identifiers

## C Specification

The `VkPresentId2KHR` structure is defined as:

```c
typedef struct VkPresentId2KHR {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           swapchainCount;
    const uint64_t*    pPresentIds;
} VkPresentId2KHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchainCount` is the number of swapchains being presented to the
    [vkQueuePresentKHR](vkQueuePresentKHR.md) command.
  * `pPresentIds` is `NULL` or a pointer to an array of uint64_t with
    `swapchainCount` entries.
    If not `NULL`, each non-zero value in `pPresentIds` specifies the
    present id to be associated with the presentation of the swapchain with
    the same index in the [vkQueuePresentKHR](vkQueuePresentKHR.md) call.

## Description

For applications to be able to reference specific presentation events queued
by a call to [vkQueuePresentKHR](vkQueuePresentKHR.md), an identifier needs to be associated
with them.

When the [VkSurfaceCapabilitiesPresentId2KHR](VkSurfaceCapabilitiesPresentId2KHR.md) surface capability is
present for a surface, applications can include the `VkPresentId2KHR`
structure in the `pNext` chain of the [VkPresentInfoKHR](VkPresentInfoKHR.md) structure
to associate an identifier with each presentation request.
The `pPresentIds` provides an identifier for the swapchain present at
the corresponding index in [VkPresentInfoKHR](VkPresentInfoKHR.md)'s `pSwapchains` array.

If this presentId is non-zero, then the application can later use this
value to refer to that image presentation.
A value of zero indicates that this presentation has no associated
presentId.
A non-zero presentId must be greater than any non-zero presentId passed
previously by the application for the same swapchain.

If a non-zero presentId was provided, this may be used with
[vkWaitForPresent2KHR](vkWaitForPresent2KHR.md) for the application to synchronize against the
presentation engine's processing of the presentation request.

**NOTE**
The ID namespace used by this extension must be shared with other
extensions that allow the application to provide a 64-bit monotonically
increasing presentation ID, such as the original VK_KHR_present_id.

This is to allow existing extensions that depend on VK_KHR_present_id to use
VK_KHR_present_id2 provided IDs without change, as well as to simplify
writing future extensions that require application provided presentation
IDs.

### Valid Usage
  * 
    `swapchainCount` must be the same value as
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`swapchainCount`, where this
    `VkPresentId2KHR` is in the `pNext` chain of the
    [VkPresentInfoKHR](VkPresentInfoKHR.md) structure
  * 
    Each non-zero entry in `pPresentIds` must be greater than all
    previously submitted present ids for the associated swapchain in
    [VkPresentInfoKHR](VkPresentInfoKHR.md)::`pSwapchains`
  * 
    The swapchain must have been created with
    `VK_SWAPCHAIN_CREATE_PRESENT_ID_2_BIT_KHR` bit set in the
    [VkSwapchainCreateFlagBitsKHR](VkSwapchainCreateFlagBitsKHR.md) field

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_ID_2_KHR`
*  If `pPresentIds` is not `NULL`, `pPresentIds` must be a valid pointer to an array of `swapchainCount` `uint64_t` values
*  `swapchainCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkPresentInfoKHR](VkPresentInfoKHR.md)

## See Also

reflink:VK_KHR_present_id2, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentId2KHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPresentInfoKHR](VkPresentInfoKHR.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilitiesPresentId2KHR](VkSurfaceCapabilitiesPresentId2KHR.md), [VkSwapchainCreateFlagBitsKHR](VkSwapchainCreateFlagBitsKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md), [vkWaitForPresent2KHR](vkWaitForPresent2KHR.md).

---
title: "VkPresentInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkPresentInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPresentInfoKHR - Structure describing parameters of a queue presentation

## C Specification

The `VkPresentInfoKHR` structure is defined as:

```c
typedef struct VkPresentInfoKHR {
    VkStructureType          sType;
    const void*              pNext;
    uint32_t                 waitSemaphoreCount;
    const VkSemaphore*       pWaitSemaphores;
    uint32_t                 swapchainCount;
    const VkSwapchainKHR*    pSwapchains;
    const uint32_t*          pImageIndices;
    VkResult*                pResults;
} VkPresentInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `waitSemaphoreCount` is the number of semaphores to wait for before
    issuing the present request.
    The number may be zero.
  * `pWaitSemaphores` is `NULL` or a pointer to an array of
    [VkSemaphore](VkSemaphore.md) objects with `waitSemaphoreCount` entries, and
    specifies the semaphores to wait for before issuing the present request.
  * `swapchainCount` is the number of swapchains being presented to by
    this command.
  * `pSwapchains` is a pointer to an array of [VkSwapchainKHR](VkSwapchainKHR.md)
    objects with `swapchainCount` entries.
  * `pImageIndices` is a pointer to an array of indices into the array
    of each swapchain's presentable images, with `swapchainCount`
    entries.
    Each entry in this array identifies the image to present on the
    corresponding entry in the `pSwapchains` array.
  * `pResults` is a pointer to an array of [VkResult](VkResult.md) typed elements
    with `swapchainCount` entries.
    Applications that do not need per-swapchain results can use `NULL` for
    `pResults`.
    If non-`NULL`, each entry in `pResults` will be set to the
    [VkResult](VkResult.md) for presenting the swapchain corresponding to the same
    index in `pSwapchains`.

## Description

Before an application can present an image, the image's layout must be
transitioned to the `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR`
layout, or for a shared presentable image the
`VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR` layout.

**NOTE**
When transitioning the image to the appropriate layout, there is no need to
delay subsequent processing, or perform any visibility operations (as
[vkQueuePresentKHR](vkQueuePresentKHR.md) performs automatic visibility operations).
To achieve this, the `dstAccessMask` member of the
[VkImageMemoryBarrier](VkImageMemoryBarrier.md) should be `0`, and the `dstStageMask`
parameter should be `VK_PIPELINE_STAGE_BOTTOM_OF_PIPE_BIT`.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) of
each [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting) defined
by this structure includes presentation of each image indicated by
`pSwapchains` and `pImageIndices`.

### Valid Usage
  * 
    Elements of `pSwapchains` must be unique
  * 
    Each element of `pImageIndices` must be the index of a presentable
    image acquired from the swapchain specified by the corresponding element
    of the `pSwapchains` array, and the presented image subresource
    must be in the `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR`
    or `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`
    layout at the time the operation is executed on a `VkDevice`
  * 
    If a [VkPresentIdKHR](VkPresentIdKHR.md) structure is included in the `pNext`
    chain, and the [`presentId`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentId) feature is not
    enabled, each `presentIds` entry in that structure must be NULL
  * 
    If the [`swapchainMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-swapchainMaintenance1)
    feature is not enabled, then the `pNext` chain must not include a
    [VkSwapchainPresentFenceInfoKHR](VkSwapchainPresentFenceInfoKHR.md) structure
  * 
    If any element of the `pSwapchains` array has been created with
    [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), all of the elements of this
    array must be created with [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md)
  * 
    If the `pNext` chain of this structure includes a
    `VkFrameBoundaryTensorsARM` structure then it must also include a
    [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md) structure
  * 
    If a [VkPresentId2KHR](VkPresentId2KHR.md) structure is included in the `pNext`
    chain, and the [`presentId2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-presentId2) feature is not
    enabled, each `presentIds` entry in that structure must be zero
  * 
    If a [VkPresentId2KHR](VkPresentId2KHR.md) structure is included and contains non-zero
    presentIds, `presentId2Supported` must be `VK_TRUE` in the
    [VkSurfaceCapabilitiesPresentId2KHR](VkSurfaceCapabilitiesPresentId2KHR.md) structure returned by
    [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md) for the `surface`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PRESENT_INFO_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDeviceGroupPresentInfoKHR](VkDeviceGroupPresentInfoKHR.md), [VkDisplayPresentInfoKHR](VkDisplayPresentInfoKHR.md), [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), `VkFrameBoundaryTensorsARM`, `VkPresentFrameTokenGGP`, [VkPresentId2KHR](VkPresentId2KHR.md), [VkPresentIdKHR](VkPresentIdKHR.md), [VkPresentRegionsKHR](VkPresentRegionsKHR.md), [VkPresentTimesInfoGOOGLE](VkPresentTimesInfoGOOGLE.md), [VkPresentTimingsInfoEXT](VkPresentTimingsInfoEXT.md), [VkSetPresentConfigNV](VkSetPresentConfigNV.md), [VkSwapchainPresentFenceInfoKHR](VkSwapchainPresentFenceInfoKHR.md), or [VkSwapchainPresentModeInfoKHR](VkSwapchainPresentModeInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `waitSemaphoreCount` is not `0`, `pWaitSemaphores` must be a valid pointer to an array of `waitSemaphoreCount` valid [VkSemaphore](VkSemaphore.md) handles
*  `pSwapchains` must be a valid pointer to an array of `swapchainCount` valid [VkSwapchainKHR](VkSwapchainKHR.md) handles
*  `pImageIndices` must be a valid pointer to an array of `swapchainCount` `uint32_t` values
*  If `pResults` is not `NULL`, `pResults` must be a valid pointer to an array of `swapchainCount` [VkResult](VkResult.md) values
*  `swapchainCount` must be greater than `0`
*  Both of the elements of `pSwapchains`, and the elements of `pWaitSemaphores` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} each member of `pWaitSemaphores` must be externally synchronized
* {externsyncprefix} each member of `pSwapchains` must be externally synchronized

## See Also

reflink:VK_KHR_swapchain, [VkResult](VkResult.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPresentInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceGroupPresentInfoKHR](VkDeviceGroupPresentInfoKHR.md), [VkDisplayPresentInfoKHR](VkDisplayPresentInfoKHR.md), [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkPresentId2KHR](VkPresentId2KHR.md), [VkPresentIdKHR](VkPresentIdKHR.md), [VkPresentRegionsKHR](VkPresentRegionsKHR.md), [VkPresentTimesInfoGOOGLE](VkPresentTimesInfoGOOGLE.md), [VkPresentTimingsInfoEXT](VkPresentTimingsInfoEXT.md), [VkResult](VkResult.md), [VkSemaphore](VkSemaphore.md), [VkSetPresentConfigNV](VkSetPresentConfigNV.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilitiesPresentId2KHR](VkSurfaceCapabilitiesPresentId2KHR.md), [VkSwapchainKHR](VkSwapchainKHR.md), [VkSwapchainPresentFenceInfoKHR](VkSwapchainPresentFenceInfoKHR.md), [VkSwapchainPresentModeInfoKHR](VkSwapchainPresentModeInfoKHR.md), [VkSwapchainPresentModesCreateInfoKHR](VkSwapchainPresentModesCreateInfoKHR.md), [vkGetPhysicalDeviceSurfaceCapabilities2KHR](vkGetPhysicalDeviceSurfaceCapabilities2KHR.md), [vkQueuePresentKHR](vkQueuePresentKHR.md).

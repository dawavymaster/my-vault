---
title: "VkBindImageMemorySwapchainInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBindImageMemorySwapchainInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBindImageMemorySwapchainInfoKHR - Structure specifying swapchain image memory to bind to

## C Specification

If the `pNext` chain of [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md) includes a
`VkBindImageMemorySwapchainInfoKHR` structure, then that structure
includes a swapchain handle and image index indicating that the image will
be bound to memory from that swapchain.

The `VkBindImageMemorySwapchainInfoKHR` structure is defined as:

```c
typedef struct VkBindImageMemorySwapchainInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkSwapchainKHR     swapchain;
    uint32_t           imageIndex;
} VkBindImageMemorySwapchainInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchain` is dlink:VK_NULL_HANDLE or a swapchain handle.
  * `imageIndex` is an image index within `swapchain`.

## Description

If `swapchain` is not `NULL`, the `swapchain` and `imageIndex`
are used to determine the memory that the image is bound to, instead of
`memory` and `memoryOffset`.

Memory can be bound to a swapchain and use the `pDeviceIndices` or
`pSplitInstanceBindRegions` members of
[VkBindImageMemoryDeviceGroupInfo](VkBindImageMemoryDeviceGroupInfo.md).

### Valid Usage
  * 
    `imageIndex` must be less than the number of images in
    `swapchain`
  * 
    If the `swapchain` has been created with
    `VK_SWAPCHAIN_CREATE_DEFERRED_MEMORY_ALLOCATION_BIT_KHR`,
    `imageIndex` must be one that has previously been returned by
    [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md) or [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_IMAGE_MEMORY_SWAPCHAIN_INFO_KHR`
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

### Structure Chaining
Extends the structure::
  * [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_KHR_swapchain, reflink:VK_VERSION_1_1, [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindImageMemorySwapchainInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindImageMemoryDeviceGroupInfo](VkBindImageMemoryDeviceGroupInfo.md), [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkAcquireNextImage2KHR](vkAcquireNextImage2KHR.md), [vkAcquireNextImageKHR](vkAcquireNextImageKHR.md).

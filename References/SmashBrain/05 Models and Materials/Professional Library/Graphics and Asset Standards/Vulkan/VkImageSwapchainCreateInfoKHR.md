---
title: "VkImageSwapchainCreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageSwapchainCreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageSwapchainCreateInfoKHR - Specify that an image will be bound to swapchain memory

## C Specification

If the `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageSwapchainCreateInfoKHR` structure, then that structure includes
a swapchain handle indicating that the image will be bound to memory from
that swapchain.

The `VkImageSwapchainCreateInfoKHR` structure is defined as:

```c
typedef struct VkImageSwapchainCreateInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkSwapchainKHR     swapchain;
} VkImageSwapchainCreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchain` is dlink:VK_NULL_HANDLE or a handle of a swapchain that
    the image will be bound to.

## Description

### Valid Usage
  * 
    If `swapchain` is not dlink:VK_NULL_HANDLE, the fields of
    [VkImageCreateInfo](VkImageCreateInfo.md) must match the
    [implied image creation parameters](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#swapchain-wsi-image-create-info)
    of the swapchain

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_SWAPCHAIN_CREATE_INFO_KHR`
*  If `swapchain` is not dlink:VK_NULL_HANDLE, `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle

### Structure Chaining
Extends the structure::
  * [VkImageCreateInfo](VkImageCreateInfo.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_KHR_swapchain, reflink:VK_VERSION_1_1, [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageSwapchainCreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md).

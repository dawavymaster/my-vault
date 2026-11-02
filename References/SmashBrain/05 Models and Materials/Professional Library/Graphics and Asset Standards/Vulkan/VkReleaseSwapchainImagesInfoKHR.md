---
title: "VkReleaseSwapchainImagesInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc"
license: "CC-BY-4.0"
---

# VkReleaseSwapchainImagesInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_surface/wsi.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2021 BlackBerry Limited. Copyright (c) 2018-2020 The Brenwill Workshop Ltd. Copyright (c) 2018-2020 Google LLC Copyright (c) 2025 Huawei Technologies Co. Ltd. Copyright (c) 2018-2020 Nintendo Copyright (c) 2018-2022 NVIDIA Corporation. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkReleaseSwapchainImagesInfoKHR - Structure describing a list of swapchain image indices to be released

## C Specification

The `VkReleaseSwapchainImagesInfoKHR` structure is defined as:

```c
typedef struct VkReleaseSwapchainImagesInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkSwapchainKHR     swapchain;
    uint32_t           imageIndexCount;
    const uint32_t*    pImageIndices;
} VkReleaseSwapchainImagesInfoKHR;
```

```c
typedef VkReleaseSwapchainImagesInfoKHR VkReleaseSwapchainImagesInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `swapchain` is a swapchain to which images are being released.
  * `imageIndexCount` is the number of image indices to be released.
  * `pImageIndices` is a pointer to an array of indices into the array
    of `swapchain`'s presentable images, with `imageIndexCount`
    entries.

## Description

### Valid Usage
  * 
    Each element of `pImageIndices` must be the index of a presentable
    image acquired from the swapchain specified by `swapchain`
  * 
    All uses of presentable images identified by elements of
    `pImageIndices` must have completed execution

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RELEASE_SWAPCHAIN_IMAGES_INFO_KHR`
*  `pNext` must be `NULL`
*  `swapchain` must be a valid [VkSwapchainKHR](VkSwapchainKHR.md) handle
*  `pImageIndices` must be a valid pointer to an array of `imageIndexCount` `uint32_t` values
*  `imageIndexCount` must be greater than `0`

### {externsynctitle}
* {externsyncprefix} `swapchain` must be externally synchronized

## See Also

reflink:VK_EXT_swapchain_maintenance1, reflink:VK_KHR_swapchain_maintenance1, [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkReleaseSwapchainImagesKHR](vkReleaseSwapchainImagesKHR.md), [vkReleaseSwapchainImagesKHR](vkReleaseSwapchainImagesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkReleaseSwapchainImagesInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkSwapchainKHR](VkSwapchainKHR.md), [vkReleaseSwapchainImagesKHR](vkReleaseSwapchainImagesKHR.md).

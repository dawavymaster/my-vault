---
title: "VkImageFormatListCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageFormatListCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkImageFormatListCreateInfo - Specify that an image can be used with a particular set of formats

## C Specification

If the `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageFormatListCreateInfo` structure, then that structure contains a
list of all formats that can be used when creating views of this image.

The `VkImageFormatListCreateInfo` structure is defined as:

```c
typedef struct VkImageFormatListCreateInfo {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           viewFormatCount;
    const VkFormat*    pViewFormats;
} VkImageFormatListCreateInfo;
```

```c
typedef VkImageFormatListCreateInfo VkImageFormatListCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `viewFormatCount` is the number of entries in the `pViewFormats`
    array.
  * `pViewFormats` is a pointer to an array of [VkFormat](VkFormat.md) values
    specifying all formats which can be used when creating views of this
    image.

## Description

If `viewFormatCount` is zero, `pViewFormats` is ignored and the
image is created as if the `VkImageFormatListCreateInfo` structure were
not included in the `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md).

### Valid Usage
  * 
    If `viewFormatCount` is not 0, each element of `pViewFormats`
    must not be `VK_FORMAT_UNDEFINED`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_FORMAT_LIST_CREATE_INFO`
*  If `viewFormatCount` is not `0`, `pViewFormats` must be a valid pointer to an array of `viewFormatCount` valid [VkFormat](VkFormat.md) values

### Structure Chaining
Extends the structures::
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)
  * [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)

## See Also

reflink:VK_KHR_image_format_list, reflink:VK_VERSION_1_2, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageFormatListCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md).

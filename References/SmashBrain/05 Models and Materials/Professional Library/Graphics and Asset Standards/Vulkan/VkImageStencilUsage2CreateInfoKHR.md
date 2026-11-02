---
title: "VkImageStencilUsage2CreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageStencilUsage2CreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageStencilUsage2CreateInfoKHR - Specify separate 64-bit usage flags for the stencil aspect of a depth-stencil image

## C Specification

The `VkImageStencilUsage2CreateInfoKHR` structure is defined as:

```c
typedef struct VkImageStencilUsage2CreateInfoKHR {
    VkStructureType          sType;
    void*                    pNext;
    VkImageUsageFlags2KHR    stencilUsage;
} VkImageStencilUsage2CreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stencilUsage` is a bitmask of [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md)
    describing the intended usage of the stencil aspect of the image.

## Description

If the `pNext` chain of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageStencilUsage2CreateInfoKHR` structure, then that structure
includes the usage flags specific to the stencil aspect of the image for an
image with a depth-stencil format.

This structure specifies image usages which only apply to the stencil aspect
of a depth/stencil format image.
When this structure is included in the `pNext` chain of
[VkImageCreateInfo](VkImageCreateInfo.md), the stencil aspect of the image must only be used
as specified by `stencilUsage`.
Use of other aspects of an image is unaffected by this structure.

This structure can also be included in the `pNext` chain of
[VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) to query additional capabilities
specific to image creation parameter combinations including a separate set
of usage flags for the stencil aspect of the image using
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).
When this structure is not included in the `pNext` chain of
[VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) then the implicit value of
`stencilUsage` matches that of
[VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)::`usage`.

### Valid Usage
  * 
    If `stencilUsage` includes
    `VK_IMAGE_USAGE_2_TRANSIENT_ATTACHMENT_BIT_KHR`, it must not
    include bits other than
    `VK_IMAGE_USAGE_2_DEPTH_STENCIL_ATTACHMENT_BIT_KHR` or
    `VK_IMAGE_USAGE_2_INPUT_ATTACHMENT_BIT_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_STENCIL_USAGE_2_CREATE_INFO_KHR`
*  `stencilUsage` must be a valid combination of [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md) values

### Structure Chaining
Extends the structures::
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)

## See Also

reflink:VK_EXT_separate_stencil_usage, reflink:VK_KHR_extended_flags, reflink:VK_VERSION_1_2, tlink:VkImageUsageFlags2KHR, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageStencilUsage2CreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).

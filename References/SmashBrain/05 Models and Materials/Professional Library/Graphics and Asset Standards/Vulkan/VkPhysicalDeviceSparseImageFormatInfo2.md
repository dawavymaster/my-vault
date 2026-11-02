---
title: "VkPhysicalDeviceSparseImageFormatInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceSparseImageFormatInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPhysicalDeviceSparseImageFormatInfo2 - Structure specifying sparse image format inputs

## C Specification

The `VkPhysicalDeviceSparseImageFormatInfo2` structure is defined as:

```c
typedef struct VkPhysicalDeviceSparseImageFormatInfo2 {
    VkStructureType          sType;
    const void*              pNext;
    VkFormat                 format;
    VkImageType              type;
    VkSampleCountFlagBits    samples;
    VkImageUsageFlags        usage;
    VkImageTiling            tiling;
} VkPhysicalDeviceSparseImageFormatInfo2;
```

```c
typedef VkPhysicalDeviceSparseImageFormatInfo2 VkPhysicalDeviceSparseImageFormatInfo2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `format` is the image format.
  * `type` is the dimensionality of the image.
  * `samples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value specifying the
    number of samples per texel.
  * `usage` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) describing the
    intended usage of the image.
  * `tiling` is the tiling arrangement of the texel blocks in memory.

## Description

Only usage flags representable in [VkImageUsageFlagBits](VkImageUsageFlagBits.md) are returned in
`usage`.
If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, all usage flags are returned in
[VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`usage`.

### Valid Usage
  * 
    `samples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value that is
    set in [VkImageFormatProperties](VkImageFormatProperties.md)::`sampleCounts` returned by
    [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md)
    or [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md)
    with `format`, `type`, `tiling`, and `usage` equal to
    those in this command

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_SPARSE_IMAGE_FORMAT_INFO_2`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `type` must be a valid `VkImageType` value
*  `samples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  `tiling` must be a valid `VkImageTiling` value

## See Also

reflink:VK_KHR_get_physical_device_properties2, reflink:VK_VERSION_1_1, [VkFormat](VkFormat.md), `VkImageTiling`, `VkImageType`, tlink:VkImageUsageFlags, [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceSparseImageFormatProperties2](vkGetPhysicalDeviceSparseImageFormatProperties2.md), [vkGetPhysicalDeviceSparseImageFormatProperties2](vkGetPhysicalDeviceSparseImageFormatProperties2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceSparseImageFormatInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkImageFormatProperties](VkImageFormatProperties.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceImageFormatProperties](vkGetPhysicalDeviceImageFormatProperties.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md), [vkGetPhysicalDeviceSparseImageFormatProperties2](vkGetPhysicalDeviceSparseImageFormatProperties2.md).

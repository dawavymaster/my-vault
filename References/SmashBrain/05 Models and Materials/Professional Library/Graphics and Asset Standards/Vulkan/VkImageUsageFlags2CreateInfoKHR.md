---
title: "VkImageUsageFlags2CreateInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageUsageFlags2CreateInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageUsageFlags2CreateInfoKHR - Extended image usage flags

## C Specification

The `VkImageUsageFlags2CreateInfoKHR` structure is defined as:

```c
typedef struct VkImageUsageFlags2CreateInfoKHR {
    VkStructureType          sType;
    void*                    pNext;
    VkImageUsageFlags2KHR    usage;
} VkImageUsageFlags2CreateInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `usage` is a bitmask of [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md) specifying
    allowed usages of the image.

## Description

If this structure is included in the `pNext` chain of an image creation
structure, `usage` is used instead of the corresponding `usage`
value passed in that creation structure, allowing additional usage flags to
be specified.

If this structure is included in the `pNext` chain of a query structure
including tlink:VkImageCreateFlags, the usage flags of the image are
returned in `flags` of this structure, allowing additional usage flags
to be queried.
The flags representable in tlink:VkImageUsageFlags are still returned in the
query structure in this case.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_USAGE_FLAGS_2_CREATE_INFO_KHR`
*  `usage` must be a valid combination of [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md) values

### Structure Chaining
Extends the structures::
  * [VkFramebufferAttachmentImageInfo](VkFramebufferAttachmentImageInfo.md)
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)
  * [VkPhysicalDeviceSparseImageFormatInfo2](VkPhysicalDeviceSparseImageFormatInfo2.md)
  * `VkPhysicalDeviceVideoFormatInfoKHR`
  * [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md)
  * [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)
  * [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md)

## See Also

reflink:VK_KHR_extended_flags, tlink:VkImageUsageFlags2KHR, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageUsageFlags2CreateInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFramebufferAttachmentImageInfo](VkFramebufferAttachmentImageInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageUsageFlagBits2KHR](VkImageUsageFlagBits2KHR.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkPhysicalDeviceSparseImageFormatInfo2](VkPhysicalDeviceSparseImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [VkSurfaceCapabilities2KHR](VkSurfaceCapabilities2KHR.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md), [VkVideoFormatPropertiesKHR](VkVideoFormatPropertiesKHR.md).

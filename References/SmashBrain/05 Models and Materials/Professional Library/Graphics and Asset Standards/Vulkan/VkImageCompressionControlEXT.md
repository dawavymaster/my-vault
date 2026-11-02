---
title: "VkImageCompressionControlEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageCompressionControlEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageCompressionControlEXT - Specify image compression properties

## C Specification

If the `pNext` list of [VkImageCreateInfo](VkImageCreateInfo.md) includes a
`VkImageCompressionControlEXT` structure, then that structure describes
compression controls for this image.

The `VkImageCompressionControlEXT` structure is defined as:

```c
typedef struct VkImageCompressionControlEXT {
    VkStructureType                         sType;
    const void*                             pNext;
    VkImageCompressionFlagsEXT              flags;
    uint32_t                                compressionControlPlaneCount;
    VkImageCompressionFixedRateFlagsEXT*    pFixedRateFlags;
} VkImageCompressionControlEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkImageCompressionFlagBitsEXT](VkImageCompressionFlagBitsEXT.md)
    describing compression controls for the image.
  * `compressionControlPlaneCount` is the number of entries in the
    `pFixedRateFlags` array.
  * `pFixedRateFlags` is `NULL` or a pointer to an array of
    tlink:VkImageCompressionFixedRateFlagsEXT bitfields describing allowed
    fixed-rate compression rates of each image plane.
    It is ignored if `flags` does not include
    `VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT`.

## Description

If enabled, fixed-rate compression is done in an implementation-defined
manner and may be applied at block granularity.
In that case, a write to an individual texel may modify the value of other
texels in the same block.

### Valid Usage
  * 
    `flags` must be one of `VK_IMAGE_COMPRESSION_DEFAULT_EXT`,
    `VK_IMAGE_COMPRESSION_FIXED_RATE_DEFAULT_EXT`,
    `VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT`, or
    `VK_IMAGE_COMPRESSION_DISABLED_EXT`
  * 
    If `flags` includes
    `VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT`,
    `pFixedRateFlags` must not be `NULL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_COMPRESSION_CONTROL_EXT`

### Structure Chaining
Extends the structures::
  * [VkImageCreateInfo](VkImageCreateInfo.md)
  * [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md)
  * [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md)

**NOTE**
Some combinations of compression properties may not be supported.
For example, some implementations may not support different fixed-rate
compression rates per plane of a [multi-planar
format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) and will not be able to enable fixed-rate compression for any plane
if the requested rates differ.

## See Also

reflink:VK_EXT_image_compression_control, tlink:VkImageCompressionFixedRateFlagsEXT, tlink:VkImageCompressionFlagsEXT, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageCompressionControlEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCompressionFlagBitsEXT](VkImageCompressionFlagBitsEXT.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [VkSwapchainCreateInfoKHR](VkSwapchainCreateInfoKHR.md).

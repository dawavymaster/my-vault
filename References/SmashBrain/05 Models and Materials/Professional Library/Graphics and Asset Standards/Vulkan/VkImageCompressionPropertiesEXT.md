---
title: "VkImageCompressionPropertiesEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageCompressionPropertiesEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageCompressionPropertiesEXT - Compression properties of an image

## C Specification

To query the compression properties of an image, add a
`VkImageCompressionPropertiesEXT` structure to the `pNext` chain of
the `VkSubresourceLayout2` structure in a call to
[vkGetImageSubresourceLayout2](vkGetImageSubresourceLayout2.md).

To determine the compression rates that are supported for a given image
format, add a `VkImageCompressionPropertiesEXT` structure to the
`pNext` chain of the [VkImageFormatProperties2](VkImageFormatProperties2.md) structure in a call
to [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).

**NOTE**
Since fixed-rate compression is disabled by default, the
`VkImageCompressionPropertiesEXT` structure passed to
[vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md) will not indicate any
fixed-rate compression support unless a [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md)
structure is also included in the `pNext` chain of the
[VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md) structure passed to the same command.

The `VkImageCompressionPropertiesEXT` structure is defined as:

```c
typedef struct VkImageCompressionPropertiesEXT {
    VkStructureType                        sType;
    void*                                  pNext;
    VkImageCompressionFlagsEXT             imageCompressionFlags;
    VkImageCompressionFixedRateFlagsEXT    imageCompressionFixedRateFlags;
} VkImageCompressionPropertiesEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `imageCompressionFlags` returns a value describing the compression
    controls that apply to the image.
    The value will be either `VK_IMAGE_COMPRESSION_DEFAULT_EXT` to
    indicate no fixed-rate compression,
    `VK_IMAGE_COMPRESSION_FIXED_RATE_EXPLICIT_EXT` to indicate
    fixed-rate compression, or `VK_IMAGE_COMPRESSION_DISABLED_EXT` to
    indicate no compression.
  * `imageCompressionFixedRateFlags` returns a
    tlink:VkImageCompressionFixedRateFlagsEXT value describing the
    compression rates that apply to the specified aspect of the image.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_COMPRESSION_PROPERTIES_EXT`

### Structure Chaining
Extends the structures::
  * [VkImageFormatProperties2](VkImageFormatProperties2.md)
  * `VkSubresourceLayout2`
  * [VkSurfaceFormat2KHR](VkSurfaceFormat2KHR.md)

## See Also

reflink:VK_EXT_image_compression_control, tlink:VkImageCompressionFixedRateFlagsEXT, tlink:VkImageCompressionFlagsEXT, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageCompressionPropertiesEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCompressionControlEXT](VkImageCompressionControlEXT.md), [VkImageFormatProperties2](VkImageFormatProperties2.md), [VkPhysicalDeviceImageFormatInfo2](VkPhysicalDeviceImageFormatInfo2.md), [VkStructureType](VkStructureType.md), [VkSurfaceFormat2KHR](VkSurfaceFormat2KHR.md), [vkGetImageSubresourceLayout2](vkGetImageSubresourceLayout2.md), [vkGetPhysicalDeviceImageFormatProperties2](vkGetPhysicalDeviceImageFormatProperties2.md).

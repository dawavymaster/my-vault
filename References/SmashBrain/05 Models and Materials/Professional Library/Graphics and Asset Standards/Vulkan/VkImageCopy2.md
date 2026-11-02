---
title: "VkImageCopy2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkImageCopy2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkImageCopy2 - Structure specifying an image copy operation

## C Specification

The `VkImageCopy2` structure is defined as:

```c
typedef struct VkImageCopy2 {
    VkStructureType             sType;
    const void*                 pNext;
    VkImageSubresourceLayers    srcSubresource;
    VkOffset3D                  srcOffset;
    VkImageSubresourceLayers    dstSubresource;
    VkOffset3D                  dstOffset;
    VkExtent3D                  extent;
} VkImageCopy2;
```

```c
typedef VkImageCopy2 VkImageCopy2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcSubresource` and `dstSubresource` are
    `VkImageSubresourceLayers` structures specifying the image
    subresources of the images used for the source and destination image
    data, respectively.
  * `srcOffset` and `dstOffset` select the initial `x`, `y`,
    and `z` offsets in texels of the sub-regions of the source and
    destination image data.
  * `extent` is the size in texels of the image to copy in `width`,
    `height` and `depth`.

## Description

### Valid Usage

  * 
If
    the `VK_KHR_sampler_ycbcr_conversion` extension is not enabled,
and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
the
    `aspectMask` member of `srcSubresource` and `dstSubresource`
    must match
  * 
If
    the `VK_KHR_maintenance1` extension is not enabled,
and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
the
    `layerCount` member of `srcSubresource` and `dstSubresource`
    must match
  * 
    `extent`.width must not be 0
  * 
    `extent`.height must not be 0
  * 
    `extent`.depth must not be 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_COPY_2`
*  `pNext` must be `NULL`
*  `srcSubresource` must be a valid `VkImageSubresourceLayers` structure
*  `dstSubresource` must be a valid `VkImageSubresourceLayers` structure

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, [VkCopyImageInfo2](VkCopyImageInfo2.md), [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), `VkExtent3D`, `VkImageSubresourceLayers`, `VkOffset3D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageCopy2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyImageInfo2](VkCopyImageInfo2.md), [VkCopyImageToImageInfo](VkCopyImageToImageInfo.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkStructureType](VkStructureType.md).

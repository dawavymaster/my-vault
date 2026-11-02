---
title: "VkImageBlit2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkImageBlit2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkImageBlit2 - Structure specifying an image blit operation

## C Specification

The `VkImageBlit2` structure is defined as:

```c
typedef struct VkImageBlit2 {
    VkStructureType             sType;
    const void*                 pNext;
    VkImageSubresourceLayers    srcSubresource;
    VkOffset3D                  srcOffsets[2];
    VkImageSubresourceLayers    dstSubresource;
    VkOffset3D                  dstOffsets[2];
} VkImageBlit2;
```

```c
typedef VkImageBlit2 VkImageBlit2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcSubresource` is the subresource to blit from.
  * `srcOffsets` is a pointer to an array of two `VkOffset3D`
    structures specifying the bounds of the source region within
    `srcSubresource`.
  * `dstSubresource` is the subresource to blit into.
  * `dstOffsets` is a pointer to an array of two `VkOffset3D`
    structures specifying the bounds of the destination region within
    `dstSubresource`.

## Description

For each element of the `pRegions` array, a blit operation is performed
for the specified source and destination regions.

### Valid Usage

  * 
    The `aspectMask` member of `srcSubresource` and
    `dstSubresource` must match
  * 
    If neither of the `layerCount` members of `srcSubresource` or
    `dstSubresource` are `VK_REMAINING_ARRAY_LAYERS`, the
    `layerCount` members of `srcSubresource` and
    `dstSubresource` must match
  * 
    If one of the `layerCount` members of `srcSubresource` or
    `dstSubresource` is `VK_REMAINING_ARRAY_LAYERS`, the other
    member must be either `VK_REMAINING_ARRAY_LAYERS` or equal to the
    `arrayLayers` member of the [VkImageCreateInfo](VkImageCreateInfo.md) used to create
    the image minus `baseArrayLayer`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_BLIT_2`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `srcSubresource` must be a valid `VkImageSubresourceLayers` structure
*  `dstSubresource` must be a valid `VkImageSubresourceLayers` structure

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, [VkBlitImageInfo2](VkBlitImageInfo2.md), `VkImageSubresourceLayers`, `VkOffset3D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageBlit2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBlitImageInfo2](VkBlitImageInfo2.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md).

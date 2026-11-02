---
title: "VkBufferImageCopy2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkBufferImageCopy2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBufferImageCopy2 - Structure specifying a buffer image copy operation

## C Specification

For both [vkCmdCopyBufferToImage2](vkCmdCopyBufferToImage2.md) and [vkCmdCopyImageToBuffer2](vkCmdCopyImageToBuffer2.md),
each element of `pRegions` is a structure defined as:

```c
typedef struct VkBufferImageCopy2 {
    VkStructureType             sType;
    const void*                 pNext;
    VkDeviceSize                bufferOffset;
    uint32_t                    bufferRowLength;
    uint32_t                    bufferImageHeight;
    VkImageSubresourceLayers    imageSubresource;
    VkOffset3D                  imageOffset;
    VkExtent3D                  imageExtent;
} VkBufferImageCopy2;
```

```c
typedef VkBufferImageCopy2 VkBufferImageCopy2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `bufferOffset` is the offset in bytes from the start of the buffer
    object where the image data is copied from or to.
  * `bufferRowLength` and `bufferImageHeight` specify in texels a
    subregion of a larger two- or three-dimensional image in buffer memory,
    and control the addressing calculations.
    If either of these values is zero, that aspect of the buffer memory is
    considered to be tightly packed according to the `imageExtent`.
  * `imageSubresource` is a `VkImageSubresourceLayers` used to
    specify the specific image subresources of the image used for the source
    or destination image data.
  * `imageOffset` selects the initial `x`, `y`, `z` offsets
    in texels of the sub-region of the source or destination image data.
  * `imageExtent` is the size in texels of the image to copy in
    `width`, `height` and `depth`.

## Description

This structure is functionally identical to [VkBufferImageCopy](VkBufferImageCopy.md), but
adds `sType` and `pNext` parameters, allowing it to be more easily
extended.

### Valid Usage

  * 
    `bufferRowLength` must be `0`, or greater than or equal to the
    `width` member of `imageExtent`
  * 
    `bufferImageHeight` must be `0`, or greater than or equal to the
    `height` member of `imageExtent`
  * 
    The `aspectMask` member of `imageSubresource` must only have a
    single bit set
  * 
    `imageExtent`.width must not be 0
  * 
    `imageExtent`.height must not be 0
  * 
    `imageExtent`.depth must not be 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_IMAGE_COPY_2`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `imageSubresource` must be a valid `VkImageSubresourceLayers` structure

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md), [VkCopyImageToBufferInfo2](VkCopyImageToBufferInfo2.md), `VkDeviceSize`, `VkExtent3D`, `VkImageSubresourceLayers`, `VkOffset3D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferImageCopy2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferImageCopy](VkBufferImageCopy.md), [VkCopyBufferToImageInfo2](VkCopyBufferToImageInfo2.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkCopyImageToBufferInfo2](VkCopyImageToBufferInfo2.md), [VkStructureType](VkStructureType.md), [vkCmdCopyBufferToImage2](vkCmdCopyBufferToImage2.md), [vkCmdCopyImageToBuffer2](vkCmdCopyImageToBuffer2.md).

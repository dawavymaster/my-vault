---
title: "VkBufferImageCopy"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkBufferImageCopy

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferImageCopy - Structure specifying a buffer image copy operation

## C Specification

For both [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md) and [vkCmdCopyImageToBuffer](vkCmdCopyImageToBuffer.md), each
element of `pRegions` is a structure defined as:

```c
typedef struct VkBufferImageCopy {
    VkDeviceSize                bufferOffset;
    uint32_t                    bufferRowLength;
    uint32_t                    bufferImageHeight;
    VkImageSubresourceLayers    imageSubresource;
    VkOffset3D                  imageOffset;
    VkExtent3D                  imageExtent;
} VkBufferImageCopy;
```

## Members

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
*  `imageSubresource` must be a valid `VkImageSubresourceLayers` structure

## See Also

reflink:VK_VERSION_1_0, `VkDeviceSize`, `VkExtent3D`, `VkImageSubresourceLayers`, `VkOffset3D`, [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md), [vkCmdCopyImageToBuffer](vkCmdCopyImageToBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferImageCopy).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdCopyBufferToImage](vkCmdCopyBufferToImage.md), [vkCmdCopyImageToBuffer](vkCmdCopyImageToBuffer.md).

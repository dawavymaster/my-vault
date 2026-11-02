---
title: "VkImageToMemoryCopy"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkImageToMemoryCopy

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkImageToMemoryCopy - Structure specifying an image to host memory copy operation

## C Specification

Each element of [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md)::`pRegions` is a structure
defined as:

```c
typedef struct VkImageToMemoryCopy {
    VkStructureType             sType;
    const void*                 pNext;
    void*                       pHostPointer;
    uint32_t                    memoryRowLength;
    uint32_t                    memoryImageHeight;
    VkImageSubresourceLayers    imageSubresource;
    VkOffset3D                  imageOffset;
    VkExtent3D                  imageExtent;
} VkImageToMemoryCopy;
```

```c
typedef VkImageToMemoryCopy VkImageToMemoryCopyEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pHostPointer` is the host memory address which is the destination
    of the copy.
  * `memoryRowLength` and `memoryImageHeight` specify in texels a
    subregion of a larger two- or three-dimensional image in host memory,
    and control the addressing calculations.
    If either of these values is zero, that aspect of the host memory is
    considered to be tightly packed according to the `imageExtent`.
  * `imageSubresource` is a `VkImageSubresourceLayers` used to
    specify the specific image subresources of the image used for the source
    or destination image data.
  * `imageOffset` selects the initial `x`, `y`, `z` offsets
    in texels of the sub-region of the source image data.
  * `imageExtent` is the size in texels of the image to copy in
    `width`, `height` and `depth`.

## Description

This structure is functionally similar to [VkBufferImageCopy2](VkBufferImageCopy2.md), except
it defines host memory as the target of copy instead of a buffer.
In particular, the same data packing rules and restrictions as that
structure apply here as well.

### Valid Usage
  * 
    `pHostPointer` must point to memory that is large enough to contain
    all memory locations that are accessed according to
    [Buffer and Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-addressing)

  * 
    `memoryRowLength` must be `0`, or greater than or equal to the
    `width` member of `imageExtent`
  * 
    `memoryImageHeight` must be `0`, or greater than or equal to the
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
*  `sType` must be `VK_STRUCTURE_TYPE_IMAGE_TO_MEMORY_COPY`
*  `pNext` must be `NULL`
*  `pHostPointer` must be a pointer value
*  `imageSubresource` must be a valid `VkImageSubresourceLayers` structure

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md), `VkExtent3D`, `VkImageSubresourceLayers`, `VkOffset3D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageToMemoryCopy).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferImageCopy2](VkBufferImageCopy2.md), [VkCopyImageToMemoryInfo](VkCopyImageToMemoryInfo.md), [VkStructureType](VkStructureType.md).

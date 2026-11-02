---
title: "VkCopyMemoryToImageIndirectCommandKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyMemoryToImageIndirectCommandKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkCopyMemoryToImageIndirectCommandKHR - Structure specifying indirect memory region to image copy operation

## C Specification

The structure describing source and destination memory regions,
`VkCopyMemoryToImageIndirectCommandKHR` is defined as:

```c
typedef struct VkCopyMemoryToImageIndirectCommandKHR {
    VkDeviceAddress             srcAddress;
    uint32_t                    bufferRowLength;
    uint32_t                    bufferImageHeight;
    VkImageSubresourceLayers    imageSubresource;
    VkOffset3D                  imageOffset;
    VkExtent3D                  imageExtent;
} VkCopyMemoryToImageIndirectCommandKHR;
```

```c
typedef VkCopyMemoryToImageIndirectCommandKHR VkCopyMemoryToImageIndirectCommandNV;

```

## Members

  * `srcAddress` is the starting address of the source device memory to
    copy from.
  * `bufferRowLength` and `bufferImageHeight` specify in texels a
    subregion of a larger two- or three-dimensional image in buffer memory,
    and control the addressing calculations.
    If either of these values is zero, that aspect of the buffer memory is
    considered to be tightly packed according to the `imageExtent`.
  * `imageSubresource` is a `VkImageSubresourceLayers` structure
    used to specify the specific image subresources of the image used for
    the destination image data, which must match the value specified in the
    corresponding index of the
    `pCopyMemoryToImageIndirectInfo`->pImageSubresources array of
    [vkCmdCopyMemoryToImageIndirectKHR](vkCmdCopyMemoryToImageIndirectKHR.md) during command recording.
  * `imageOffset` selects the initial `x`, `y`, `z` offsets
    in texels of the sub-region of the destination image data.
  * `imageExtent` is the size in texels of the destination image in
    `width`, `height` and `depth`.

## Description

### Valid Usage

  * 
    The `srcAddress` must be 4 byte aligned
  * 
    If `dstImage` does not have either a depth/stencil format
    or a multi-planar format,
    `srcAddress` must be a multiple of the
    texel block size
  * 
    If `dstImage` has a
    multi-planar format,
    `srcAddress` must be a multiple of the element size of the
    compatible format for the format and the `aspectMask` of the
    `imageSubresource` as defined in `formats-compatible-planes`
  * 
    `bufferRowLength` must be `0`, or greater than or equal to the
    `width` member of `imageExtent`
  * 
    `bufferImageHeight` must be `0`, or greater than or equal to the
    `height` member of `imageExtent`
  * 
    `imageOffset` must specify a valid offset in the destination image
  * 
    `imageExtent` must specify a valid region in the destination image
    and can be `0`
  * 
    The memory allocation backing `srcAddress` must be large enough to
    contain all locations that are accessed according to
    Buffer and Image Addressing
  * 
    The `imageOffset` and `imageExtent` region must respect the
    image transfer granularity requirements of `commandBuffer`'s command
    pool's queue family, as described in [VkQueueFamilyProperties](VkQueueFamilyProperties.md)
  * 
    For each destination region, `imageOffset`.x and
    $(`imageExtent`.width {plus} `imageOffset`.x)$ must both be
    greater than or equal to `0` and less than or equal to the width of the
    specified subresource
  * 
    For each destination region, `imageOffset`.y and
    $(`imageExtent`.height {plus} `imageOffset`.y)$ must both
    be greater than or equal to `0` and less than or equal to the height of
    the specified subresource
  * 
    The members of `imageSubresource` must be identical to the members
    of the `VkImageSubresourceLayers` structure specified in the
    corresponding index of the
    `pCopyMemoryToImageIndirectInfo`->pImageSubresources array of
    [vkCmdCopyMemoryToImageIndirectKHR](vkCmdCopyMemoryToImageIndirectKHR.md) during command recording
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D`, `imageOffset`.y
    must be `0` and `imageExtent`.height must be `1`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, `imageOffset`.z must be `0` and
    `imageExtent`.depth must be `1`
  * 
    `srcAddress` must be a device address allocated to the application
    from a buffer created with the `VK_BUFFER_USAGE_TRANSFER_SRC_BIT`
    usage flag set

### Valid Usage (Implicit)
*  `srcAddress` must be a valid `VkDeviceAddress` value
*  `imageSubresource` must be a valid `VkImageSubresourceLayers` structure

## See Also

reflink:VK_KHR_copy_memory_indirect, reflink:VK_NV_copy_memory_indirect, `VkDeviceAddress`, `VkExtent3D`, `VkImageSubresourceLayers`, `VkOffset3D`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyMemoryToImageIndirectCommandKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkQueueFamilyProperties](VkQueueFamilyProperties.md), [vkCmdCopyMemoryToImageIndirectKHR](vkCmdCopyMemoryToImageIndirectKHR.md).

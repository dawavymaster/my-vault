---
title: "VkCopyMemoryToImageIndirectInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyMemoryToImageIndirectInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyMemoryToImageIndirectInfoKHR - Parameters describing indirect image copy parameters

## C Specification

The `VkCopyMemoryToImageIndirectInfoKHR` structure is defined as:

```c
typedef struct VkCopyMemoryToImageIndirectInfoKHR {
    VkStructureType                    sType;
    const void*                        pNext;
    VkAddressCopyFlagsKHR              srcCopyFlags;
    uint32_t                           copyCount;
    VkStridedDeviceAddressRangeKHR     copyAddressRange;
    VkImage                            dstImage;
    VkImageLayout                      dstImageLayout;
    const VkImageSubresourceLayers*    pImageSubresources;
} VkCopyMemoryToImageIndirectInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcCopyFlags` is a tlink:VkAddressCopyFlagsKHR value defining the
    copy flags for the source address range.
  * `copyCount` is the number of copies to execute, and can be zero.
  * `copyAddressRange` is a memory region specifying the copy
    parameters.
    It is laid out as an array of
    [VkCopyMemoryToImageIndirectCommandKHR](VkCopyMemoryToImageIndirectCommandKHR.md) structures.
  * `dstImage` is the destination image.
  * `dstImageLayout` is the layout of the destination image subresources
    for the copy.
  * `pImageSubresources` is a pointer to an array of `copyCount`
    `VkImageSubresourceLayers` structures, specifying the image
    subresources of the destination image data for the copy operation.

## Description

### Valid Usage
  * 
    If `srcCopyFlags` contains `VK_ADDRESS_COPY_SPARSE_BIT_KHR`, the
    source memory regions accessed must be [bound to
    memory](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory)
  * 
    `copyCount` must be less than or equal to
    $`copyAddressRange`.size / `copyAddressRange`.stride$
  * 
    `copyAddressRange`.address must be 4 byte aligned
  * 
    `copyAddressRange`.stride must be a multiple of `4` and must be
    greater than or equal to
    sizeof([VkCopyMemoryToImageIndirectCommandKHR](VkCopyMemoryToImageIndirectCommandKHR.md))
  * 
    The format features of `dstImage` must contain
    `VK_FORMAT_FEATURE_2_COPY_IMAGE_INDIRECT_DST_BIT_KHR`
  * 
    `copyAddressRange` must be a device address range allocated to the
    application from a buffer created with the
    `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage flag set

  * 
    `dstImage` must not be a protected image
  * 
    The `aspectMask` member for every subresource in
    `pImageSubresources` must only have a single bit set
  * 
    The `aspectMask` member for every subresource in
    `pImageSubresources` must specify an aspect present in
    `dstImage`
  * 
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If `dstImage` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object

  * 
    `dstImage` must have a sample count equal to
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    `dstImageLayout` must specify the layout of the image subresources
    of `dstImage` at the time this command is executed on a
    `VkDevice`
  * 
    `dstImageLayout` must be
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL`,
    `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`,
    or `VK_IMAGE_LAYOUT_GENERAL`
  * 
    The specified `mipLevel` of each region in `pImageSubresources`
    must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    If `dstImage` is not of type `VK_IMAGE_TYPE_3D`, and the
    specified `layerCount` of each region in `pImageSubresources` is
    not `VK_REMAINING_ARRAY_LAYERS`, the specified `baseArrayLayer`
    {plus} `layerCount` of each region in `pImageSubresources` must
    be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, and the specified
    `layerCount` of each region in `pImageSubresources` is not
    `VK_REMAINING_ARRAY_LAYERS`, for each destination region,
    $(`imageSubresource`.baseArrayLayer {plus}
    `imageSubresource`.layerCount)$ must be less than or equal to the
    depth of the specified subresource
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, and the specified
    `layerCount` of each region in `pImageSubresources` is not
    `VK_REMAINING_ARRAY_LAYERS`, for each destination region, if
    $(`imageSubresource`.baseArrayLayer {plus}
    `imageSubresource`.layerCount)$ does not equal the depth of the
    specified subresource, `imageSubresource`.layerCount must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, for each
    destination region, `imageSubresource`.baseArrayLayer must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, for each
    destination region, `imageSubresource`.baseArrayLayer must be less
    than or equal to the depth of the specified subresource
  * 
    `dstImage` must not have been created with `flags` containing
    `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT`, for each region, the `aspectMask`
    member of `pImageSubresources` must not be
    `VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    The format features of `dstImage` must contain
    `VK_FORMAT_FEATURE_TRANSFER_DST_BIT`
  * 
    Each memory location accessed by this command must not be accessed by
    both a source region and a destination region, and must not be accessed
    by more than one destination region, as specified in `copyAddressRange`
    and accessed according to Buffer and     Image Addressing

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_MEMORY_TO_IMAGE_INDIRECT_INFO_KHR`
*  `pNext` must be `NULL`
*  If `srcCopyFlags` is not `0`, `srcCopyFlags` must be a valid combination of `VkAddressCopyFlagBitsKHR` values
*  `dstImage` must be a valid `VkImage` handle
*  `dstImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pImageSubresources` must be a valid pointer to an array of `copyCount` valid `VkImageSubresourceLayers` structures
*  `copyCount` must be greater than `0`

## See Also

reflink:VK_KHR_copy_memory_indirect, tlink:VkAddressCopyFlagsKHR, `VkImage`, [VkImageLayout](VkImageLayout.md), `VkImageSubresourceLayers`, `VkStridedDeviceAddressRangeKHR`, [VkStructureType](VkStructureType.md), [vkCmdCopyMemoryToImageIndirectKHR](vkCmdCopyMemoryToImageIndirectKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyMemoryToImageIndirectInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyMemoryToImageIndirectCommandKHR](VkCopyMemoryToImageIndirectCommandKHR.md), [VkFormat](VkFormat.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md), [vkCmdCopyMemoryToImageIndirectKHR](vkCmdCopyMemoryToImageIndirectKHR.md).

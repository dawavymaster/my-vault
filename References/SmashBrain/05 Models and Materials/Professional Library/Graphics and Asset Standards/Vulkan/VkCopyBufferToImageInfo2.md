---
title: "VkCopyBufferToImageInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyBufferToImageInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkCopyBufferToImageInfo2 - Structure specifying parameters of a buffer to image copy command

## C Specification

The `VkCopyBufferToImageInfo2` structure is defined as:

```c
typedef struct VkCopyBufferToImageInfo2 {
    VkStructureType              sType;
    const void*                  pNext;
    VkBuffer                     srcBuffer;
    VkImage                      dstImage;
    VkImageLayout                dstImageLayout;
    uint32_t                     regionCount;
    const VkBufferImageCopy2*    pRegions;
} VkCopyBufferToImageInfo2;
```

```c
typedef VkCopyBufferToImageInfo2 VkCopyBufferToImageInfo2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcBuffer` is the source buffer.
  * `dstImage` is the destination image.
  * `dstImageLayout` is the layout of the destination image subresources
    for the copy.
  * `regionCount` is the number of regions to copy.
  * `pRegions` is a pointer to an array of [VkBufferImageCopy2](VkBufferImageCopy2.md)
    structures specifying the regions to copy.

## Description

### Valid Usage
  * 
    The image region specified by each element of `pRegions`
    that does not contain [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its
    `pNext` chain
    must be contained within the specified `imageSubresource` of
    `dstImage`
  * 
    If the image region specified by each element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, the
    [rotated destination
    region](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-rotation-addressing) must be contained within `dstImage`
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `dstImage` must have a 1x1x1 [texel
    block extent](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes)
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `dstImage` must be of type `VK_IMAGE_TYPE_2D`
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `dstImage` must not have a [multi-planar
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar)

  * 
    `srcBuffer` must be large enough to contain all buffer locations
    that are accessed according to Buffer     and Image Addressing, for each element of `pRegions`
  * 
    Each memory location accessed by this command must not be accessed by
    both a source region and a destination region, as specified in
    `pRegions` and accessed according to
    Buffer and Image Addressing
  * 
    Each memory location accessed by this command must not be accessed by
    more than one destination region, as specified by `pRegions` and
    accessed according to Buffer and     Image Addressing
  * 
    `srcBuffer` must have been created with the
    `VK_BUFFER_USAGE_TRANSFER_SRC_BIT` usage flag set
  * 
    The format features of
    `dstImage` must contain `VK_FORMAT_FEATURE_TRANSFER_DST_BIT`
  * 
    If `srcBuffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    `dstImageLayout` must specify the layout of the image subresources
    of `dstImage` specified in `pRegions` at the time this command
    is executed on a `VkDevice`
  * 
    `dstImageLayout` must be
    `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`,
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    If `VK_EXT_depth_range_unrestricted` is not enabled, for
    each element of `pRegions` whose `imageSubresource` contains a
    depth aspect, the data in `srcBuffer` must be in the range
    $[0,1]$

  * 
    If `dstImage` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    The `imageSubresource`.mipLevel member of each element of
    `pRegions` must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    If pname:{imageSubresource}.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`imageSubresource`.baseArrayLayer {plus}
    pname:{imageSubresource}.layerCount$ of each element of `pRegions`
    must be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    `dstImage` must not have been created with `flags`
    containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`

  * 
    `dstImage` must have a sample count equal to
    `VK_SAMPLE_COUNT_1_BIT`

  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `imageOffset`.y must be `0` and
    `imageExtent`.height must be `1`
  * 
    For each element of `pRegions`, `imageOffset`.z and
    $(`imageExtent`.depth {plus} `imageOffset`.z)$ must
    both be greater than or equal to `0` and less than or equal to the depth
    of the specified `imageSubresource` of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `imageOffset`.z must be `0` and `imageExtent`.depth must
    be `1`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`,
    `imageOffset`.x must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, and `imageOffset`.x
    does not equal the width of the subresource specified by
    `imageSubresource`, `imageOffset`.x must be a multiple of
    the texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `imageOffset`.y must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, and `imageOffset`.y
    does not equal the height of the subresource specified by
    `imageSubresource`, `imageOffset`.y must be a multiple of
    the texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `imageOffset`.z must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `imageOffset`.x and `extent`.width does not equal
    the width of the subresource specified by `imageSubresource`,
    `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the difference of
    `imageOffset`.x and `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `imageOffset`.x and `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the sum of
    `imageOffset`.x and `extent`.height does not equal the width
    of the subresource specified by `imageSubresource`,
    `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `imageOffset`.y and `extent`.height does not equal
    the height of the subresource specified by `imageSubresource`,
    `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the sum of
    `imageOffset`.y and `extent`.width does not equal the height
    of the subresource specified by `imageSubresource`,
    `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `imageOffset`.y and `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the difference of
    `imageOffset`.y and `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if the sum of `imageOffset`.z
    and `extent`.depth does not equal the depth of the subresource
    specified by `srcSubresource`, `extent`.depth must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `imageSubresource`.aspectMask
    must specify aspects present in `dstImage`
  * 
    If `dstImage` has a multi-planar     format, then for each element of `pRegions`,
    `imageSubresource`.aspectMask must be a single valid
    multi-planar aspect mask bit
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, for each
    element of `pRegions`, `imageSubresource`.baseArrayLayer must
    be `0` and `imageSubresource`.layerCount must be `1`

  * 
    For each element of `pRegions`, `bufferRowLength` must be a
    multiple of the texel block extent     width of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `bufferImageHeight` must be a
    multiple of the texel block extent     height of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `bufferRowLength` divided by
    the texel block extent width and then
    multiplied by the texel block size of `dstImage` must be less
    than or equal to $2^31^-1$

  * 
    If `dstImage` does not have either a depth/stencil format
    or a multi-planar format,
    then for each element of `pRegions`, `bufferOffset` must be a
    multiple of the texel block size
  * 
    If `dstImage` has a multi-planar     format, then for each element of `pRegions`, `bufferOffset`
    must be a multiple of the element size of the compatible format for the
    format and the `aspectMask` of the `imageSubresource` as defined
    in `formats-compatible-planes`
  * 
    If `dstImage` has a depth/stencil format, the `bufferOffset`
    member of any element of `pRegions` must be a multiple of `4`
  * 
    For each element of `pRegions` not containing
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain,
    `imageOffset`.x and $(`imageExtent`.width {plus}
    `imageOffset`.x)$ must both be greater than or equal to `0` and
    less than or equal to the width of the specified `imageSubresource`
    of `dstImage`
  * 
    For each element of `pRegions` not containing
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain,
    `imageOffset`.y and $(`imageExtent`.height {plus}
    `imageOffset`.y)$ must both be greater than or equal to `0` and
    less than or equal to the height of the specified `imageSubresource`
    of `dstImage`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_BUFFER_TO_IMAGE_INFO_2`
*  `pNext` must be `NULL`
*  `srcBuffer` must be a valid `VkBuffer` handle
*  `dstImage` must be a valid `VkImage` handle
*  `dstImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkBufferImageCopy2](VkBufferImageCopy2.md) structures
*  `regionCount` must be greater than `0`
*  Both of `dstImage`, and `srcBuffer` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, `VkBuffer`, [VkBufferImageCopy2](VkBufferImageCopy2.md), `VkImage`, [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md), [vkCmdCopyBufferToImage2](vkCmdCopyBufferToImage2.md), [vkCmdCopyBufferToImage2](vkCmdCopyBufferToImage2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyBufferToImageInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferImageCopy2](VkBufferImageCopy2.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkFormat](VkFormat.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md), [vkCmdCopyBufferToImage2](vkCmdCopyBufferToImage2.md).

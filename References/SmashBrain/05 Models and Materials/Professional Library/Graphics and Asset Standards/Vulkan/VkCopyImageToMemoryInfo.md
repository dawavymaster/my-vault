---
title: "VkCopyImageToMemoryInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyImageToMemoryInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkCopyImageToMemoryInfo - Structure specifying parameters of an image to host memory copy command

## C Specification

The `VkCopyImageToMemoryInfo` structure is defined as:

```c
typedef struct VkCopyImageToMemoryInfo {
    VkStructureType               sType;
    const void*                   pNext;
    VkHostImageCopyFlags          flags;
    VkImage                       srcImage;
    VkImageLayout                 srcImageLayout;
    uint32_t                      regionCount;
    const VkImageToMemoryCopy*    pRegions;
} VkCopyImageToMemoryInfo;
```

```c
typedef VkCopyImageToMemoryInfo VkCopyImageToMemoryInfoEXT;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkHostImageCopyFlagBits](VkHostImageCopyFlagBits.md) values
    describing additional copy parameters.
  * `srcImage` is the source image.
  * `srcImageLayout` is the layout of the source image subresources for
    the copy.
  * `regionCount` is the number of regions to copy.
  * `pRegions` is a pointer to an array of [VkImageToMemoryCopy](VkImageToMemoryCopy.md)
    structures specifying the regions to copy.

## Description

[vkCopyImageToMemory](vkCopyImageToMemory.md) does not check whether the device memory
associated with `srcImage` is currently in use before performing the
copy.
The application must guarantee that any previously submitted command that
writes to the copy regions has completed before the host performs the copy.

Copy regions for the image must be aligned to a multiple of the texel block
extent in each dimension, except at the edges of the image, where region
extents must match the edge of the image.

### Valid Usage

  * 
    If `srcImage` is sparse then all memory ranges accessed by the
    copy command must be bound as described in
    Binding Resource Memory
  * 
    If the stencil aspect of `srcImage` is accessed, and
    `srcImage` was not created with
    separate stencil usage,
    `srcImage` must have been created with the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag set
  * 
    If the stencil aspect of `srcImage` is accessed, and
    `srcImage` was created with
    separate stencil usage,
    `srcImage` must have been created with the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag set
  * 
    If non-stencil aspects of `srcImage` are accessed,
    `srcImage` must have been created with the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag set
  * 
    If `flags` contains `VK_HOST_IMAGE_COPY_MEMCPY_BIT`, the
    `x`, `y`, and `z` members of the `imageOffset` member
    of each element of `pRegions` must be `0`
  * 
    If `flags` contains `VK_HOST_IMAGE_COPY_MEMCPY_BIT`, the
    `imageExtent` member of each element of `pRegions` must equal
    the extents of `srcImage` identified by `imageSubresource`

  * 
    If `srcImage` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    The `imageSubresource`.mipLevel member of each element of
    `pRegions` must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `srcImage` was created
  * 
    If pname:{imageSubresource}.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`imageSubresource`.baseArrayLayer {plus}
    pname:{imageSubresource}.layerCount$ of each element of `pRegions`
    must be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `srcImage` was created
  * 
    `srcImage` must not have been created with `flags`
    containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`

  * 
    For each element of `pRegions`, `imageOffset`.x and
    $(`imageExtent`.width {plus} `imageOffset`.x)$ must
    both be greater than or equal to `0` and less than or equal to the width
    of the specified `imageSubresource` of `srcImage`
  * 
    For each element of `pRegions`, `imageOffset`.y and
    $(`imageExtent`.height {plus} `imageOffset`.y)$ must
    both be greater than or equal to `0` and less than or equal to the
    height of the specified `imageSubresource` of `srcImage`

  * 
    `srcImage` must have a sample count equal to
    `VK_SAMPLE_COUNT_1_BIT`

  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `imageOffset`.y must be `0` and
    `imageExtent`.height must be `1`
  * 
    For each element of `pRegions`, `imageOffset`.z and
    $(`imageExtent`.depth {plus} `imageOffset`.z)$ must
    both be greater than or equal to `0` and less than or equal to the depth
    of the specified `imageSubresource` of `srcImage`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D` or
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
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, and `imageOffset`.x
    does not equal the width of the subresource specified by
    `imageSubresource`, `imageOffset`.x must be a multiple of
    the texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `imageOffset`.y must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, and `imageOffset`.y
    does not equal the height of the subresource specified by
    `imageSubresource`, `imageOffset`.y must be a multiple of
    the texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `imageOffset`.z must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `imageOffset`.x and `extent`.width does not equal
    the width of the subresource specified by `imageSubresource`,
    `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the difference of
    `imageOffset`.x and `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `imageOffset`.x and `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the sum of
    `imageOffset`.x and `extent`.height does not equal the width
    of the subresource specified by `imageSubresource`,
    `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `imageOffset`.y and `extent`.height does not equal
    the height of the subresource specified by `imageSubresource`,
    `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the sum of
    `imageOffset`.y and `extent`.width does not equal the height
    of the subresource specified by `imageSubresource`,
    `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `imageOffset`.y and `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the difference of
    `imageOffset`.y and `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if the sum of `imageOffset`.z
    and `extent`.depth does not equal the depth of the subresource
    specified by `srcSubresource`, `extent`.depth must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `imageSubresource`.aspectMask
    must specify aspects present in `srcImage`
  * 
    If `srcImage` has a multi-planar     format, then for each element of `pRegions`,
    `imageSubresource`.aspectMask must be a single valid
    multi-planar aspect mask bit
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_3D`, for each
    element of `pRegions`, `imageSubresource`.baseArrayLayer must
    be `0` and `imageSubresource`.layerCount must be `1`

  * 
    For each element of `pRegions`, `memoryRowLength` must be a
    multiple of the texel block extent     width of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `memoryImageHeight` must be a
    multiple of the texel block extent     height of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `memoryRowLength` divided by
    the texel block extent width and then
    multiplied by the texel block size of `srcImage` must be less
    than or equal to $2^31^-1$
  * 
    Each memory location accessed by this command must not be accessed in
    both a source region and a destination region, as specified in
    `pRegions` and accessed according to
    [Buffer and Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-addressing)
  * 
    Each memory location accessed by this command must not be accessed in
    more than one destination region, as specified by `pRegions` and
    accessed according to [Buffer and
    Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-addressing)
  * 
    `srcImageLayout` must specify the current layout of the image
    subresources of `srcImage` specified in `pRegions`
  * 
    `srcImageLayout` must be one of the image layouts returned in
    [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md)::`pCopySrcLayouts`
  * 
    If `flags` includes `VK_HOST_IMAGE_COPY_MEMCPY_BIT`, for each
    region in `pRegions`, `memoryRowLength` and
    `memoryImageHeight` must both be 0

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_IMAGE_TO_MEMORY_INFO`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkHostImageCopyFlagBits](VkHostImageCopyFlagBits.md) values
*  `srcImage` must be a valid `VkImage` handle
*  `srcImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkImageToMemoryCopy](VkImageToMemoryCopy.md) structures
*  `regionCount` must be greater than `0`

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, tlink:VkHostImageCopyFlags, `VkImage`, [VkImageLayout](VkImageLayout.md), [VkImageToMemoryCopy](VkImageToMemoryCopy.md), [VkStructureType](VkStructureType.md), [vkCopyImageToMemory](vkCopyImageToMemory.md), [vkCopyImageToMemory](vkCopyImageToMemory.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyImageToMemoryInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkFormat](VkFormat.md), [VkHostImageCopyFlagBits](VkHostImageCopyFlagBits.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkImageToMemoryCopy](VkImageToMemoryCopy.md), [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md), [VkStructureType](VkStructureType.md), [vkCopyImageToMemory](vkCopyImageToMemory.md).

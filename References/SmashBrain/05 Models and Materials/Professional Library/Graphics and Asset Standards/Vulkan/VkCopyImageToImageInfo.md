---
title: "VkCopyImageToImageInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyImageToImageInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkCopyImageToImageInfo - Structure specifying parameters of an image to image host copy command

## C Specification

The `VkCopyImageToImageInfo` structure is defined as:

```c
typedef struct VkCopyImageToImageInfo {
    VkStructureType         sType;
    const void*             pNext;
    VkHostImageCopyFlags    flags;
    VkImage                 srcImage;
    VkImageLayout           srcImageLayout;
    VkImage                 dstImage;
    VkImageLayout           dstImageLayout;
    uint32_t                regionCount;
    const VkImageCopy2*     pRegions;
} VkCopyImageToImageInfo;
```

```c
typedef VkCopyImageToImageInfo VkCopyImageToImageInfoEXT;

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
  * `dstImage` is the destination image.
  * `dstImageLayout` is the layout of the destination image subresources
    for the copy.
  * `regionCount` is the number of regions to copy.
  * `pRegions` is a pointer to an array of [VkImageCopy2](VkImageCopy2.md) structures
    specifying the regions to copy.

## Description

[vkCopyImageToImage](vkCopyImageToImage.md) does not check whether the device memory associated
with `srcImage` or `dstImage` is currently in use before performing
the copy.
The application must guarantee that any previously submitted command that
writes to the copy regions has completed before the host performs the copy.

### Valid Usage
  * 
    `srcImage` and `dstImage` must have been created with identical
    image creation parameters
  * 
    Each memory location accessed by this command must not be accessed by
    both a source region and a destination region, as specified by
    `pRegions` and accessed according to [Copy
    Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-images-addressing)
  * 
    Each memory location accessed by this command must not be accessed by
    more than one destination region, as specified by `pRegions` and
    accessed according to [Copy Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-images-addressing)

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
    `x`, `y`, and `z` members of the `srcOffset` member
    of each element of `pRegions` must be `0`
  * 
    If `flags` contains `VK_HOST_IMAGE_COPY_MEMCPY_BIT`, the
    `extent` member of each element of `pRegions` must equal
    the extents of `srcImage` identified by `srcSubresource`

  * 
    If `srcImage` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    The `srcSubresource`.mipLevel member of each element of
    `pRegions` must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `srcImage` was created
  * 
    If pname:{imageSubresource}.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`srcSubresource`.baseArrayLayer {plus}
    pname:{imageSubresource}.layerCount$ of each element of `pRegions`
    must be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `srcImage` was created
  * 
    `srcImage` must not have been created with `flags`
    containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`

  * 
    For each element of `pRegions`, `srcOffset`.x and
    $(`extent`.width {plus} `srcOffset`.x)$ must
    both be greater than or equal to `0` and less than or equal to the width
    of the specified `srcSubresource` of `srcImage`
  * 
    For each element of `pRegions`, `srcOffset`.y and
    $(`extent`.height {plus} `srcOffset`.y)$ must
    both be greater than or equal to `0` and less than or equal to the
    height of the specified `srcSubresource` of `srcImage`

  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `srcOffset`.y must be `0` and
    `extent`.height must be `1`
  * 
    For each element of `pRegions`, `srcOffset`.z and
    $(`extent`.depth {plus} `srcOffset`.z)$ must
    both be greater than or equal to `0` and less than or equal to the depth
    of the specified `srcSubresource` of `srcImage`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `srcOffset`.z must be `0` and `extent`.depth must
    be `1`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`,
    `srcOffset`.x must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, and `srcOffset`.x
    does not equal the width of the subresource specified by
    `srcSubresource`, `srcOffset`.x must be a multiple of
    the texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `srcOffset`.y must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, and `srcOffset`.y
    does not equal the height of the subresource specified by
    `srcSubresource`, `srcOffset`.y must be a multiple of
    the texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `srcOffset`.z must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `srcOffset`.x and `extent`.width does not equal
    the width of the subresource specified by `srcSubresource`,
    `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the difference of
    `srcOffset`.x and `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `srcOffset`.x and `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the sum of
    `srcOffset`.x and `extent`.height does not equal the width
    of the subresource specified by `srcSubresource`,
    `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `srcOffset`.y and `extent`.height does not equal
    the height of the subresource specified by `srcSubresource`,
    `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the sum of
    `srcOffset`.y and `extent`.width does not equal the height
    of the subresource specified by `srcSubresource`,
    `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `srcOffset`.y and `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the difference of
    `srcOffset`.y and `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if the sum of `srcOffset`.z
    and `extent`.depth does not equal the depth of the subresource
    specified by `srcSubresource`, `extent`.depth must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `srcSubresource`.aspectMask
    must specify aspects present in `srcImage`
  * 
    If `srcImage` has a multi-planar     format, then for each element of `pRegions`,
    `srcSubresource`.aspectMask must be a single valid
    multi-planar aspect mask bit
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_3D`, for each
    element of `pRegions`, `srcSubresource`.baseArrayLayer must
    be `0` and `srcSubresource`.layerCount must be `1`

  * 
    If `dstImage` is sparse then all memory ranges accessed by the
    copy command must be bound as described in
    Binding Resource Memory
  * 
    If the stencil aspect of `dstImage` is accessed, and
    `dstImage` was not created with
    separate stencil usage,
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag set
  * 
    If the stencil aspect of `dstImage` is accessed, and
    `dstImage` was created with
    separate stencil usage,
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag set
  * 
    If non-stencil aspects of `dstImage` are accessed,
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_HOST_TRANSFER_BIT` usage flag set
  * 
    If `flags` contains `VK_HOST_IMAGE_COPY_MEMCPY_BIT`, the
    `x`, `y`, and `z` members of the `dstOffset` member
    of each element of `pRegions` must be `0`
  * 
    If `flags` contains `VK_HOST_IMAGE_COPY_MEMCPY_BIT`, the
    `extent` member of each element of `pRegions` must equal
    the extents of `dstImage` identified by `dstSubresource`

  * 
    If `dstImage` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    The `dstSubresource`.mipLevel member of each element of
    `pRegions` must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    If pname:{imageSubresource}.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`dstSubresource`.baseArrayLayer {plus}
    pname:{imageSubresource}.layerCount$ of each element of `pRegions`
    must be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    `dstImage` must not have been created with `flags`
    containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`

  * 
    For each element of `pRegions`, `dstOffset`.x and
    $(`extent`.width {plus} `dstOffset`.x)$ must
    both be greater than or equal to `0` and less than or equal to the width
    of the specified `dstSubresource` of `dstImage`
  * 
    For each element of `pRegions`, `dstOffset`.y and
    $(`extent`.height {plus} `dstOffset`.y)$ must
    both be greater than or equal to `0` and less than or equal to the
    height of the specified `dstSubresource` of `dstImage`

  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `dstOffset`.y must be `0` and
    `extent`.height must be `1`
  * 
    For each element of `pRegions`, `dstOffset`.z and
    $(`extent`.depth {plus} `dstOffset`.z)$ must
    both be greater than or equal to `0` and less than or equal to the depth
    of the specified `dstSubresource` of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `dstOffset`.z must be `0` and `extent`.depth must
    be `1`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`,
    `dstOffset`.x must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, and `dstOffset`.x
    does not equal the width of the subresource specified by
    `dstSubresource`, `dstOffset`.x must be a multiple of
    the texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `dstOffset`.y must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, and `dstOffset`.y
    does not equal the height of the subresource specified by
    `dstSubresource`, `dstOffset`.y must be a multiple of
    the texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `dstOffset`.z must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `dstOffset`.x and `extent`.width does not equal
    the width of the subresource specified by `dstSubresource`,
    `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the difference of
    `dstOffset`.x and `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `dstOffset`.x and `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the sum of
    `dstOffset`.x and `extent`.height does not equal the width
    of the subresource specified by `dstSubresource`,
    `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `dstOffset`.y and `extent`.height does not equal
    the height of the subresource specified by `dstSubresource`,
    `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the sum of
    `dstOffset`.y and `extent`.width does not equal the height
    of the subresource specified by `dstSubresource`,
    `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `dstOffset`.y and `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the difference of
    `dstOffset`.y and `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if the sum of `dstOffset`.z
    and `extent`.depth does not equal the depth of the subresource
    specified by `srcSubresource`, `extent`.depth must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `dstSubresource`.aspectMask
    must specify aspects present in `dstImage`
  * 
    If `dstImage` has a multi-planar     format, then for each element of `pRegions`,
    `dstSubresource`.aspectMask must be a single valid
    multi-planar aspect mask bit
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, for each
    element of `pRegions`, `dstSubresource`.baseArrayLayer must
    be `0` and `dstSubresource`.layerCount must be `1`
  * 
    `srcImageLayout` must specify the current layout of the image
    subresources of `srcImage` specified in `pRegions`
  * 
    `dstImageLayout` must specify the current layout of the image
    subresources of `dstImage` specified in `pRegions`
  * 
    `srcImageLayout` must be one of the image layouts returned in
    [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md)::`pCopySrcLayouts`
  * 
    `dstImageLayout` must be one of the image layouts returned in
    [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md)::`pCopyDstLayouts`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_IMAGE_TO_IMAGE_INFO`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkHostImageCopyFlagBits](VkHostImageCopyFlagBits.md) values
*  `srcImage` must be a valid `VkImage` handle
*  `srcImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `dstImage` must be a valid `VkImage` handle
*  `dstImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkImageCopy2](VkImageCopy2.md) structures
*  `regionCount` must be greater than `0`
*  Both of `dstImage`, and `srcImage` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_VERSION_1_4, tlink:VkHostImageCopyFlags, `VkImage`, [VkImageCopy2](VkImageCopy2.md), [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md), [vkCopyImageToImage](vkCopyImageToImage.md), [vkCopyImageToImage](vkCopyImageToImage.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyImageToImageInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkFormat](VkFormat.md), [VkHostImageCopyFlagBits](VkHostImageCopyFlagBits.md), [VkImageCopy2](VkImageCopy2.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkPhysicalDeviceHostImageCopyProperties](VkPhysicalDeviceHostImageCopyProperties.md), [VkStructureType](VkStructureType.md), [vkCopyImageToImage](vkCopyImageToImage.md).

---
title: "VkCopyDeviceMemoryImageInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyDeviceMemoryImageInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyDeviceMemoryImageInfoKHR - Structure specifying copy operations between an image and memory ranges

## C Specification

The `VkCopyDeviceMemoryImageInfoKHR` structure is defined as:

```c
typedef struct VkCopyDeviceMemoryImageInfoKHR {
    VkStructureType                      sType;
    const void*                          pNext;
    VkImage                              image;
    uint32_t                             regionCount;
    const VkDeviceMemoryImageCopyKHR*    pRegions;
} VkCopyDeviceMemoryImageInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `image` is the base image accessed by the copy command.
  * `regionCount` is the number of copies to be performed.
  * `pRegions` is a pointer to an array of
    [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md) structures describing individual copy
    operations between an image and a memory range.

## Description

### Valid Usage
  * 
    Each memory location accessed by this command must not be accessed by
    both a source region and a destination region, as specified in
    `pRegions` and accessed according to
    [Buffer and Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-addressing)
  * 
    Each memory location accessed by this command must not be accessed by
    more than one destination region, as specified by `pRegions` and
    accessed according to [Buffer and
    Image Addressing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-addressing)
  * 
    The `imageLayout` member of each element of `pRegions` must
    specify the layout of the image subresource specified for that element
    of `pRegions` at the time this command is executed on a
    `VkDevice`

  * 
    If `image` is non-sparse then the image
    or each specified _disjoint_ plane
    must be bound completely and contiguously to a single
    `VkDeviceMemory` object
  * 
    The `imageSubresource`.mipLevel member of each element of
    `pRegions` must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created
  * 
    If pname:{imageSubresource}.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`imageSubresource`.baseArrayLayer {plus}
    pname:{imageSubresource}.layerCount$ of each element of `pRegions`
    must be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `image` was created
  * 
    `image` must not have been created with `flags`
    containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`

  * 
    `image` must have a sample count equal to
    `VK_SAMPLE_COUNT_1_BIT`

  * 
    If `image` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `imageOffset`.y must be `0` and
    `imageExtent`.height must be `1`
  * 
    For each element of `pRegions`, `imageOffset`.z and
    $(`imageExtent`.depth {plus} `imageOffset`.z)$ must
    both be greater than or equal to `0` and less than or equal to the depth
    of the specified `imageSubresource` of `image`
  * 
    If `image` is of type `VK_IMAGE_TYPE_1D` or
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
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, and `imageOffset`.x
    does not equal the width of the subresource specified by
    `imageSubresource`, `imageOffset`.x must be a multiple of
    the texel block extent width of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`,
    if [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`,
    `imageOffset`.y must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR` or
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, and `imageOffset`.y
    does not equal the height of the subresource specified by
    `imageSubresource`, `imageOffset`.y must be a multiple of
    the texel block extent height of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, `imageOffset`.z must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `imageOffset`.x and `extent`.width does not equal
    the width of the subresource specified by `imageSubresource`,
    `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the difference of
    `imageOffset`.x and `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `imageOffset`.x and `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the sum of
    `imageOffset`.x and `extent`.height does not equal the width
    of the subresource specified by `imageSubresource`,
    `extent`.height must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR`, and
    the sum of `imageOffset`.y and `extent`.height does not equal
    the height of the subresource specified by `imageSubresource`,
    `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_90_BIT_KHR`, the sum of
    `imageOffset`.y and `extent`.width does not equal the height
    of the subresource specified by `imageSubresource`,
    `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_180_BIT_KHR`, the difference of
    `imageOffset`.y and `extent`.height must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md)::`transform` is equal to
    `VK_SURFACE_TRANSFORM_ROTATE_270_BIT_KHR`, the difference of
    `imageOffset`.y and `extent`.width must be a multiple of the
    texel block extent height of the
    [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, if the sum of `imageOffset`.z
    and `extent`.depth does not equal the depth of the subresource
    specified by `srcSubresource`, `extent`.depth must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, `imageSubresource`.aspectMask
    must specify aspects present in `image`
  * 
    If `image` has a multi-planar     format, then for each element of `pRegions`,
    `imageSubresource`.aspectMask must be a single valid
    multi-planar aspect mask bit
  * 
    If `image` is of type `VK_IMAGE_TYPE_3D`, for each
    element of `pRegions`, `imageSubresource`.baseArrayLayer must
    be `0` and `imageSubresource`.layerCount must be `1`

  * 
    For each element of `pRegions`, `addressRowLength` must be a
    multiple of the texel block extent     width of the [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, `addressImageHeight` must be a
    multiple of the texel block extent     height of the [VkFormat](VkFormat.md) of `image`
  * 
    For each element of `pRegions`, `addressRowLength` divided by
    the texel block extent width and then
    multiplied by the texel block size of `image` must be less
    than or equal to $2^31^-1$
  * 
    If `image` does not have either a depth/stencil format
    or a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion),
    then for each element of `pRegions`, `addressRange`.address
    must be a multiple of the [texel block
    size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes)
  * 
    If `image` has a
    [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion), then
    for each element of `pRegions`, `addressRange`.address must be
    a multiple of the element size of the compatible format for the format
    and the `aspectMask` of the `imageSubresource` as defined in
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes)
  * 
    If `image` has a depth/stencil format, the
    `addressRange`.address member of any element of `pRegions` must
    be a multiple of `4`
  * 
    The image region specified by each element of `pRegions`
    that does not contain [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its
    `pNext` chain
    must be contained within the specified `imageSubresource` of
    `image`
  * 
    If the image region specified by each element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, the
    [rotated image region](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffers-images-rotation-addressing)
    must be contained within `image`
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `image` must have a 1x1x1 [texel
    block extent](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes)
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `image` must be of type `VK_IMAGE_TYPE_2D`
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `image` must not have a
    [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-requiring-sampler-ycbcr-conversion)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_DEVICE_MEMORY_IMAGE_INFO_KHR`
*  `pNext` must be `NULL`
*  `image` must be a valid `VkImage` handle
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md) structures
*  `regionCount` must be greater than `0`

## See Also

reflink:VK_KHR_device_address_commands, [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md), `VkImage`, [VkStructureType](VkStructureType.md), `vkCmdCopyImageToMemoryKHR`, `vkCmdCopyMemoryToImageKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyDeviceMemoryImageInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkDeviceMemoryImageCopyKHR](VkDeviceMemoryImageCopyKHR.md), [VkFormat](VkFormat.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkStructureType](VkStructureType.md).

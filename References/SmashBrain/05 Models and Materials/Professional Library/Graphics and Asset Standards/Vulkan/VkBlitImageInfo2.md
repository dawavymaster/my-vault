---
title: "VkBlitImageInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkBlitImageInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBlitImageInfo2 - Structure specifying parameters of blit image command

## C Specification

The `VkBlitImageInfo2` structure is defined as:

```c
typedef struct VkBlitImageInfo2 {
    VkStructureType        sType;
    const void*            pNext;
    VkImage                srcImage;
    VkImageLayout          srcImageLayout;
    VkImage                dstImage;
    VkImageLayout          dstImageLayout;
    uint32_t               regionCount;
    const VkImageBlit2*    pRegions;
    VkFilter               filter;
} VkBlitImageInfo2;
```

```c
typedef VkBlitImageInfo2 VkBlitImageInfo2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcImage` is the source image.
  * `srcImageLayout` is the layout of the source image subresources for
    the blit.
  * `dstImage` is the destination image.
  * `dstImageLayout` is the layout of the destination image subresources
    for the blit.
  * `regionCount` is the number of regions to blit.
  * `pRegions` is a pointer to an array of [VkImageBlit2](VkImageBlit2.md) structures
    specifying the regions to blit.
  * `filter` is a `VkFilter` specifying the filter to apply if the
    blits require scaling.

## Description

### Valid Usage

  * 
    The union of all destination regions, specified by the elements of
    `pRegions`, must not overlap in memory with any texel that may be
    sampled during the blit operation
  * 
    The format features of
    `srcImage` must contain `VK_FORMAT_FEATURE_BLIT_SRC_BIT`
  * 
    `srcImage` must not use a
    format that requires a     sampler {YCbCr} conversion
  * 
    `srcImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` usage flag set
  * 
    If `srcImage` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `srcImageLayout` must specify the layout of the image subresources
    of `srcImage` specified in `pRegions` at the time this command
    is executed on a `VkDevice`
  * 
    `srcImageLayout` must be `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`,
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL` or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    If `srcImage` and `dstImage` are the same, and an element of
    `pRegions` contains the `srcSubresource` and
    `dstSubresource` with matching `mipLevel` and overlapping array
    layers, then the `srcImageLayout` and `dstImageLayout` must be
    `VK_IMAGE_LAYOUT_GENERAL`
    or `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`
  * 
    The format features of
    `dstImage` must contain `VK_FORMAT_FEATURE_BLIT_DST_BIT`
  * 
    `dstImage` must not use a
    format that requires a     sampler {YCbCr} conversion
  * 
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If `dstImage` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `dstImageLayout` must specify the layout of the image subresources
    of `dstImage` specified in `pRegions` at the time this command
    is executed on a `VkDevice`
  * 
    `dstImageLayout` must be `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`,
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL` or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    If either of `srcImage` or `dstImage` was created with a signed
    integer [VkFormat](VkFormat.md), the other must also have been created with a
    signed integer [VkFormat](VkFormat.md)
  * 
    If either of `srcImage` or `dstImage` was created with an
    unsigned integer color [VkFormat](VkFormat.md), the other must also have been
    created with an unsigned integer color [VkFormat](VkFormat.md)
  * 
    If either of `srcImage` or `dstImage` was created with a
    depth/stencil format, the other must have exactly the same format
  * 
    If `srcImage` was created with a depth/stencil format, `filter`
    must be `VK_FILTER_NEAREST`
  * 
    `srcImage` must have been created with a `samples` value of
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    `dstImage` must have been created with a `samples` value of
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `filter` is `VK_FILTER_LINEAR`, then the
    format features of `srcImage`
    must contain `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_LINEAR_BIT`
  * 
    If `filter` is `VK_FILTER_CUBIC_EXT`, then the
    format features of `srcImage`
    must contain `VK_FORMAT_FEATURE_SAMPLED_IMAGE_FILTER_CUBIC_BIT_EXT`
  * 
    If `filter` is `VK_FILTER_CUBIC_EXT`, `srcImage` must be of
    type `VK_IMAGE_TYPE_2D`
  * 
    The `srcSubresource`.mipLevel member of each element of
    `pRegions` must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `srcImage` was created
  * 
    The `dstSubresource`.mipLevel member of each element of
    `pRegions` must be less than the `mipLevels` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    If `srcSubresource`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`srcSubresource`.baseArrayLayer {plus}
    `srcSubresource`.layerCount$ of each element of `pRegions` must
    be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `srcImage` was created
  * 
    If `dstSubresource`.layerCount is not
    `VK_REMAINING_ARRAY_LAYERS`,
    $`dstSubresource`.baseArrayLayer {plus}
    `dstSubresource`.layerCount$ of each element of `pRegions` must
    be less than or equal to the `arrayLayers` specified in
    [VkImageCreateInfo](VkImageCreateInfo.md) when `dstImage` was created
  * 
    `dstImage` and `srcImage` must not have been created with
    `flags` containing `VK_IMAGE_CREATE_SUBSAMPLED_BIT_EXT`
  * 
    If the `maintenance8` feature is enabled
    and `srcImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `srcSubresource`.baseArrayLayer must be
    `0`, and `srcSubresource`.layerCount and
    `dstSubresource`.layerCount must each be `1`
  * 
    If the `maintenance8` feature is enabled
    and `dstImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `dstSubresource`.baseArrayLayer must be
    `0`, and `srcSubresource`.layerCount and
    `dstSubresource`.layerCount must each be `1`
  * 
    If the `maintenance8` feature is enabled,
    `dstImage` is `VK_IMAGE_TYPE_3D`, and `srcImage` is not of
    type `VK_IMAGE_TYPE_3D`, then for each element of `pRegions`,
    the absolute difference of the `z` member of each member of
    `dstOffsets` must equal `srcSubresource`.layerCount
  * 
    If the `maintenance8` feature is enabled,
    `srcImage` is `VK_IMAGE_TYPE_3D`, and `dstImage` is not of
    type `VK_IMAGE_TYPE_3D`, then for each element of `pRegions`,
    the absolute difference of the `z` member of each member of
    `srcOffsets` must equal `dstSubresource`.layerCount
  * 
    If
the `maintenance8` feature is not enabled and
    either `srcImage` or `dstImage` is of type
    `VK_IMAGE_TYPE_3D`, then for each element of `pRegions`,
    `srcSubresource`.baseArrayLayer and
    `dstSubresource`.baseArrayLayer must each be `0`, and
    `srcSubresource`.layerCount and `dstSubresource`.layerCount
    must each be `1`
  * 
    For each element of `pRegions`, `srcSubresource`.aspectMask
    must specify aspects present in `srcImage`
  * 
    For each element of `pRegions`, `dstSubresource`.aspectMask
    must specify aspects present in `dstImage`
  * 
    For each element of `pRegions`, `srcOffsets`[0].x and
    `srcOffsets`[1].x must both be greater than or equal to `0` and
    less than or equal to the width of the specified `srcSubresource` of
    `srcImage`
  * 
    For each element of `pRegions`, `srcOffsets`[0].y and
    `srcOffsets`[1].y must both be greater than or equal to `0` and
    less than or equal to the height of the specified `srcSubresource`
    of `srcImage`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `srcOffsets`[0].y must be `0` and
    `srcOffsets`[1].y must be `1`
  * 
    For each element of `pRegions`, `srcOffsets`[0].z and
    `srcOffsets`[1].z must both be greater than or equal to `0` and
    less than or equal to the depth of the specified `srcSubresource` of
    `srcImage`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `srcOffsets`[0].z must be `0` and `srcOffsets`[1].z must be
    `1`
  * 
    For each element of `pRegions`, `dstOffsets`[0].x and
    `dstOffsets`[1].x must both be greater than or equal to `0` and
    less than or equal to the width of the specified `dstSubresource` of
    `dstImage`
  * 
    For each element of `pRegions`, `dstOffsets`[0].y and
    `dstOffsets`[1].y must both be greater than or equal to `0` and
    less than or equal to the height of the specified `dstSubresource`
    of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `dstOffsets`[0].y must be `0` and
    `dstOffsets`[1].y must be `1`
  * 
    For each element of `pRegions`, `dstOffsets`[0].z and
    `dstOffsets`[1].z must both be greater than or equal to `0` and
    less than or equal to the depth of the specified `dstSubresource` of
    `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `dstOffsets`[0].z must be `0` and `dstOffsets`[1].z must be
    `1`
  * 
    `dstOffsets`[0].x must not be equal to `dstOffsets`[1].x
  * 
    `dstOffsets`[0].y must not be equal to `dstOffsets`[1].y
  * 
    `dstOffsets`[0].z must not be equal to `dstOffsets`[1].z
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `srcImage` and `dstImage` must not be block-compressed images
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `srcImage` must be of type `VK_IMAGE_TYPE_2D`
  * 
    If any element of `pRegions` contains
    [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md) in its `pNext` chain, then
    `srcImage` must not have a [multi-planar
    format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar)
  * 
    If `filter` is `VK_FILTER_CUBIC_EXT` and if the
    [selectableCubicWeights](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-selectableCubicWeights) feature is
    not enabled then the cubic weights must be
    `VK_CUBIC_FILTER_WEIGHTS_CATMULL_ROM_QCOM`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BLIT_IMAGE_INFO_2`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkBlitImageCubicWeightsInfoQCOM`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `srcImage` must be a valid `VkImage` handle
*  `srcImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `dstImage` must be a valid `VkImage` handle
*  `dstImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkImageBlit2](VkImageBlit2.md) structures
*  `filter` must be a valid `VkFilter` value
*  `regionCount` must be greater than `0`
*  Both of `dstImage`, and `srcImage` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, `VkFilter`, `VkImage`, [VkImageBlit2](VkImageBlit2.md), [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md), [vkCmdBlitImage2](vkCmdBlitImage2.md), [vkCmdBlitImage2](vkCmdBlitImage2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBlitImageInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyCommandTransformInfoQCOM](VkCopyCommandTransformInfoQCOM.md), [VkFormat](VkFormat.md), [VkImageBlit2](VkImageBlit2.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md), [vkCmdBlitImage2](vkCmdBlitImage2.md).

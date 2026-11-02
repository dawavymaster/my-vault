---
title: "VkResolveImageInfo2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkResolveImageInfo2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkResolveImageInfo2 - Structure specifying parameters of resolve image command

## C Specification

The `VkResolveImageInfo2` structure is defined as:

```c
typedef struct VkResolveImageInfo2 {
    VkStructureType           sType;
    const void*               pNext;
    VkImage                   srcImage;
    VkImageLayout             srcImageLayout;
    VkImage                   dstImage;
    VkImageLayout             dstImageLayout;
    uint32_t                  regionCount;
    const VkImageResolve2*    pRegions;
} VkResolveImageInfo2;
```

```c
typedef VkResolveImageInfo2 VkResolveImageInfo2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcImage` is the source image.
  * `srcImageLayout` is the layout of the source image subresources for
    the resolve.
  * `dstImage` is the destination image.
  * `dstImageLayout` is the layout of the destination image subresources
    for the resolve.
  * `regionCount` is the number of regions to resolve.
  * `pRegions` is a pointer to an array of [VkImageResolve2](VkImageResolve2.md)
    structures specifying the regions to resolve.

## Description

If the source format is a floating-point or normalized type, the resolve
mode is chosen as implementation-dependent behavior, unless
[VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md) is included in the `pNext` chain, in
which case it is defined by
[VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`resolveMode`.
If the resolve mode requires to calculate the result from multiple samples,
such as by computing an average or weighted average of the samples, the
values for each pixel are resolved with implementation-defined numerical
precision.

If the [numeric format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-numericformat) of `srcImage` uses sRGB
encoding and the resolve mode requires the implementation to convert the
samples to floating-point to perform the calculations, the implementation
should convert samples from nonlinear to linear before resolving the
samples as described in the "`sRGB EOTF`" section of the
[Khronos Data Format Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#data-format).
In this case, the implementation must convert the linear averaged value to
nonlinear before writing the resolved result to `dstImage`.
If the [`maintenance10`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance10) feature is enabled,
whether a nonlinear to linear conversion happens for sRGB encoded resolve is
controlled by
[`resolveSrgbFormatAppliesTransferFunction`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-resolveSrgbFormatAppliesTransferFunction).
If [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md) is included in the `pNext` chain,
this default behavior can be overridden with
`VK_RESOLVE_IMAGE_SKIP_TRANSFER_FUNCTION_BIT_KHR` or
`VK_RESOLVE_IMAGE_ENABLE_TRANSFER_FUNCTION_BIT_KHR` flags.

If the source format is an integer type, a single sample's value is selected
for each pixel, unless [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md) is included in the
`pNext` chain, in which case it is defined by
[VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`resolveMode` or
[VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`stencilResolveMode` depending on which
aspect is being resolved.

### Valid Usage

  * 
    The union of all source regions, and the union of all destination
    regions, specified by the elements of `pRegions`, must not overlap
    in memory
  * 
    If `srcImage` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `srcImage` must have a sample count equal to any valid sample count
    value other than `VK_SAMPLE_COUNT_1_BIT`
  * 
    If `dstImage` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `dstImage` must have a sample count equal to
    `VK_SAMPLE_COUNT_1_BIT`
  * 
    `srcImageLayout` must specify the layout of the image subresources
    of `srcImage` specified in `pRegions` at the time this command
    is executed on a `VkDevice`
  * 
    `srcImageLayout` must be
    `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`,
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL` or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    `dstImageLayout` must specify the layout of the image subresources
    of `dstImage` specified in `pRegions` at the time this command
    is executed on a `VkDevice`
  * 
    `dstImageLayout` must be
    `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`,
    `VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL` or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    If the `maintenance10` feature is
    enabled, the format features of
    `dstImage` must contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT` or
    `VK_FORMAT_FEATURE_DEPTH_STENCIL_ATTACHMENT_BIT`
  * 
    The format features of
    `dstImage` must contain
    `VK_FORMAT_FEATURE_COLOR_ATTACHMENT_BIT`
    if the `maintenance10` feature is not
    enabled
  * 
    If the `linearColorAttachment`
    feature is enabled and the image is created with
    `VK_IMAGE_TILING_LINEAR`, the
    format features of `dstImage`
    must contain `VK_FORMAT_FEATURE_2_LINEAR_COLOR_ATTACHMENT_BIT_NV`
  * 
    `srcImage` and `dstImage` must have been created with the same
    image format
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
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `srcSubresource`.layerCount must be `1`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `dstSubresource`.baseArrayLayer must be
    `0` and `dstSubresource`.layerCount must be `1`
  * 
    For each element of `pRegions`, `srcOffset`.x and
    $(`extent`.width {plus} `srcOffset`.x)$ must both be
    greater than or equal to `0` and less than or equal to the width of the
    specified `srcSubresource` of `srcImage`
  * 
    For each element of `pRegions`, `srcOffset`.y and
    $(`extent`.height {plus} `srcOffset`.y)$ must both be
    greater than or equal to `0` and less than or equal to the height of the
    specified `srcSubresource` of `srcImage`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `srcOffset`.y must be `0` and
    `extent`.height must be `1`
  * 
    For each element of `pRegions`, `srcOffset`.z and
    $(`extent`.depth {plus} `srcOffset`.z)$ must both be
    greater than or equal to `0` and less than or equal to the depth of the
    specified `srcSubresource` of `srcImage`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `srcOffset`.z must be `0` and `extent`.depth must be `1`
  * 
    For each element of `pRegions`, `dstOffset`.x and
    $(`extent`.width {plus} `dstOffset`.x)$ must both be
    greater than or equal to `0` and less than or equal to the width of the
    specified `dstSubresource` of `dstImage`
  * 
    For each element of `pRegions`, `dstOffset`.y and
    $(`extent`.height {plus} `dstOffset`.y)$ must both be
    greater than or equal to `0` and less than or equal to the height of the
    specified `dstSubresource` of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `dstOffset`.y must be `0` and
    `extent`.height must be `1`
  * 
    For each element of `pRegions`, `dstOffset`.z and
    $(`extent`.depth {plus} `dstOffset`.z)$ must both be
    greater than or equal to `0` and less than or equal to the depth of the
    specified `dstSubresource` of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D` or
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `dstOffset`.z must be `0` and `extent`.depth must be `1`
  * 
    `srcImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` usage flag set
  * 
    The format features of
    `srcImage` must contain `VK_FORMAT_FEATURE_TRANSFER_SRC_BIT`
  * 
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    The format features of
    `dstImage` must contain `VK_FORMAT_FEATURE_TRANSFER_DST_BIT`
  * 
    `srcSubresource`.aspectMask for each element in `pRegions` must
    not specify an aspect which is not part of the image format of
    `srcImage`
  * 
    `dstSubresource`.aspectMask for each element in `pRegions` must
    not specify an aspect which is not part of the image format of
    `dstImage`
  * 
    `srcSubresource`.aspectMask must equal
    `dstSubresource`.aspectMask for each element in `pRegions`
  * 
    If [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md) is included in the `pNext` chain,
    `flags` includes
    `VK_RESOLVE_IMAGE_SKIP_TRANSFER_FUNCTION_BIT_KHR` or
    `VK_RESOLVE_IMAGE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`, then the format
    of `srcImage` and `dstImage` must use sRGB encoding
  * 
    If `srcImage` has a color format and [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)
    is included in the `pNext` chain, its `resolveMode` must not be
    `VK_RESOLVE_MODE_NONE`
  * 
    If `srcImage` has a non-integer color format, and
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md) is included in the `pNext` chain,
    its `resolveMode` must be `VK_RESOLVE_MODE_AVERAGE_BIT`
  * 
    If `srcImage` has an integer color format, and
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md) is included in the `pNext` chain,
    its `resolveMode` must be `VK_RESOLVE_MODE_SAMPLE_ZERO_BIT`
  * 
    If `srcImage` has a depth-stencil format,
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md) must be included in the `pNext`
    chain
  * 
    If `srcImage` has a depth-stencil format, and a depth aspect is
    referenced by `pRegions`,
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`resolveMode` must not be
    `VK_RESOLVE_MODE_NONE`
  * 
    If `srcImage` has a depth-stencil format, and a stencil aspect is
    referenced by `pRegions`,
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`stencilResolveMode` must not be
    `VK_RESOLVE_MODE_NONE`
  * 
    If `srcImage` has a depth-stencil format, and a depth aspect is
    referenced by `pRegions`,
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`resolveMode` must be one of the
    bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedDepthResolveModes`
  * 
    If `srcImage` has a depth-stencil format, and a stencil aspect is
    referenced by `pRegions`,
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`stencilResolveMode` must be one
    of the bits set in
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`supportedStencilResolveModes`
  * 
    If `srcImage` has a depth-stencil format, and both a depth aspect
    and stencil aspect are referenced by `pRegions`, and
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolve`
    is `VK_FALSE`, [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`resolveMode`
    must be equal to
    [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)::`stencilResolveMode`
  * 
    If `srcImage` has a depth-stencil format containing both a depth
    aspect and stencil aspect, and
    [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md)::`independentResolveNone`
    is `VK_FALSE`, every element of `pRegions` must contain both
    depth and stencil aspects

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RESOLVE_IMAGE_INFO_2`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `srcImage` must be a valid `VkImage` handle
*  `srcImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `dstImage` must be a valid `VkImage` handle
*  `dstImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkImageResolve2](VkImageResolve2.md) structures
*  `regionCount` must be greater than `0`
*  Both of `dstImage`, and `srcImage` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_copy_commands2, reflink:VK_VERSION_1_3, `VkImage`, [VkImageLayout](VkImageLayout.md), [VkImageResolve2](VkImageResolve2.md), [VkStructureType](VkStructureType.md), `vkCmdResolveImage2`, `vkCmdResolveImage2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkResolveImageInfo2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkImageResolve2](VkImageResolve2.md), [VkPhysicalDeviceDepthStencilResolveProperties](VkPhysicalDeviceDepthStencilResolveProperties.md), [VkResolveImageModeInfoKHR](VkResolveImageModeInfoKHR.md), [VkStructureType](VkStructureType.md).

---
title: "vkCmdBlitImage"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdBlitImage

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBlitImage - Copy regions of an image, potentially performing format conversion,

## C Specification

To copy regions of a source image into a destination image, potentially
performing format conversion, arbitrary scaling, and filtering, call:

```c
void vkCmdBlitImage(
    VkCommandBuffer                             commandBuffer,
    VkImage                                     srcImage,
    VkImageLayout                               srcImageLayout,
    VkImage                                     dstImage,
    VkImageLayout                               dstImageLayout,
    uint32_t                                    regionCount,
    const VkImageBlit*                          pRegions,
    VkFilter                                    filter);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `srcImage` is the source image.
  * `srcImageLayout` is the layout of the source image subresources for
    the blit.
  * `dstImage` is the destination image.
  * `dstImageLayout` is the layout of the destination image subresources
    for the blit.
  * `regionCount` is the number of regions to blit.
  * `pRegions` is a pointer to an array of [VkImageBlit](VkImageBlit.md) structures
    specifying the regions to blit.
  * `filter` is a `VkFilter` specifying the filter to apply if the
    blits require scaling.

## Description

`vkCmdBlitImage` must not be used for multisampled source or
destination images.
Use [vkCmdResolveImage](vkCmdResolveImage.md) for this purpose.

As the sizes of the source and destination extents can differ in any
dimension, texels in the source extent are scaled and filtered to the
destination extent.
Scaling occurs via the following operations:

  * For each destination texel, the integer coordinate of that texel is
    converted to an unnormalized texture coordinate, using the effective
    inverse of the equations described in
    [unnormalized to integer
    conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-unnormalized-to-integer):
  {empty}:: $u~base~ = i {plus} {onehalf}$
  {empty}:: $v~base~ = j {plus} {onehalf}$
  {empty}:: $w~base~ = k {plus} {onehalf}$
  * These base coordinates are then offset by the first destination offset:
  {empty}:: $u~offset~ = u~base~ - x~dst0~$
  {empty}:: $v~offset~ = v~base~ - y~dst0~$
  {empty}:: $w~offset~ = w~base~ - z~dst0~$
  {empty}:: $a~offset~ = a - `baseArrayLayer`~dst~$
  * The scale is determined from the source and destination regions, and
    applied to the offset coordinates:
  {empty}:: $scale~u~ = (x~src1~ - x~src0~) / (x~dst1~ - x~dst0~)$
  {empty}:: $scale~v~ = (y~src1~ - y~src0~) / (y~dst1~ - y~dst0~)$
  {empty}:: $scale~w~ = (z~src1~ - z~src0~) / (z~dst1~ - z~dst0~)$
  {empty}:: $u~scaled~ = u~offset~ {times} scale~u~$
  {empty}:: $v~scaled~ = v~offset~ {times} scale~v~$
  {empty}:: $w~scaled~ = w~offset~ {times} scale~w~$
  * Finally the source offset is added to the scaled coordinates, to
    determine the final unnormalized coordinates used to sample from
    `srcImage`:
  {empty}:: $u = u~scaled~ {plus} x~src0~$
  {empty}:: $v = v~scaled~ {plus} y~src0~$
  {empty}:: $w = w~scaled~ {plus} z~src0~$
  {empty}:: $q = `mipLevel`$
  {empty}:: $a = a~offset~ {plus} `baseArrayLayer`~src~$

These coordinates are used to sample from the source image, as described in
[Image Operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures), with the filter mode equal to that of
`filter`, a mipmap mode of `VK_SAMPLER_MIPMAP_MODE_NEAREST` and an
address mode of `VK_SAMPLER_ADDRESS_MODE_CLAMP_TO_EDGE`.
Implementations must clamp at the edge of the source image, and may
additionally clamp to the edge of the source region.

The destination offsets form a box which contains all texels which are
written.
A component in `dstOffsets`[1] can be smaller than the corresponding
component in `dstOffsets`[0] and forms the same box as swapped
`dstOffsets`.
A destination texel exists if the half-texel coordinates $u~base~$,
$v~base~$ and $w~base~$ are all contained inside the region.

**NOTE**
Due to allowable rounding errors in the generation of the source texture
coordinates, it is not always possible to guarantee exactly which source
texels will be sampled for a given blit.
As rounding errors are implementation-dependent, the exact results of a
blitting operation are also implementation-dependent.

While blitting with equal destination coordinates is not permitted, blitting
with source coordinates being equal is.
However, the resulting coordinate is integer and will approximately land
in-between texels when sampled, which may produce unexpected results.
Especially for nearest filtering, allowed imprecision in generation of the
source coordinate may end up sampling an unexpected texel due to rounding
errors if the coordinate is off by one ULP.
Implementations are not required to implement the formula above exactly as
written.
E.g., varying interpolation in a fragment shader may be used.

Blits are done layer by layer starting with the `baseArrayLayer` member
of `srcSubresource` for the source and `dstSubresource` for the
destination.
`layerCount` layers are blitted to the destination image.

When blitting 3D textures, slices in the destination region bounded by
`dstOffsets`[0].z and `dstOffsets`[1].z are sampled from slices in
the source region bounded by `srcOffsets`[0].z and
`srcOffsets`[1].z.
If the `filter` parameter is `VK_FILTER_LINEAR` then the value
sampled from the source image is taken by doing linear filtering using the
interpolated *z* coordinate represented by *w* in the previous equations.
If the `filter` parameter is `VK_FILTER_NEAREST` then the value
sampled from the source image is taken from the single nearest slice, with
an implementation-dependent arithmetic rounding mode.

The following filtering and conversion rules apply:

  * Integer formats can only be converted to other integer formats with the
    same signedness.
  * No format conversion is supported between depth/stencil images.
    The formats must match.
  * Format conversions on unorm, snorm, scaled and packed float formats of
    the copied aspect of the image are performed by first converting the
    pixels to float values.
  * For sRGB source formats, nonlinear RGB values are converted to linear
    representation prior to filtering.
  * After filtering, the float values are first clamped and then cast to the
    destination image format.
    In case of sRGB destination format, linear RGB values are converted to
    nonlinear representation before writing the pixel to the image.

Signed and unsigned integers are converted by first clamping to the
representable range of the destination format, then casting the value.

### Valid Usage

  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `srcImage` must not be a protected image
  * 
    If `commandBuffer` is an unprotected command buffer and
    `protectedNoFault` is not supported,
    `dstImage` must not be a protected image
  * 
    If `commandBuffer` is a protected command buffer and
    `protectedNoFault` is not supported,
    `dstImage` must not be an unprotected image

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

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `srcImage` must be a valid `VkImage` handle
*  `srcImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `dstImage` must be a valid `VkImage` handle
*  `dstImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkImageBlit](VkImageBlit.md) structures
*  `filter` must be a valid `VkFilter` value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `regionCount` must be greater than `0`
*  Each of `commandBuffer`, `dstImage`, and `srcImage` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_GRAPHICS_BIT|Action
```

### Conditional Rendering
vkCmdBlitImage is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), `VkFilter`, `VkImage`, [VkImageBlit](VkImageBlit.md), [VkImageLayout](VkImageLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBlitImage).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkFormat](VkFormat.md), [VkImageBlit](VkImageBlit.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [vkCmdResolveImage](vkCmdResolveImage.md).

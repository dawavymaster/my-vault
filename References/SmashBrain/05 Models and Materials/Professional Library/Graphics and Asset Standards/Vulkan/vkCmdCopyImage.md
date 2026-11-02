---
title: "vkCmdCopyImage"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdCopyImage

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdCopyImage - Copy data between images

## C Specification

To copy data between image objects, call:

```c
void vkCmdCopyImage(
    VkCommandBuffer                             commandBuffer,
    VkImage                                     srcImage,
    VkImageLayout                               srcImageLayout,
    VkImage                                     dstImage,
    VkImageLayout                               dstImageLayout,
    uint32_t                                    regionCount,
    const VkImageCopy*                          pRegions);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `srcImage` is the source image.
  * `srcImageLayout` is the current layout of the source image
    subresource.
  * `dstImage` is the destination image.
  * `dstImageLayout` is the current layout of the destination image
    subresource.
  * `regionCount` is the number of regions to copy.
  * `pRegions` is a pointer to an array of [VkImageCopy](VkImageCopy.md) structures
    specifying the regions to copy.

## Description

Each source region specified by `pRegions` is copied from the source
image to the destination region of the destination image.

If any region accesses a depth aspect in `dstImage`
and the ``VK_EXT_depth_range_unrestricted`` extension is not enabled,
values copied from `srcImage` outside of the range $[0,1]$ will be
written as undefined: values to the destination image.

Copy regions for each image must be aligned to a multiple of the texel
block extent in each dimension, except at the edges of the image, where
region extents must match the edge of the image.

The texels in the images are accessed as follows.

Texels at each coordinate $(x,y,z,layer)$ in an image subresource are
accessed, where:

  {empty}:: $x$ is in the range $[offset.x, offset.x {plus}
            extent.width)$,
  {empty}:: $y$ is in the range $[offset.y, offset.y {plus}
            extent.height)$,
  {empty}:: $z$ is in the range $[offset.z, offset.z {plus}
            extent.depth)$,
  {empty}:: $layer$ is in the range $[subresource.baseArrayLayer,
            subresource.baseArrayLayer {plus} subresource.layerCount)$

where for `srcImage`, _offset_, _extent_, and _subresource_ are
`srcOffset`, `extent`, and `srcSubresource` for each region,
respectively.

For `dstImage`, _offset_, _extent_, and _subresource_ are
`dstOffset`, `extent`, and `dstSubresource` for each region,
respectively, where `dstOffset` and `extent` are first
[size-adjusted](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-size-compatibility) if the format of the
destination image has a different [block
extent](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility-classes) than the format of the source image (e.g. one is a compressed
format).

[Multi-planar images](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar) can only be copied on a
per-plane basis, and the subresources used in each region when copying to or
from such images must specify only one plane, though different regions can
specify different planes.
When copying planes of multi-planar images, the format considered is the
[compatible format for that plane](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatible-planes), rather than
the format of the multi-planar image.

Image data can be copied between images with different image types.
If one image is `VK_IMAGE_TYPE_3D` and the other image is
`VK_IMAGE_TYPE_2D` with multiple layers, then each slice is copied to or
from a different layer; `depth` slices in the 3D image correspond to
`layerCount` layers in the 2D image, with an effective `depth` of
`1` used for the 2D image.
If the [`maintenance5`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance5) feature is enabled, all
other combinations are allowed and function as if 1D images are 2D images
with a height of 1.
Otherwise, other combinations of image types are disallowed.

The memory locations accessed by the source and destination images overlap
if they [alias each other](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing), both
`srcSubresource` and `dstSubresource` overlap the aliased range, and
any of the following are true:

  * Their contents are not able to be interpreted in consistent ways
  * If the aliased regions are _host-accessible_, their accessed regions
    defined above overlap, where the memory locations accessed by the texels
    of a [linear image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource) are according to its
    [VkSubresourceLayout](VkSubresourceLayout.md)
  * Otherwise, their accessed texel ranges share any of the same texel
    coordinates

The memory locations of an image overlap if those two ranges share any of
the same texel coordinates in the same image aspects.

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
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT`,
    and the `maintenance10` feature is not
    enabled,
    for each element of `pRegions`, where the `aspectMask` member of
    `srcSubresource` is `VK_IMAGE_ASPECT_COLOR_BIT`, the
    `aspectMask` of `dstSubresource` must not be
    `VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` but does support `VK_QUEUE_COMPUTE_BIT`,
    and in any element of `pRegions` the `aspectMask` member of
    `srcSubresource` is `VK_IMAGE_ASPECT_COLOR_BIT` and the
    `aspectMask` of `dstSubresource` is
    `VK_IMAGE_ASPECT_DEPTH_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_COMPUTE_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` and `VK_QUEUE_COMPUTE_BIT`, but does
    support `VK_QUEUE_TRANSFER_BIT`, and in any element of
    `pRegions` the `aspectMask` member of `srcSubresource` is
    `VK_IMAGE_ASPECT_COLOR_BIT` and the `aspectMask` of
    `dstSubresource` is `VK_IMAGE_ASPECT_DEPTH_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_TRANSFER_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` but does support `VK_QUEUE_COMPUTE_BIT`,
    and in any element of `pRegions` the `aspectMask` member of
    `srcSubresource` is `VK_IMAGE_ASPECT_COLOR_BIT` and the
    `aspectMask` of `dstSubresource` is
    `VK_IMAGE_ASPECT_STENCIL_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_COMPUTE_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` and `VK_QUEUE_COMPUTE_BIT`, but does
    support `VK_QUEUE_TRANSFER_BIT`, and in any element of
    `pRegions` the `aspectMask` member of `srcSubresource` is
    `VK_IMAGE_ASPECT_COLOR_BIT` and the `aspectMask` of
    `dstSubresource` is `VK_IMAGE_ASPECT_STENCIL_BIT`, then the
    format features of `dstImage`
    must contain
    `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_TRANSFER_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` and `srcSubresource`.aspectMask or
    `dstSubresource`.aspectMask of any element of `pRegions` contain
    `VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT`,
    then both `srcImage` and `dstImage` must have a sample count
    equal to `VK_SAMPLE_COUNT_1_BIT`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT`,
    and the `maintenance10` feature is not
    enabled,
    for each element of `pRegions`, where the `aspectMask` member of
    `dstSubresource` is `VK_IMAGE_ASPECT_COLOR_BIT` then the
    `aspectMask` of `srcSubresource` must not be
    `VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` but does support `VK_QUEUE_COMPUTE_BIT`,
    and in any element of `pRegions` the `aspectMask` member of
    `dstSubresource` is `VK_IMAGE_ASPECT_COLOR_BIT` and the
    `aspectMask` of `srcSubresource` is
    `VK_IMAGE_ASPECT_DEPTH_BIT`, then the
    format features of `srcImage`
    must contain
    `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_COMPUTE_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` and `VK_QUEUE_COMPUTE_BIT`, but does
    support `VK_QUEUE_TRANSFER_BIT`, and in any element of
    `pRegions` the `aspectMask` member of `dstSubresource` is
    `VK_IMAGE_ASPECT_COLOR_BIT` and the `aspectMask` of
    `srcSubresource` is `VK_IMAGE_ASPECT_DEPTH_BIT`, then the
    format features of `srcImage`
    must contain
    `VK_FORMAT_FEATURE_2_DEPTH_COPY_ON_TRANSFER_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` but does support `VK_QUEUE_COMPUTE_BIT`,
    and in any element of `pRegions` the `aspectMask` member of
    `dstSubresource` is `VK_IMAGE_ASPECT_COLOR_BIT` and the
    `aspectMask` of `srcSubresource` is
    `VK_IMAGE_ASPECT_STENCIL_BIT`, then the
    format features of `srcImage`
    must contain
    `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_COMPUTE_QUEUE_BIT_KHR`
  * 
    If the queue family used to create the `VkCommandPool` which
    `commandBuffer` was allocated from does not support
    `VK_QUEUE_GRAPHICS_BIT` and `VK_QUEUE_COMPUTE_BIT`, but does
    support `VK_QUEUE_TRANSFER_BIT`, and in any element of
    `pRegions` the `aspectMask` member of `dstSubresource` is
    `VK_IMAGE_ASPECT_COLOR_BIT` and the `aspectMask` of
    `srcSubresource` is `VK_IMAGE_ASPECT_STENCIL_BIT`, then the
    format features of `srcImage`
    must contain
    `VK_FORMAT_FEATURE_2_STENCIL_COPY_ON_TRANSFER_QUEUE_BIT_KHR`

  * 
    Each memory location accessed by this command must not be accessed by
    both a source region and a destination region, as specified by
    `pRegions` and accessed according to Copy     Image Addressing
  * 
    Each memory location accessed by this command must not be accessed by
    more than one destination region, as specified by `pRegions` and
    accessed according to Copy Image Addressing
  * 
    The format features of
    `srcImage` must contain `VK_FORMAT_FEATURE_TRANSFER_SRC_BIT`
  * 
    `srcImageLayout` must specify the layout of the image subresources
    of `srcImage` specified in `pRegions` at the time this command
    is executed on a `VkDevice`
  * 
    `srcImageLayout` must be
    `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`,
    `VK_IMAGE_LAYOUT_TRANSFER_SRC_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_GENERAL`
  * 
    If `srcImage` and `dstImage` are the same, and any element of
    `pRegions` contains the `srcSubresource` and
    `dstSubresource` with matching `mipLevel` and overlapping array
    layers, then the `srcImageLayout` and `dstImageLayout` must be
    `VK_IMAGE_LAYOUT_GENERAL`
    or `VK_IMAGE_LAYOUT_SHARED_PRESENT_KHR`
  * 
    The format features of
    `dstImage` must contain `VK_FORMAT_FEATURE_TRANSFER_DST_BIT`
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
    If the [VkFormat](VkFormat.md) of each of `srcImage` and `dstImage` is
    not a multi-planar format, the
    [VkFormat](VkFormat.md) of each of `srcImage` and `dstImage` must be
    size-compatible
  * 
    In a copy to or from a plane of a multi-planar     image, the [VkFormat](VkFormat.md) of the image and plane must be compatible
    according to the description of compatible     planes for the plane being copied
  * 
    If the [VkFormat](VkFormat.md) of each of `srcImage` and `dstImage` is a
    compressed image format, the formats must
    have the same texel block extent
  * 
    The sample count of `srcImage` and `dstImage` must match
  * 
    The `srcOffset` and `extent` members of each element of
    `pRegions` must respect the image transfer granularity requirements
    of `commandBuffer`'s command pool's queue family, as described in
    [VkQueueFamilyProperties](VkQueueFamilyProperties.md)
  * 
    The `dstOffset` and `extent` members of each element of
    `pRegions` must respect the image transfer granularity requirements
    of `commandBuffer`'s command pool's queue family, as described in
    [VkQueueFamilyProperties](VkQueueFamilyProperties.md)
  * 
    If neither `srcImage` nor `dstImage` has a
    multi-planar format
and the `maintenance8` feature is not enabled
    then for each element of `pRegions`, `srcSubresource`.aspectMask
    and `dstSubresource`.aspectMask must match
  * 
    For each element of `pRegions` where `srcSubresource`.aspectMask
    and `dstSubresource`.aspectMask each contain at least one of
    `VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT`,
    `srcSubresource`.aspectMask and `dstSubresource`.aspectMask
    must match
  * 
    If `srcSubresource`.aspectMask is `VK_IMAGE_ASPECT_COLOR_BIT`,
    then `dstSubresource`.aspectMask must not contain both
    `VK_IMAGE_ASPECT_DEPTH_BIT` and `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `dstSubresource`.aspectMask is `VK_IMAGE_ASPECT_COLOR_BIT`,
    then `srcSubresource`.aspectMask must not contain both
    `VK_IMAGE_ASPECT_DEPTH_BIT` and `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `srcImage` has a multi-planar format,
    then for each element of `pRegions`, `srcSubresource`.aspectMask
    must be a single valid multi-planar     aspect mask bit
  * 
    If `dstImage` has a multi-planar format,
    then for each element of `pRegions`, `dstSubresource`.aspectMask
    must be a single valid multi-planar     aspect mask bit
  * 
    If `srcImage` has a multi-planar format and
    the `dstImage` does not have a multi-planar image format, then for
    each element of `pRegions`, `dstSubresource`.aspectMask must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `dstImage` has a multi-planar format and
    the `srcImage` does not have a multi-planar image format, then for
    each element of `pRegions`, `srcSubresource`.aspectMask must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `srcSubresource`.aspectMask is `VK_IMAGE_ASPECT_COLOR_BIT`
    and `dstSubresource`.aspectMask is `VK_IMAGE_ASPECT_DEPTH_BIT`
    or `VK_IMAGE_ASPECT_STENCIL_BIT`, then the [VkFormat](VkFormat.md) values of
    `srcImage` and `dstImage` must be compatible according to
    the list of compatible depth-stencil and     color formats
  * 
    If `srcSubresource`.aspectMask is `VK_IMAGE_ASPECT_DEPTH_BIT` or
    `VK_IMAGE_ASPECT_STENCIL_BIT` and `dstSubresource`.aspectMask is
    `VK_IMAGE_ASPECT_COLOR_BIT`, then the [VkFormat](VkFormat.md) values of
    `srcImage` and `dstImage` must be compatible according to
    the list of compatible depth-stencil and     color formats
  * 
    If
    the `VK_KHR_maintenance1` extension is not enabled,
or
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
and
    either `srcImage` or `dstImage` is of type
    `VK_IMAGE_TYPE_3D`, then for each element of `pRegions`,
    `srcSubresource`.baseArrayLayer and
    `dstSubresource`.baseArrayLayer must both be `0`, and
    `srcSubresource`.layerCount and `dstSubresource`.layerCount
    must both be `1`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `srcSubresource`.baseArrayLayer must be
    `0` and `srcSubresource`.layerCount must be `1`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `dstSubresource`.baseArrayLayer must be
    `0` and `dstSubresource`.layerCount must be `1`
  * 
    For each element of `pRegions`, `srcSubresource`.aspectMask
    must specify aspects present in `srcImage`
  * 
    For each element of `pRegions`, `dstSubresource`.aspectMask
    must specify aspects present in `dstImage`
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
    If `srcImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `srcOffset`.z and
    $(`extent`.depth {plus} `srcOffset`.z)$ must both be
    greater than or equal to `0` and less than or equal to the depth of the
    specified `srcSubresource` of `srcImage`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `srcOffset`.z must be `0` and
    `extent`.depth must be `1`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `dstOffset`.z must be `0`
  * 
    If either the [VkFormat](VkFormat.md) of each of `srcImage` and
    `dstImage` is not a compressed image     format, and `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for
    each element of `pRegions`, `extent`.depth must be `1`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_2D`, then for each
    element of `pRegions`, `srcOffset`.z must be `0`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_2D`, then for each
    element of `pRegions`, `dstOffset`.z must be `0`
  * 
    If
    the `VK_KHR_maintenance1` extension is not enabled,
and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
    `srcImage` and `dstImage` must have the same `VkImageType`
  * 
    If
    the `VK_KHR_maintenance1` extension is not enabled,
and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
    `srcImage` or `dstImage` is of type `VK_IMAGE_TYPE_2D`, then
    for each element of `pRegions`, `extent`.depth must be `1`
  * 
    If `srcImage` and `dstImage` have a different `VkImageType`,
    and the `maintenance5` feature is not
    enabled,
    one must be `VK_IMAGE_TYPE_3D` and the other must be
    `VK_IMAGE_TYPE_2D`
  * 
    If `srcImage` and `dstImage` have the same `VkImageType`,
    for each element of `pRegions`,
    if neither of the `layerCount` members of `srcSubresource` or
    `dstSubresource` are `VK_REMAINING_ARRAY_LAYERS`,
    the `layerCount` members of `srcSubresource` or
    `dstSubresource` must match
  * 
    If `srcImage` and `dstImage` have the same `VkImageType`,
    and one of the `layerCount` members of `srcSubresource` or
    `dstSubresource` is `VK_REMAINING_ARRAY_LAYERS`, the other
    member must be either `VK_REMAINING_ARRAY_LAYERS` or equal to the
    `arrayLayers` member of the [VkImageCreateInfo](VkImageCreateInfo.md) used to create
    the image minus `baseArrayLayer`
  * 
    If `srcImage` and `dstImage` are both of type
    `VK_IMAGE_TYPE_2D`, then for each element of `pRegions`,
    `extent`.depth must be `1`
  * 
    If `srcImage` is of type `VK_IMAGE_TYPE_2D`, and `dstImage`
    is of type `VK_IMAGE_TYPE_3D`, then for each element of
    `pRegions`, `extent`.depth must equal
    `srcSubresource`.layerCount
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_2D`, and `srcImage`
    is of type `VK_IMAGE_TYPE_3D`, then for each element of
    `pRegions`, `extent`.depth must equal
    `dstSubresource`.layerCount
  * 
    For each element of `pRegions`, `dstOffset`.x and
    $(`extent`.width {plus} `dstOffset`.x)$, where `extent`
    is adjusted for size-compatibility,
    must both be greater than or equal to `0` and less than or equal to the
    width of the specified `dstSubresource` of `dstImage`
  * 
    For each element of `pRegions`, `dstOffset`.y and
    $(`extent`.height {plus} `dstOffset`.y)$, where `extent`
    is adjusted for size-compatibility,
    must both be greater than or equal to `0` and less than or equal to the
    height of the specified `dstSubresource` of `dstImage`
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for each
    element of `pRegions`, `dstOffset`.y must be `0`
  * 
    If either the [VkFormat](VkFormat.md) of each of `srcImage` and
    `dstImage` is not a compressed image     format, and `dstImage` is of type `VK_IMAGE_TYPE_1D`, then for
    each element of `pRegions`, `extent`.height must be `1`, where
    `extent` is adjusted for     size-compatibility
  * 
    If `dstImage` is of type `VK_IMAGE_TYPE_3D`, then for each
    element of `pRegions`, `dstOffset`.z and
    $(`extent`.depth {plus} `dstOffset`.z)$, where `extent`
    is adjusted for size-compatibility,
    must both be greater than or equal to `0` and less than or equal to the
    depth of the specified `dstSubresource` of `dstImage`
  * 
    For each element of `pRegions`, `srcOffset`.x must be a
    multiple of the texel block extent     width of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `srcOffset`.y must be a
    multiple of the texel block extent     height of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `srcOffset`.z must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, `dstOffset`.x must be a
    multiple of the texel block extent     width of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `dstOffset`.y must be a
    multiple of the texel block extent     height of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, `dstOffset`.z must be a
    multiple of the texel block extent     depth of the [VkFormat](VkFormat.md) of `dstImage`
  * 
    For each element of `pRegions`, if the sum of `srcOffset`.x and
    `extent`.width does not equal the width of the subresource specified
    by `srcSubresource`, `extent`.width must be a multiple of the
    texel block extent width of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if the sum of `srcOffset`.y and
    `extent`.height does not equal the height of the subresource
    specified by `srcSubresource`, `extent`.height must be a
    multiple of the texel block extent     height of the [VkFormat](VkFormat.md) of `srcImage`
  * 
    For each element of `pRegions`, if the sum of `srcOffset`.z and
    `extent`.depth does not equal the depth of the subresource specified
    by `srcSubresource`, `extent`.depth must be a multiple of the
    texel block extent depth of the
    [VkFormat](VkFormat.md) of `srcImage`
  * 
    If the `aspect` member of any element of `pRegions` includes any
    flag other than `VK_IMAGE_ASPECT_STENCIL_BIT` or `srcImage` was
    not created with separate stencil     usage,
    `srcImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_SRC_BIT` usage flag set
  * 
    If the `aspect` member of any element of `pRegions` includes any
    flag other than `VK_IMAGE_ASPECT_STENCIL_BIT` or `dstImage` was
    not created with separate stencil     usage,
    `dstImage` must have been created with the
    `VK_IMAGE_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If the `aspect` member of any element of `pRegions` includes
    `VK_IMAGE_ASPECT_STENCIL_BIT`, and `srcImage` was created with
    separate stencil usage, `srcImage`
    must have been created with the `VK_IMAGE_USAGE_TRANSFER_SRC_BIT`
    usage flag set
  * 
    If the `aspect` member of any element of `pRegions` includes
    `VK_IMAGE_ASPECT_STENCIL_BIT`, and `dstImage` was created with
    separate stencil usage, `srcImage`
    must have been created with the `VK_IMAGE_USAGE_TRANSFER_DST_BIT`
    usage flag set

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

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `srcImage` must be a valid `VkImage` handle
*  `srcImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `dstImage` must be a valid `VkImage` handle
*  `dstImageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkImageCopy](VkImageCopy.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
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
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|Action
```

### Conditional Rendering
vkCmdCopyImage is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), `VkImage`, [VkImageCopy](VkImageCopy.md), [VkImageLayout](VkImageLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdCopyImage).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkFormat](VkFormat.md), [VkImageCopy](VkImageCopy.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageLayout](VkImageLayout.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkQueueFamilyProperties](VkQueueFamilyProperties.md), [VkSubresourceLayout](VkSubresourceLayout.md).

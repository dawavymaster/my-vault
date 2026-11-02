---
title: "VkImageSubresourceRange"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkImageSubresourceRange

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageSubresourceRange - Structure specifying an image subresource range

## C Specification

The `VkImageSubresourceRange` structure is defined as:

```c
typedef struct VkImageSubresourceRange {
    VkImageAspectFlags    aspectMask;
    uint32_t              baseMipLevel;
    uint32_t              levelCount;
    uint32_t              baseArrayLayer;
    uint32_t              layerCount;
} VkImageSubresourceRange;
```

## Members

  * `aspectMask` is a bitmask of [VkImageAspectFlagBits](VkImageAspectFlagBits.md) specifying
    which aspect(s) of the image are included in the view.
  * `baseMipLevel` is the first mipmap level accessible to the view.
  * `levelCount` is the number of mipmap levels (starting from
    `baseMipLevel`) accessible to the view.
  * `baseArrayLayer` is the first array layer accessible to the view.
  * `layerCount` is the number of array layers (starting from
    `baseArrayLayer`) accessible to the view.

## Description

The number of mipmap levels and array layers must be a subset of the image
subresources in the image.
If an application wants to use all mip levels or layers in an image after
the `baseMipLevel` or `baseArrayLayer`, it can set `levelCount`
and `layerCount` to the special values `VK_REMAINING_MIP_LEVELS` and
`VK_REMAINING_ARRAY_LAYERS` without knowing the exact number of mip
levels or layers.

For cube and cube array image views, the layers of the image view starting
at `baseArrayLayer` correspond to faces in the order +X, -X, +Y, -Y, +Z,
-Z.
For cube arrays, each set of six sequential layers is a single cube, so the
number of cube maps in a cube map array view is _pname:layerCount / 6_, and
image array layer $(`baseArrayLayer` {plus} i)$ is face index
$(i mod 6)$ of cube _i / 6_.
If the number of layers in the view, whether set explicitly in
`layerCount` or implied by `VK_REMAINING_ARRAY_LAYERS`, is not a
multiple of 6, the last cube map in the array must not be accessed.

`aspectMask` must be only `VK_IMAGE_ASPECT_COLOR_BIT`,
`VK_IMAGE_ASPECT_DEPTH_BIT` or `VK_IMAGE_ASPECT_STENCIL_BIT` if
`format` is a color, depth-only or stencil-only format, respectively.

When creating a `VkImageView`, if `image` was created with
`VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`, and the image `format` is a
[multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar), then `aspectMask` can be
set to one of the [multi-planar aspect](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar-image-aspect)
bits.

When creating a `VkImageView`, if `image` was created with an
[Android hardware
buffer external format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-external-android-hardware-buffer-external-formats), then `aspectMask` must equal
`VK_IMAGE_ASPECT_COLOR_BIT`.

If using a depth/stencil format with both depth and stencil components,
`aspectMask` must include at least one of
`VK_IMAGE_ASPECT_DEPTH_BIT` and `VK_IMAGE_ASPECT_STENCIL_BIT`, and
can include both.

When creating an image view of a depth/stencil image to be used as a
[descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors) (e.g. for sampling in the shader, or for use as
an input attachment), the `aspectMask` must only include one bit, which
selects whether the image view is used for depth reads (i.e. using a
floating-point sampler or input attachment in the shader) or stencil reads
(i.e. using an unsigned integer sampler or input attachment in the shader).
When an image view of a depth/stencil image is used as a depth/stencil
framebuffer attachment, the `aspectMask` is ignored and both depth and
stencil image subresources are used.

When the `VkImageSubresourceRange` structure is used to select a subset
of the slices of a 3D image's mip level in order to create a 2D or 2D array
image view of a 3D image created with
`VK_IMAGE_CREATE_2D_ARRAY_COMPATIBLE_BIT`, `baseArrayLayer` and
`layerCount` specify the first slice index and the number of slices to
include in the created image view.
Such an image view can be used as a framebuffer attachment that refers only
to the specified range of slices of the selected mip level.
If the [`maintenance9`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance9) feature is not enabled,
any layout transitions performed on such an attachment view during a render
pass instance still apply to the entire subresource referenced which
includes all the slices of the selected mip level.

### Valid Usage
  * 
    If `levelCount` is not `VK_REMAINING_MIP_LEVELS`, it must be
    greater than `0`
  * 
    If `layerCount` is not `VK_REMAINING_ARRAY_LAYERS`, it must be
    greater than `0`
  * 
    If `aspectMask` includes `VK_IMAGE_ASPECT_COLOR_BIT`, then it
    must not include any of the
    [multi-planar aspect mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar-image-aspect) bits
  * 
    `aspectMask` must not include
    `VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT` for any index _i_

### Valid Usage (Implicit)
*  `aspectMask` must be a valid combination of [VkImageAspectFlagBits](VkImageAspectFlagBits.md) values

## See Also

reflink:VK_VERSION_1_0, [VkHostImageLayoutTransitionInfo](VkHostImageLayoutTransitionInfo.md), tlink:VkImageAspectFlags, [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [vkCmdClearColorImage](vkCmdClearColorImage.md), [vkCmdClearDepthStencilImage](vkCmdClearDepthStencilImage.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageSubresourceRange).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkHostImageLayoutTransitionInfo](VkHostImageLayoutTransitionInfo.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkImageViewCreateInfo](VkImageViewCreateInfo.md), [vkCmdClearColorImage](vkCmdClearColorImage.md), [vkCmdClearDepthStencilImage](vkCmdClearDepthStencilImage.md).

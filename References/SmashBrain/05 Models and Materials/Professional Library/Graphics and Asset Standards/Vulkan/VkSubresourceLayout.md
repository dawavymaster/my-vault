---
title: "VkSubresourceLayout"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkSubresourceLayout

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubresourceLayout - Structure specifying subresource layout

## C Specification

Information about the layout of the image subresource is returned in a
`VkSubresourceLayout` structure:

```c
typedef struct VkSubresourceLayout {
    VkDeviceSize    offset;
    VkDeviceSize    size;
    VkDeviceSize    rowPitch;
    VkDeviceSize    arrayPitch;
    VkDeviceSize    depthPitch;
} VkSubresourceLayout;
```

## Members

  * `offset` is the byte offset from the start of the image
    or the plane
    where the image subresource begins.
  * `size` is the size in bytes of the image subresource.
    `size` includes any extra memory that is required based on
    `rowPitch`.
  * `rowPitch` describes the number of bytes between each row of texels
    in an image.
  * `arrayPitch` describes the number of bytes between each array layer
    of an image.
  * `depthPitch` describes the number of bytes between each slice of a
    3D image.

## Description

If the image is [linear](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource), then `rowPitch`,
`arrayPitch` and `depthPitch` describe the layout of the image
subresource in linear memory.
For uncompressed formats, `rowPitch` is the number of bytes between
texels with the same x coordinate in adjacent rows (y coordinates differ by
one).
`arrayPitch` is the number of bytes between texels with the same x and y
coordinate in adjacent array layers of the image (array layer values differ
by one).
`depthPitch` is the number of bytes between texels with the same x and y
coordinate in adjacent slices of a 3D image (z coordinates differ by one).
Expressed as an addressing formula, the starting byte of a texel in the
image subresource has address:

```c
address(x,y,z,layer) = layer*arrayPitch + z*depthPitch + y*rowPitch + x*elementSize + offset
```

For compressed formats, the `rowPitch` is the number of bytes between
compressed texel blocks in adjacent rows.
`arrayPitch` is the number of bytes between compressed texel blocks in
adjacent array layers.
`depthPitch` is the number of bytes between compressed texel blocks in
adjacent slices of a 3D image.

```c
address(x,y,z,layer) = layer*arrayPitch + z*depthPitch + y*rowPitch + x*compressedTexelBlockByteSize + offset;
```

The value of `arrayPitch` is undefined: for images that were not created
as arrays.
`depthPitch` is defined only for 3D images.

If the image has a
_single-plane_
color format
and its tiling is `VK_IMAGE_TILING_LINEAR`
, then the `aspectMask` member of `VkImageSubresource` must be
`VK_IMAGE_ASPECT_COLOR_BIT`.

If the image has a depth/stencil format
and its tiling is `VK_IMAGE_TILING_LINEAR`
, then `aspectMask` must be either `VK_IMAGE_ASPECT_DEPTH_BIT` or
`VK_IMAGE_ASPECT_STENCIL_BIT`.
On implementations that store depth and stencil aspects separately, querying
each of these image subresource layouts will return a different `offset`
and `size` representing the region of memory used for that aspect.
On implementations that store depth and stencil aspects interleaved, the
same `offset` and `size` are returned and represent the interleaved
memory allocation.

If the image has a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar)
and its tiling is `VK_IMAGE_TILING_LINEAR`
, then the `aspectMask` member of `VkImageSubresource` must be
`VK_IMAGE_ASPECT_PLANE_0_BIT`, `VK_IMAGE_ASPECT_PLANE_1_BIT`, or
(for 3-plane formats only) `VK_IMAGE_ASPECT_PLANE_2_BIT`.
Querying each of these image subresource layouts will return a different
`offset` and `size` representing the region of memory used for that
plane.
If the image is _disjoint_, then the `offset` is relative to the base
address of the plane.
If the image is _non-disjoint_, then the `offset` is relative to the
base address of the image.

If the image's tiling is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then
the `aspectMask` member of `VkImageSubresource` must be one of
`VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT`, where the maximum allowed
plane index _i_ is defined by the
[VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md)::`drmFormatModifierPlaneCount`
associated with the image's [VkImageCreateInfo](VkImageCreateInfo.md)::`format` and
[modifier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier).
The memory range used by the subresource is described by `offset` and
`size`.
If the image is _disjoint_, then the `offset` is relative to the base
address of the _memory plane_.
If the image is _non-disjoint_, then the `offset` is relative to the
base address of the image.
If the image is [non-linear](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource), then
`rowPitch`, `arrayPitch`, and `depthPitch` have an
implementation-dependent meaning.

## See Also

reflink:VK_VERSION_1_0, `VkDeviceSize`, [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md), `VkSubresourceLayout2`, [vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubresourceLayout).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageDrmFormatModifierExplicitCreateInfoEXT](VkImageDrmFormatModifierExplicitCreateInfoEXT.md), [vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md).

---
title: "vkGetImageSubresourceLayout"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetImageSubresourceLayout

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetImageSubresourceLayout - Retrieve information about an image subresource

## C Specification

To query the memory layout of an image subresource, call:

```c
void vkGetImageSubresourceLayout(
    VkDevice                                    device,
    VkImage                                     image,
    const VkImageSubresource*                   pSubresource,
    VkSubresourceLayout*                        pLayout);
```

## Parameters

  * `device` is the logical device that owns the image.
  * `image` is the image whose layout is being queried.
  * `pSubresource` is a pointer to a `VkImageSubresource` structure
    selecting a specific image subresource from the image.
  * `pLayout` is a pointer to a [VkSubresourceLayout](VkSubresourceLayout.md) structure in
    which the layout is returned.

## Description

If the image is [linear](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource), then the
returned layout is valid for [host access](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-device-hostaccess).

If the image's
tiling is `VK_IMAGE_TILING_LINEAR` and its
format is a [multi-planar format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-multiplanar), then
`vkGetImageSubresourceLayout` describes one
_format plane_
of the image.
If the image's tiling is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then
`vkGetImageSubresourceLayout` describes one _memory plane_ of the image.
If the image's tiling is `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT` and
the image is [non-linear](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-linear-resource), then the returned
layout has an implementation-dependent meaning; the vendor of the image's
[DRM format modifier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-drm-format-modifier) may provide
documentation that explains how to interpret the returned layout.

`vkGetImageSubresourceLayout` is invariant for the lifetime of a single
image.
However, the subresource layout of images in Android hardware buffer or QNX
Screen buffer external memory is not known until the image has been bound to
memory, so applications must not call `vkGetImageSubresourceLayout` for
such an image before it has been bound.

### Valid Usage
  * 
    `image` must have been created with `tiling` equal to
    `VK_IMAGE_TILING_LINEAR` or
    `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`

  * 
    The `aspectMask` member of `pSubresource` must only have a
    single bit set
  * 
    The `mipLevel` member of `pSubresource` must be less than the
    `mipLevels` specified in `image`
  * 
    The `arrayLayer` member of `pSubresource` must be less than the
    `arrayLayers` specified in `image`
  * 
    If `format` of the `image` is a color format
    that is not a multi-planar format,
    and `tiling` of the `image` is
    `VK_IMAGE_TILING_LINEAR` or `VK_IMAGE_TILING_OPTIMAL`, the
    `aspectMask` member of `pSubresource` must be
    `VK_IMAGE_ASPECT_COLOR_BIT`
  * 
    If `format` of the `image` has a depth component, the
    `aspectMask` member of `pSubresource` must contain
    `VK_IMAGE_ASPECT_DEPTH_BIT`
  * 
    If `format` of the `image` has a stencil component, the
    `aspectMask` member of `pSubresource` must contain
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If `format` of the `image` does not contain a stencil or
    depth component, the `aspectMask` member of `pSubresource` must
    not contain `VK_IMAGE_ASPECT_DEPTH_BIT` or
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the `tiling` of the `image` is
    `VK_IMAGE_TILING_LINEAR` and has a multi-planar format, then the `aspectMask` member of
    `pSubresource` must be a single valid
    multi-planar aspect mask bit
  * 
    If `image` was created with the
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    external memory handle type, then `image` must be bound to memory
  * 
    If the `tiling` of the `image` is
    `VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`, then the `aspectMask`
    member of `pSubresource` must be
    `VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT` and the index _i_ must
    be less than the
    [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md)::`drmFormatModifierPlaneCount`
    associated with the image's `format` and
    `VkImageDrmFormatModifierPropertiesEXT`::`drmFormatModifier`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `image` must be a valid `VkImage` handle
*  `pSubresource` must be a valid pointer to a valid `VkImageSubresource` structure
*  `pLayout` must be a valid pointer to a [VkSubresourceLayout](VkSubresourceLayout.md) structure
*  `image` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkImage`, `VkImageSubresource`, [VkSubresourceLayout](VkSubresourceLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetImageSubresourceLayout).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [VkSubresourceLayout](VkSubresourceLayout.md).

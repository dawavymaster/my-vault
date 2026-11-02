---
title: "vkGetImageSubresourceLayout2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetImageSubresourceLayout2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetImageSubresourceLayout2 - Retrieve information about an image subresource

## C Specification

To query the memory layout of an image subresource, call:

```c
void vkGetImageSubresourceLayout2(
    VkDevice                                    device,
    VkImage                                     image,
    const VkImageSubresource2*                  pSubresource,
    VkSubresourceLayout2*                       pLayout);
```

```c
void vkGetImageSubresourceLayout2KHR(
    VkDevice                                    device,
    VkImage                                     image,
    const VkImageSubresource2*                  pSubresource,
    VkSubresourceLayout2*                       pLayout);
```

```c
void vkGetImageSubresourceLayout2EXT(
    VkDevice                                    device,
    VkImage                                     image,
    const VkImageSubresource2*                  pSubresource,
    VkSubresourceLayout2*                       pLayout);
```

## Parameters

  * `device` is the logical device that owns the image.
  * `image` is the image whose layout is being queried.
  * `pSubresource` is a pointer to a `VkImageSubresource2` structure
    selecting a specific image for the image subresource.
  * `pLayout` is a pointer to a `VkSubresourceLayout2` structure in
    which the layout is returned.

## Description

`vkGetImageSubresourceLayout2` behaves similarly to
[vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md), with the ability to specify extended
inputs via chained input structures, and to return extended information via
chained output structures.

It is legal to call `vkGetImageSubresourceLayout2` with an `image`
created with `tiling` equal to `VK_IMAGE_TILING_OPTIMAL`, but the
members of `VkSubresourceLayout2`::`subresourceLayout` will have
undefined: values in this case.

**NOTE**
Structures chained from `VkImageSubresource2`::`pNext` will also be
updated when `tiling` is equal to `VK_IMAGE_TILING_OPTIMAL`.

### Valid Usage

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
*  `pSubresource` must be a valid pointer to a valid `VkImageSubresource2` structure
*  `pLayout` must be a valid pointer to a `VkSubresourceLayout2` structure
*  `image` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_EXT_host_image_copy, reflink:VK_EXT_image_compression_control, reflink:VK_KHR_maintenance5, reflink:VK_VERSION_1_4, `VkDevice`, `VkImage`, `VkImageSubresource2`, `VkSubresourceLayout2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetImageSubresourceLayout2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDrmFormatModifierPropertiesEXT](VkDrmFormatModifierPropertiesEXT.md), [vkGetImageSubresourceLayout](vkGetImageSubresourceLayout.md).

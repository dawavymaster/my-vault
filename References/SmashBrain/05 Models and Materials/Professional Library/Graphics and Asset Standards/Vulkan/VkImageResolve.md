---
title: "VkImageResolve"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkImageResolve

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageResolve - Structure specifying an image resolve operation

## C Specification

The `VkImageResolve` structure is defined as:

```c
typedef struct VkImageResolve {
    VkImageSubresourceLayers    srcSubresource;
    VkOffset3D                  srcOffset;
    VkImageSubresourceLayers    dstSubresource;
    VkOffset3D                  dstOffset;
    VkExtent3D                  extent;
} VkImageResolve;
```

## Members

  * `srcSubresource` and `dstSubresource` are
    `VkImageSubresourceLayers` structures specifying the image
    subresources of the images used for the source and destination image
    data, respectively.
    Resolve of depth/stencil images is not supported.
    [VkImageResolve2](VkImageResolve2.md) can support resolve of depth/stencil images with
    [`maintenance10`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance10) instead.
  * `srcOffset` and `dstOffset` select the initial `x`, `y`,
    and `z` offsets in texels of the sub-regions of the source and
    destination image data.
  * `extent` is the size in texels of the source image to resolve in
    `width`, `height` and `depth`.

## Description

### Valid Usage
  * 
    The `aspectMask` member of `srcSubresource` and
    `dstSubresource` must only contain `VK_IMAGE_ASPECT_COLOR_BIT`

  * 
    If neither of the `layerCount` members of `srcSubresource` or
    `dstSubresource` are `VK_REMAINING_ARRAY_LAYERS`, the
    `layerCount` member of `srcSubresource` and `dstSubresource`
    must match
  * 
    If one of the `layerCount` members of `srcSubresource` or
    `dstSubresource` is `VK_REMAINING_ARRAY_LAYERS`, the other
    member must be either `VK_REMAINING_ARRAY_LAYERS` or equal to the
    `arrayLayers` member of the [VkImageCreateInfo](VkImageCreateInfo.md) used to create
    the image minus `baseArrayLayer`

### Valid Usage (Implicit)
*  `srcSubresource` must be a valid `VkImageSubresourceLayers` structure
*  `dstSubresource` must be a valid `VkImageSubresourceLayers` structure

## See Also

reflink:VK_VERSION_1_0, `VkExtent3D`, `VkImageSubresourceLayers`, `VkOffset3D`, [vkCmdResolveImage](vkCmdResolveImage.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageResolve).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageResolve2](VkImageResolve2.md), [vkCmdResolveImage](vkCmdResolveImage.md).

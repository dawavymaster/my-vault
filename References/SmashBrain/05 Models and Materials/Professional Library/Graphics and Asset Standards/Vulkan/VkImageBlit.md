---
title: "VkImageBlit"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkImageBlit

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImageBlit - Structure specifying an image blit operation

## C Specification

The `VkImageBlit` structure is defined as:

```c
typedef struct VkImageBlit {
    VkImageSubresourceLayers    srcSubresource;
    VkOffset3D                  srcOffsets[2];
    VkImageSubresourceLayers    dstSubresource;
    VkOffset3D                  dstOffsets[2];
} VkImageBlit;
```

## Members

  * `srcSubresource` is the subresource to blit from.
  * `srcOffsets` is a pointer to an array of two `VkOffset3D`
    structures specifying the bounds of the source region within
    `srcSubresource`.
  * `dstSubresource` is the subresource to blit into.
  * `dstOffsets` is a pointer to an array of two `VkOffset3D`
    structures specifying the bounds of the destination region within
    `dstSubresource`.

## Description

For each element of the `pRegions` array, a blit operation is performed
for the specified source and destination regions.

### Valid Usage

  * 
    The `aspectMask` member of `srcSubresource` and
    `dstSubresource` must match
  * 
    If neither of the `layerCount` members of `srcSubresource` or
    `dstSubresource` are `VK_REMAINING_ARRAY_LAYERS`, the
    `layerCount` members of `srcSubresource` and
    `dstSubresource` must match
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

reflink:VK_VERSION_1_0, `VkImageSubresourceLayers`, `VkOffset3D`, [vkCmdBlitImage](vkCmdBlitImage.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImageBlit).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageCreateInfo](VkImageCreateInfo.md), [vkCmdBlitImage](vkCmdBlitImage.md).

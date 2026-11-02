---
title: "VkRenderingFragmentShadingRateAttachmentInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkRenderingFragmentShadingRateAttachmentInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkRenderingFragmentShadingRateAttachmentInfoKHR - Structure specifying fragment shading rate attachment information

## C Specification

The `VkRenderingFragmentShadingRateAttachmentInfoKHR` structure is
defined as:

```c
typedef struct VkRenderingFragmentShadingRateAttachmentInfoKHR {
    VkStructureType    sType;
    const void*        pNext;
    VkImageView        imageView;
    VkImageLayout      imageLayout;
    VkExtent2D         shadingRateAttachmentTexelSize;
} VkRenderingFragmentShadingRateAttachmentInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `imageView` is the image view that will be used as a fragment
    shading rate attachment.
  * `imageLayout` is the layout that `imageView` will be in during
    rendering.
  * `shadingRateAttachmentTexelSize` specifies the number of pixels
    corresponding to each texel in `imageView`.

## Description

This structure can be included in the `pNext` chain of
[VkRenderingInfo](VkRenderingInfo.md) to define a
[fragment shading rate
attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#primsrast-fragment-shading-rate-attachment).
If `imageView` is dlink:VK_NULL_HANDLE, or if this structure is not
specified, the implementation behaves as if a valid shading rate attachment
was specified with all texels specifying a single pixel per fragment.

### Valid Usage
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, `imageLayout` must
    be `VK_IMAGE_LAYOUT_GENERAL` or
    `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR`
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, it must have been
    created with the
    `VK_IMAGE_USAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR` usage flag
    set
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE,
    `shadingRateAttachmentTexelSize`.width must be a power of two value
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE,
    `shadingRateAttachmentTexelSize`.width must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSize`.width](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSize)
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE,
    `shadingRateAttachmentTexelSize`.width must be greater than or
    equal to [`minFragmentShadingRateAttachmentTexelSize`.width](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minFragmentShadingRateAttachmentTexelSize)
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE,
    `shadingRateAttachmentTexelSize`.height must be a power of two
    value
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE,
    `shadingRateAttachmentTexelSize`.height must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSize`.height](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSize)
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE,
    `shadingRateAttachmentTexelSize`.height must be greater than or
    equal to [`minFragmentShadingRateAttachmentTexelSize`.height](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minFragmentShadingRateAttachmentTexelSize)
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, the quotient of
    `shadingRateAttachmentTexelSize`.width and
    `shadingRateAttachmentTexelSize`.height must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSizeAspectRatio`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSizeAspectRatio)
  * 
    If `imageView` is not dlink:VK_NULL_HANDLE, the quotient of
    `shadingRateAttachmentTexelSize`.height and
    `shadingRateAttachmentTexelSize`.width must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSizeAspectRatio`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSizeAspectRatio)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_RENDERING_FRAGMENT_SHADING_RATE_ATTACHMENT_INFO_KHR`
*  If `imageView` is not dlink:VK_NULL_HANDLE, `imageView` must be a valid `VkImageView` handle
*  `imageLayout` must be a valid [VkImageLayout](VkImageLayout.md) value

### Structure Chaining
Extends the structure::
  * [VkRenderingInfo](VkRenderingInfo.md)

## See Also

reflink:VK_KHR_dynamic_rendering, reflink:VK_KHR_fragment_shading_rate, reflink:VK_VERSION_1_3, `VkExtent2D`, [VkImageLayout](VkImageLayout.md), `VkImageView`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkRenderingFragmentShadingRateAttachmentInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageLayout](VkImageLayout.md), [VkRenderingInfo](VkRenderingInfo.md), [VkStructureType](VkStructureType.md).

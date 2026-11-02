---
title: "VkFragmentShadingRateAttachmentInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkFragmentShadingRateAttachmentInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkFragmentShadingRateAttachmentInfoKHR - Structure specifying a fragment shading rate attachment for a subpass

## C Specification

The `VkFragmentShadingRateAttachmentInfoKHR` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4 and `VK_KHR_dynamic_rendering_local_read`. See Legacy Functionality for more information.

```c
typedef struct VkFragmentShadingRateAttachmentInfoKHR {
    VkStructureType                  sType;
    const void*                      pNext;
    const VkAttachmentReference2*    pFragmentShadingRateAttachment;
    VkExtent2D                       shadingRateAttachmentTexelSize;
} VkFragmentShadingRateAttachmentInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pFragmentShadingRateAttachment` is `NULL` or a pointer to a
    [VkAttachmentReference2](VkAttachmentReference2.md) structure defining the fragment shading
    rate attachment for this subpass.
  * `shadingRateAttachmentTexelSize` specifies the size of the portion
    of the framebuffer corresponding to each texel in
    `pFragmentShadingRateAttachment`.

## Description

If no shading rate attachment is specified, or if this structure is not
specified, the implementation behaves as if a valid shading rate attachment
was specified with all texels specifying a single pixel per fragment.

### Valid Usage
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`, its
    `layout` member must be equal to `VK_IMAGE_LAYOUT_GENERAL` or
    `VK_IMAGE_LAYOUT_FRAGMENT_SHADING_RATE_ATTACHMENT_OPTIMAL_KHR`
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`,
    `shadingRateAttachmentTexelSize`.width must be a power of two value
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`,
    `shadingRateAttachmentTexelSize`.width must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSize`.width](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSize)
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`,
    `shadingRateAttachmentTexelSize`.width must be greater than or
    equal to [`minFragmentShadingRateAttachmentTexelSize`.width](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minFragmentShadingRateAttachmentTexelSize)
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`,
    `shadingRateAttachmentTexelSize`.height must be a power of two
    value
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`,
    `shadingRateAttachmentTexelSize`.height must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSize`.height](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSize)
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`,
    `shadingRateAttachmentTexelSize`.height must be greater than or
    equal to [`minFragmentShadingRateAttachmentTexelSize`.height](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-minFragmentShadingRateAttachmentTexelSize)
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`, the quotient
    of `shadingRateAttachmentTexelSize`.width and
    `shadingRateAttachmentTexelSize`.height must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSizeAspectRatio`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSizeAspectRatio)
  * 
    If `pFragmentShadingRateAttachment` is not `NULL` and its
    `attachment` member is not `VK_ATTACHMENT_UNUSED`, the quotient
    of `shadingRateAttachmentTexelSize`.height and
    `shadingRateAttachmentTexelSize`.width must be less than or equal
    to [`maxFragmentShadingRateAttachmentTexelSizeAspectRatio`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxFragmentShadingRateAttachmentTexelSizeAspectRatio)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_FRAGMENT_SHADING_RATE_ATTACHMENT_INFO_KHR`
*  If `pFragmentShadingRateAttachment` is not `NULL`, `pFragmentShadingRateAttachment` must be a valid pointer to a valid [VkAttachmentReference2](VkAttachmentReference2.md) structure

### Structure Chaining
Extends the structure::
  * [VkSubpassDescription2](VkSubpassDescription2.md)

## See Also

reflink:VK_KHR_fragment_shading_rate, [VkAttachmentReference2](VkAttachmentReference2.md), `VkExtent2D`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFragmentShadingRateAttachmentInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentReference2](VkAttachmentReference2.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md).

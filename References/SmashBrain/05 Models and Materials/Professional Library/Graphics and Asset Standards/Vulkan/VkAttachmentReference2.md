---
title: "VkAttachmentReference2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkAttachmentReference2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkAttachmentReference2 - Structure specifying an attachment reference

## C Specification

The `VkAttachmentReference2` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkAttachmentReference2 {
    VkStructureType       sType;
    const void*           pNext;
    uint32_t              attachment;
    VkImageLayout         layout;
    VkImageAspectFlags    aspectMask;
} VkAttachmentReference2;
```

```c
typedef VkAttachmentReference2 VkAttachmentReference2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `attachment` is either an integer value identifying an attachment at
    the corresponding index in
    [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md)::`pAttachments`, or
    `VK_ATTACHMENT_UNUSED` to signify that this attachment is not used.
  * `layout` is a [VkImageLayout](VkImageLayout.md) value specifying the layout the
    attachment uses during the subpass.
  * `aspectMask` is a mask of which aspect(s) can be accessed within
    the specified subpass as an input attachment.

## Description

Parameters defined by this structure with the same name as those in
`VkAttachmentReference` have the identical effect to those parameters.

`aspectMask` is ignored when this structure is used to describe anything
other than an input attachment reference.

If the [`separateDepthStencilLayouts`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-separateDepthStencilLayouts) feature is enabled, and `attachment`
has a depth/stencil format, `layout` can be set to a layout that only
specifies the layout of the depth aspect.

If `layout` only specifies the layout of the depth aspect of the
attachment, the layout of the stencil aspect is specified by the
`stencilLayout` member of a `VkAttachmentReferenceStencilLayout`
structure included in the `pNext` chain.
Otherwise, `layout` describes the layout for all relevant image aspects.

### Valid Usage

  * 
    If `attachment` is not `VK_ATTACHMENT_UNUSED`, `layout`
    must not be `VK_IMAGE_LAYOUT_UNDEFINED`,
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT`,
    `VK_IMAGE_LAYOUT_PREINITIALIZED`, or
    `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR`
  * 
    If the `separateDepthStencilLayouts` feature is not enabled, and
    `attachment` is not `VK_ATTACHMENT_UNUSED`, `layout` must
    not be `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `synchronization2` feature is
    not enabled, `layout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` or
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If the `attachmentFeedbackLoopLayout` feature is not enabled,
    `layout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT`
  * 
    If the `dynamicRenderingLocalRead` feature is not enabled, `layout`
    must not be `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ATTACHMENT_REFERENCE_2`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkAttachmentReferenceStencilLayout`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `layout` must be a valid [VkImageLayout](VkImageLayout.md) value

## See Also

reflink:VK_KHR_create_renderpass2, reflink:VK_VERSION_1_2, [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md), tlink:VkImageAspectFlags, [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md), [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAttachmentReference2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFragmentShadingRateAttachmentInfoKHR](VkFragmentShadingRateAttachmentInfoKHR.md), [VkImageLayout](VkImageLayout.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkStructureType](VkStructureType.md), [VkSubpassDescription2](VkSubpassDescription2.md), [VkSubpassDescriptionDepthStencilResolve](VkSubpassDescriptionDepthStencilResolve.md).

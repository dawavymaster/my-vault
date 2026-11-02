---
title: "VkAttachmentDescriptionStencilLayout"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkAttachmentDescriptionStencilLayout

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkAttachmentDescriptionStencilLayout - Structure specifying an attachment description

## C Specification

The `VkAttachmentDescriptionStencilLayout` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkAttachmentDescriptionStencilLayout {
    VkStructureType    sType;
    void*              pNext;
    VkImageLayout      stencilInitialLayout;
    VkImageLayout      stencilFinalLayout;
} VkAttachmentDescriptionStencilLayout;
```

```c
typedef VkAttachmentDescriptionStencilLayout VkAttachmentDescriptionStencilLayoutKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stencilInitialLayout` is the layout the stencil aspect of the
    attachment image subresource will be in when a render pass instance
    begins.
  * `stencilFinalLayout` is the layout the stencil aspect of the
    attachment image subresource will be transitioned to when a render pass
    instance ends.

## Description

### Valid Usage
  * 
    `stencilInitialLayout` must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    `stencilFinalLayout` must not be
    `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    `stencilFinalLayout` must not be `VK_IMAGE_LAYOUT_UNDEFINED` or
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT` or
    `VK_IMAGE_LAYOUT_PREINITIALIZED`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ATTACHMENT_DESCRIPTION_STENCIL_LAYOUT`
*  `stencilInitialLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `stencilFinalLayout` must be a valid [VkImageLayout](VkImageLayout.md) value

### Structure Chaining
Extends the structure::
  * [VkAttachmentDescription2](VkAttachmentDescription2.md)

## See Also

reflink:VK_KHR_separate_depth_stencil_layouts, reflink:VK_VERSION_1_2, [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAttachmentDescriptionStencilLayout).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkImageLayout](VkImageLayout.md), [VkStructureType](VkStructureType.md).

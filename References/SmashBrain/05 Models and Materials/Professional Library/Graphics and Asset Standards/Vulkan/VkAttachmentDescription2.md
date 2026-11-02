---
title: "VkAttachmentDescription2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkAttachmentDescription2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkAttachmentDescription2 - Structure specifying an attachment description

## C Specification

The `VkAttachmentDescription2` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkAttachmentDescription2 {
    VkStructureType                 sType;
    const void*                     pNext;
    VkAttachmentDescriptionFlags    flags;
    VkFormat                        format;
    VkSampleCountFlagBits           samples;
    VkAttachmentLoadOp              loadOp;
    VkAttachmentStoreOp             storeOp;
    VkAttachmentLoadOp              stencilLoadOp;
    VkAttachmentStoreOp             stencilStoreOp;
    VkImageLayout                   initialLayout;
    VkImageLayout                   finalLayout;
} VkAttachmentDescription2;
```

```c
typedef VkAttachmentDescription2 VkAttachmentDescription2KHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkAttachmentDescriptionFlagBits`
    specifying additional properties of the attachment.
  * `format` is a [VkFormat](VkFormat.md) value specifying the format of the
    image that will be used for the attachment.
  * `samples` is a [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value specifying the
    number of samples of the image.
  * `loadOp` is a [VkAttachmentLoadOp](VkAttachmentLoadOp.md) value specifying how the
    contents of color and depth components of the attachment are treated at
    the beginning of the subpass where it is first used.
  * `storeOp` is a [VkAttachmentStoreOp](VkAttachmentStoreOp.md) value specifying how the
    contents of color and depth components of the attachment are treated at
    the end of the subpass where it is last used.
  * `stencilLoadOp` is a [VkAttachmentLoadOp](VkAttachmentLoadOp.md) value specifying how
    the contents of stencil components of the attachment are treated at the
    beginning of the subpass where it is first used.
  * `stencilStoreOp` is a [VkAttachmentStoreOp](VkAttachmentStoreOp.md) value specifying how
    the contents of stencil components of the attachment are treated at the
    end of the last subpass where it is used.
  * `initialLayout` is the layout the attachment image subresource will
    be in when a render pass instance begins.
  * `finalLayout` is the layout the attachment image subresource will be
    transitioned to when a render pass instance ends.

## Description

Parameters defined by this structure with the same name as those in
[VkAttachmentDescription](VkAttachmentDescription.md) have the identical effect to those parameters.

If the [`separateDepthStencilLayouts`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-separateDepthStencilLayouts) feature is enabled, and `format` is
a depth/stencil format, `initialLayout` and `finalLayout` can be
set to a layout that only specifies the layout of the depth aspect.

If the `pNext` chain includes a
[VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure, then the
`stencilInitialLayout` and `stencilFinalLayout` members specify the
initial and final layouts of the stencil aspect of a depth/stencil format,
and `initialLayout` and `finalLayout` only apply to the depth
aspect.
For depth-only formats, the [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md)
structure is ignored.
For stencil-only formats, the initial and final layouts of the stencil
aspect are taken from the [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md)
structure if present, or `initialLayout` and `finalLayout` if not
present.

If `format` is a depth/stencil format, and either `initialLayout` or
`finalLayout` does not specify a layout for the stencil aspect, then the
application must specify the initial and final layouts of the stencil
aspect by including a [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure
in the `pNext` chain.

`loadOp` and `storeOp` are ignored for fragment shading rate
attachments.
No access to the shading rate attachment is performed in `loadOp` and
`storeOp`.
Instead, access to
`VK_ACCESS_FRAGMENT_SHADING_RATE_ATTACHMENT_READ_BIT_KHR` is performed
as fragments are rasterized.

### Valid Usage

  * 
    If `format` includes a color or depth component and `loadOp` is
    `VK_ATTACHMENT_LOAD_OP_LOAD`, then `initialLayout` must not be
    `VK_IMAGE_LAYOUT_UNDEFINED`
  * 
    `finalLayout` must not be `VK_IMAGE_LAYOUT_UNDEFINED` or
`VK_IMAGE_LAYOUT_ZERO_INITIALIZED_EXT` or
    `VK_IMAGE_LAYOUT_PREINITIALIZED`
  * 
    If `format` is a color format, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format, `initialLayout` must not
    be `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`
  * 
    If `format` is a color format, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format, `finalLayout` must not
    be `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`
  * 
    If `format` is a color format, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    If `format` is a color format, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_STENCIL_READ_ONLY_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_STENCIL_ATTACHMENT_OPTIMAL`
  * 
    If the `separateDepthStencilLayouts` feature is not enabled,
    `initialLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `separateDepthStencilLayouts` feature is not enabled,
    `finalLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a color format, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a color format, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL`,
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`,
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL`, or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format which includes both depth and
    stencil components, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format which includes both depth and
    stencil components, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format which includes only the depth
    component, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format which includes only the depth
    component, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_STENCIL_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_STENCIL_READ_ONLY_OPTIMAL`
  * 
    If the `synchronization2` feature is
    not enabled, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` or
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_OPTIMAL_KHR` or
    `VK_IMAGE_LAYOUT_READ_ONLY_OPTIMAL_KHR`
  * 
    If the `attachmentFeedbackLoopLayout` feature is not enabled,
    `initialLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT`
  * 
    If the `attachmentFeedbackLoopLayout` feature is not enabled,
    `finalLayout` must not be
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT`
  * 
    If the `dynamicRenderingLocalRead` feature is not enabled,
    `initialLayout` must not be
    `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`
  * 
    If the `dynamicRenderingLocalRead` feature is not enabled,
    `finalLayout` must not be
    `VK_IMAGE_LAYOUT_RENDERING_LOCAL_READ`
  * 
    If `flags` includes
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR`,
    `flags` must not include
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`
  * 
    If `flags` includes
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR`
    or
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    `resolveSrgbFormatSupportsTransferFunctionControl`
    must be `VK_TRUE`
  * 
    If `flags` includes
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR`
    or
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    `maintenance10` must be enabled
  * 
    If `flags` includes
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR`
    or
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    `format` must use sRGB encoding
  * 
    If `flags` includes
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_SKIP_TRANSFER_FUNCTION_BIT_KHR`
    or
    `VK_ATTACHMENT_DESCRIPTION_RESOLVE_ENABLE_TRANSFER_FUNCTION_BIT_KHR`,
    `samples` must be `VK_SAMPLE_COUNT_1_BIT`
  * 
    If
    the `pNext` chain does not include a
    [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure,
    `format` includes a stencil component, and `stencilLoadOp` is
    `VK_ATTACHMENT_LOAD_OP_LOAD`, then `initialLayout` must not be
    `VK_IMAGE_LAYOUT_UNDEFINED`
  * 
    If the `pNext` chain includes a
    [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure, `format`
    includes a stencil component, and `stencilLoadOp` is
    `VK_ATTACHMENT_LOAD_OP_LOAD`, then
    [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md)::`stencilInitialLayout`
    must not be `VK_IMAGE_LAYOUT_UNDEFINED`
  * 
    If `format` is a depth/stencil format which includes both depth and
    stencil components, and `initialLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`, the `pNext` chain
    must include a [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure
  * 
    If `format` is a depth/stencil format which includes both depth and
    stencil components, and `finalLayout` is
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`, the `pNext` chain
    must include a [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure
  * 
    If the `pNext` chain does not include a
    [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure and `format`
    only includes a stencil component, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    If the `pNext` chain does not include a
    [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md) structure and `format`
    only includes a stencil component, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    If the [`externalFormatResolve`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-externalFormatResolve)
    feature is not enabled,
    `format` must not be `VK_FORMAT_UNDEFINED`
  * 
    If `format` is `VK_FORMAT_UNDEFINED`, there must be a
    [VkExternalFormatANDROID](VkExternalFormatANDROID.md) structure in the `pNext` chain with a
    `externalFormat` that is not equal to `0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ATTACHMENT_DESCRIPTION_2`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), or [VkExternalFormatOHOS](VkExternalFormatOHOS.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkAttachmentDescriptionFlagBits` values
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `samples` must be a valid [VkSampleCountFlagBits](VkSampleCountFlagBits.md) value
*  `loadOp` must be a valid [VkAttachmentLoadOp](VkAttachmentLoadOp.md) value
*  `storeOp` must be a valid [VkAttachmentStoreOp](VkAttachmentStoreOp.md) value
*  `stencilLoadOp` must be a valid [VkAttachmentLoadOp](VkAttachmentLoadOp.md) value
*  `stencilStoreOp` must be a valid [VkAttachmentStoreOp](VkAttachmentStoreOp.md) value
*  `initialLayout` must be a valid [VkImageLayout](VkImageLayout.md) value
*  `finalLayout` must be a valid [VkImageLayout](VkImageLayout.md) value

## See Also

reflink:VK_KHR_create_renderpass2, reflink:VK_VERSION_1_2, tlink:VkAttachmentDescriptionFlags, [VkAttachmentLoadOp](VkAttachmentLoadOp.md), [VkAttachmentStoreOp](VkAttachmentStoreOp.md), [VkFormat](VkFormat.md), [VkImageLayout](VkImageLayout.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAttachmentDescription2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescriptionStencilLayout](VkAttachmentDescriptionStencilLayout.md), [VkAttachmentLoadOp](VkAttachmentLoadOp.md), [VkAttachmentStoreOp](VkAttachmentStoreOp.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkExternalFormatOHOS](VkExternalFormatOHOS.md), [VkFormat](VkFormat.md), [VkImageLayout](VkImageLayout.md), [VkRenderPassCreateInfo2](VkRenderPassCreateInfo2.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md), [VkStructureType](VkStructureType.md).

---
title: "VkAttachmentDescription"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkAttachmentDescription

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAttachmentDescription - Structure specifying an attachment description

## C Specification

The `VkAttachmentDescription` structure is defined as:

WARNING: This functionality is superseded by VkAttachmentDescription2. See Legacy Functionality for more information.

```c
typedef struct VkAttachmentDescription {
    VkAttachmentDescriptionFlags    flags;
    VkFormat                        format;
    VkSampleCountFlagBits           samples;
    VkAttachmentLoadOp              loadOp;
    VkAttachmentStoreOp             storeOp;
    VkAttachmentLoadOp              stencilLoadOp;
    VkAttachmentStoreOp             stencilStoreOp;
    VkImageLayout                   initialLayout;
    VkImageLayout                   finalLayout;
} VkAttachmentDescription;
```

## Members

  * `flags` is a bitmask of `VkAttachmentDescriptionFlagBits`
    specifying additional properties of the attachment.
  * `format` is a [VkFormat](VkFormat.md) value specifying the format of the
    image view that will be used for the attachment.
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

If the attachment uses a color format, then `loadOp` and `storeOp`
are used, and `stencilLoadOp` and `stencilStoreOp` are ignored.
If the format has depth and/or stencil components, `loadOp` and
`storeOp` apply only to the depth data, while `stencilLoadOp` and
`stencilStoreOp` define how the stencil data is handled.
`loadOp` and `stencilLoadOp` define the
[load operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-load-operations) for the attachment.
`storeOp` and `stencilStoreOp` define the
[store operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-store-operations) for the attachment.
If an attachment is not used by any subpass, `loadOp`, `storeOp`,
`stencilStoreOp`, and `stencilLoadOp` will be ignored for that
attachment, and no load or store ops will be performed.
However, any transition specified by `initialLayout` and
`finalLayout` will still be executed.

If `flags` includes `VK_ATTACHMENT_DESCRIPTION_MAY_ALIAS_BIT`, then
the attachment is treated as if it shares physical memory with another
attachment in the same render pass.
This information limits the ability of the implementation to reorder certain
operations (like layout transitions and the `loadOp`) such that it is
not improperly reordered against other uses of the same physical memory via
a different attachment.
This is described in more detail below.

If a render pass uses multiple attachments that alias the same device
memory, those attachments must each include the
`VK_ATTACHMENT_DESCRIPTION_MAY_ALIAS_BIT` bit in their attachment
description flags.
Attachments aliasing the same memory occurs in multiple ways:

  * Multiple attachments being assigned the same image view as part of
    framebuffer creation.
  * Attachments using distinct image views that correspond to the same image
    subresource of an image.
  * Attachments using views of distinct image subresources which are bound
    to overlapping memory ranges.

**NOTE**
Render passes must include subpass dependencies (either directly or via a
subpass dependency chain) between any two subpasses that operate on the same
attachment or aliasing attachments and those subpass dependencies must
include execution and memory dependencies separating uses of the aliases, if
at least one of those subpasses writes to one of the aliases.
These dependencies must not include the `VK_DEPENDENCY_BY_REGION_BIT`
if the aliases are views of distinct image subresources which overlap in
memory.

Multiple attachments that alias the same memory must not be used in a
single subpass.
A given attachment index must not be used multiple times in a single
subpass, with one exception: two subpass attachments can use the same
attachment index if at least one use is as an input attachment and neither
use is as a resolve or preserve attachment.
In other words, the same view can be used simultaneously as an input and
color or depth/stencil attachment, but must not be used as multiple color
or depth/stencil attachments nor as resolve or preserve attachments.

If a set of attachments alias each other, then all except the first to be
used in the render pass must use an `initialLayout` of
`VK_IMAGE_LAYOUT_UNDEFINED`, since the earlier uses of the other aliases
make their contents undefined:.
Once an alias has been used and a different alias has been used after it,
the first alias must not be used in any later subpasses.
However, an application can assign the same image view to multiple aliasing
attachment indices, which allows that image view to be used multiple times
even if other aliases are used in between.

**NOTE**
Once an attachment needs the `VK_ATTACHMENT_DESCRIPTION_MAY_ALIAS_BIT`
bit, there should be no additional cost of introducing additional aliases,
and using these additional aliases may allow more efficient clearing of the
attachments on multiple uses via `VK_ATTACHMENT_LOAD_OP_CLEAR`.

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
    `format` must not be VK_FORMAT_UNDEFINED
  * 
    If `format` includes a stencil component and `stencilLoadOp` is
    `VK_ATTACHMENT_LOAD_OP_LOAD`, then `initialLayout` must not be
    `VK_IMAGE_LAYOUT_UNDEFINED`
  * 
    If `format` is a depth/stencil format which includes only the
    stencil component, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format which includes only the
    stencil component, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format which includes both depth and
    stencil components, `initialLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`
  * 
    If `format` is a depth/stencil format which includes both depth and
    stencil components, `finalLayout` must not be
    `VK_IMAGE_LAYOUT_DEPTH_ATTACHMENT_OPTIMAL` or
    `VK_IMAGE_LAYOUT_DEPTH_READ_ONLY_OPTIMAL`

### Valid Usage (Implicit)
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

reflink:VK_VERSION_1_0, tlink:VkAttachmentDescriptionFlags, [VkAttachmentLoadOp](VkAttachmentLoadOp.md), [VkAttachmentStoreOp](VkAttachmentStoreOp.md), [VkFormat](VkFormat.md), [VkImageLayout](VkImageLayout.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAttachmentDescription).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkAttachmentLoadOp](VkAttachmentLoadOp.md), [VkAttachmentStoreOp](VkAttachmentStoreOp.md), [VkFormat](VkFormat.md), [VkImageLayout](VkImageLayout.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkSampleCountFlagBits](VkSampleCountFlagBits.md).

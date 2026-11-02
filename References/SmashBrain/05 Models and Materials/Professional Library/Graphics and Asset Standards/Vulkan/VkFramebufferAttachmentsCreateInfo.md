---
title: "VkFramebufferAttachmentsCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkFramebufferAttachmentsCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkFramebufferAttachmentsCreateInfo - Structure specifying parameters of images that will be used with a framebuffer

## C Specification

The `VkFramebufferAttachmentsCreateInfo` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkFramebufferAttachmentsCreateInfo {
    VkStructureType                            sType;
    const void*                                pNext;
    uint32_t                                   attachmentImageInfoCount;
    const VkFramebufferAttachmentImageInfo*    pAttachmentImageInfos;
} VkFramebufferAttachmentsCreateInfo;
```

```c
typedef VkFramebufferAttachmentsCreateInfo VkFramebufferAttachmentsCreateInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `attachmentImageInfoCount` is the number of attachments being
    described.
  * `pAttachmentImageInfos` is a pointer to an array of
    [VkFramebufferAttachmentImageInfo](VkFramebufferAttachmentImageInfo.md) structures, each structure
    describing a number of parameters of the corresponding attachment in a
    render pass instance.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_FRAMEBUFFER_ATTACHMENTS_CREATE_INFO`
*  If `attachmentImageInfoCount` is not `0`, `pAttachmentImageInfos` must be a valid pointer to an array of `attachmentImageInfoCount` valid [VkFramebufferAttachmentImageInfo](VkFramebufferAttachmentImageInfo.md) structures

### Structure Chaining
Extends the structure::
  * [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md)

## See Also

reflink:VK_KHR_imageless_framebuffer, reflink:VK_VERSION_1_2, [VkFramebufferAttachmentImageInfo](VkFramebufferAttachmentImageInfo.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFramebufferAttachmentsCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFramebufferAttachmentImageInfo](VkFramebufferAttachmentImageInfo.md), [VkFramebufferCreateInfo](VkFramebufferCreateInfo.md), [VkStructureType](VkStructureType.md).

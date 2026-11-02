---
title: "VkInputAttachmentAspectReference"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkInputAttachmentAspectReference

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkInputAttachmentAspectReference - Structure specifying a subpass/input attachment pair and an aspect mask that can be read.

## C Specification

The `VkInputAttachmentAspectReference` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.2. See Legacy Functionality for more information.

```c
typedef struct VkInputAttachmentAspectReference {
    uint32_t              subpass;
    uint32_t              inputAttachmentIndex;
    VkImageAspectFlags    aspectMask;
} VkInputAttachmentAspectReference;
```

```c
typedef VkInputAttachmentAspectReference VkInputAttachmentAspectReferenceKHR;

```

## Members

  * `subpass` is an index into the `pSubpasses` array of the parent
    [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md) structure.
  * `inputAttachmentIndex` is an index into the `pInputAttachments`
    of the specified subpass.
  * `aspectMask` is a mask of which aspect(s) can be accessed within
    the specified subpass.

## Description

This structure specifies an aspect mask for a specific input attachment of a
specific subpass in the render pass.

`subpass` and `inputAttachmentIndex` index into the render pass as:

```c
pCreateInfo->pSubpasses[subpass].pInputAttachments[inputAttachmentIndex]
```

### Valid Usage
  * 
    `aspectMask` must not include `VK_IMAGE_ASPECT_METADATA_BIT`
  * 
    `aspectMask` must not include
    `VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT` for any index _i_

### Valid Usage (Implicit)
*  `aspectMask` must be a valid combination of [VkImageAspectFlagBits](VkImageAspectFlagBits.md) values

## See Also

reflink:VK_KHR_maintenance2, reflink:VK_VERSION_1_1, tlink:VkImageAspectFlags, [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkInputAttachmentAspectReference).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [VkRenderPassCreateInfo](VkRenderPassCreateInfo.md), [VkRenderPassInputAttachmentAspectCreateInfo](VkRenderPassInputAttachmentAspectCreateInfo.md).

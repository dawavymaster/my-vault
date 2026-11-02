---
title: "VkFramebufferAttachmentImageInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkFramebufferAttachmentImageInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkFramebufferAttachmentImageInfo - Structure specifying parameters of an image that will be used with a framebuffer

## C Specification

The `VkFramebufferAttachmentImageInfo` structure is defined as:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef struct VkFramebufferAttachmentImageInfo {
    VkStructureType       sType;
    const void*           pNext;
    VkImageCreateFlags    flags;
    VkImageUsageFlags     usage;
    uint32_t              width;
    uint32_t              height;
    uint32_t              layerCount;
    uint32_t              viewFormatCount;
    const VkFormat*       pViewFormats;
} VkFramebufferAttachmentImageInfo;
```

```c
typedef VkFramebufferAttachmentImageInfo VkFramebufferAttachmentImageInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkImageCreateFlagBits](VkImageCreateFlagBits.md), matching the
    value of [VkImageCreateInfo](VkImageCreateInfo.md)::`flags` used to create an image
    that will be used with this framebuffer.
  * `usage` is a bitmask of [VkImageUsageFlagBits](VkImageUsageFlagBits.md), matching the
    value of [VkImageCreateInfo](VkImageCreateInfo.md)::`usage` used to create an image
    used with this framebuffer.
  * `width` is the width of the image view used for rendering.
  * `height` is the height of the image view used for rendering.
  * `layerCount` is the number of array layers of the image view used
    for rendering.
  * `viewFormatCount` is the number of entries in the `pViewFormats`
    array, matching the value of
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`viewFormatCount` used to create
    an image used with this framebuffer.
  * `pViewFormats` is a pointer to an array of [VkFormat](VkFormat.md) values
    specifying all of the formats which can be used when creating views of
    the image, matching the value of
    [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md)::`pViewFormats` used to create an
    image used with this framebuffer.

## Description

`flags` defines the [effective create
flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-effective-flags) for the image.
If the `pNext` chain includes a [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)
structure, `flags` is ignored, and the effective create flags are
defined by [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md)::`flags`.

`usage` defines the [effective usage
flags](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-effective-flags) for the image.
If the `pNext` chain includes a [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
structure, `usage` is ignored, and the effective usage flags are defined
by [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)::`flags`.

Images that can be used with the framebuffer when beginning a render pass,
as specified by `VkRenderPassAttachmentBeginInfo`, must be created with
parameters that are identical to those specified here.

### Valid Usage
  * 
    If `viewFormatCount` is not 0,
    and the render pass is not being used with an external format resolve
    attachment,
    each element of `pViewFormats` must not be
    `VK_FORMAT_UNDEFINED`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_FRAMEBUFFER_ATTACHMENT_IMAGE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md) or [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkImageCreateFlagBits](VkImageCreateFlagBits.md) values
*  `usage` must be a valid combination of [VkImageUsageFlagBits](VkImageUsageFlagBits.md) values
*  If `viewFormatCount` is not `0`, `pViewFormats` must be a valid pointer to an array of `viewFormatCount` valid [VkFormat](VkFormat.md) values

## See Also

reflink:VK_KHR_imageless_framebuffer, reflink:VK_VERSION_1_2, [VkFormat](VkFormat.md), [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md), tlink:VkImageCreateFlags, tlink:VkImageUsageFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkFramebufferAttachmentImageInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkFramebufferAttachmentsCreateInfo](VkFramebufferAttachmentsCreateInfo.md), [VkImageCreateFlagBits](VkImageCreateFlagBits.md), [VkImageCreateFlags2CreateInfoKHR](VkImageCreateFlags2CreateInfoKHR.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImageFormatListCreateInfo](VkImageFormatListCreateInfo.md), [VkImageUsageFlagBits](VkImageUsageFlagBits.md), [VkImageUsageFlags2CreateInfoKHR](VkImageUsageFlags2CreateInfoKHR.md), [VkStructureType](VkStructureType.md).

---
title: "VkClearAttachment"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc"
license: "CC-BY-4.0"
---

# VkClearAttachment

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/clears.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkClearAttachment - Structure specifying a clear attachment

## C Specification

The `VkClearAttachment` structure is defined as:

```c
typedef struct VkClearAttachment {
    VkImageAspectFlags    aspectMask;
    uint32_t              colorAttachment;
    VkClearValue          clearValue;
} VkClearAttachment;
```

## Members

  * `aspectMask` is a mask selecting the color, depth and/or stencil
    aspects of the attachment to be cleared.
  * `colorAttachment` is only meaningful if
    `VK_IMAGE_ASPECT_COLOR_BIT` is set in `aspectMask`, in which
    case it is an index into the bound color attachments.
  * `clearValue` is the color or depth/stencil value to clear the
    attachment to, as described in [Clear Values](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#clears-values) below.

## Description

### Valid Usage
  * 
    If `aspectMask` includes `VK_IMAGE_ASPECT_COLOR_BIT`, it must
    not include `VK_IMAGE_ASPECT_DEPTH_BIT` or
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    `aspectMask` must not include `VK_IMAGE_ASPECT_METADATA_BIT`
  * 
    `aspectMask` must not include
    `VK_IMAGE_ASPECT_MEMORY_PLANE__{ibit}__BIT_EXT` for any index _i_

### Valid Usage (Implicit)
*  `aspectMask` must be a valid combination of [VkImageAspectFlagBits](VkImageAspectFlagBits.md) values

## See Also

reflink:VK_VERSION_1_0, `VkClearValue`, tlink:VkImageAspectFlags, [vkCmdClearAttachments](vkCmdClearAttachments.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkClearAttachment).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md), [vkCmdClearAttachments](vkCmdClearAttachments.md).

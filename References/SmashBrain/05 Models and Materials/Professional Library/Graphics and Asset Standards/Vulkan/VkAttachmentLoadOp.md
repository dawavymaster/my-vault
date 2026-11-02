---
title: "VkAttachmentLoadOp"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkAttachmentLoadOp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAttachmentLoadOp - Specify how contents of an attachment are treated at the beginning of the subpass where it is first used

## C Specification

Load operations that can be used for a render pass are:

```c
typedef enum VkAttachmentLoadOp {
    VK_ATTACHMENT_LOAD_OP_LOAD = 0,
    VK_ATTACHMENT_LOAD_OP_CLEAR = 1,
    VK_ATTACHMENT_LOAD_OP_DONT_CARE = 2,
  // Provided by VK_VERSION_1_4
    VK_ATTACHMENT_LOAD_OP_NONE = 1000400000,
  // Provided by VK_EXT_load_store_op_none
    VK_ATTACHMENT_LOAD_OP_NONE_EXT = VK_ATTACHMENT_LOAD_OP_NONE,
  // Provided by VK_KHR_load_store_op_none
    VK_ATTACHMENT_LOAD_OP_NONE_KHR = VK_ATTACHMENT_LOAD_OP_NONE,
} VkAttachmentLoadOp;
```

## Description

  * `VK_ATTACHMENT_LOAD_OP_LOAD` specifies that the previous contents of
    the image within the render area will be preserved as the initial
    values.
    For attachments with a depth/stencil format, this uses the access type
    `VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_READ_BIT`.
    For attachments with a color format, this uses the access type
    `VK_ACCESS_COLOR_ATTACHMENT_READ_BIT`.
  * `VK_ATTACHMENT_LOAD_OP_CLEAR` specifies that the contents within the
    render area will be cleared to a uniform value, which is specified when
    a render pass instance is begun.
    For attachments with a depth/stencil format, this uses the access type
    `VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT`.
    For attachments with a color format, this uses the access type
    `VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT`.
  * `VK_ATTACHMENT_LOAD_OP_DONT_CARE` specifies that the previous
    contents within the area need not be preserved; the contents of the
    attachment will be undefined: inside the render area.
    For attachments with a depth/stencil format, this uses the access type
    `VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT`.
    For attachments with a color format, this uses the access type
    `VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT`.
  * `VK_ATTACHMENT_LOAD_OP_NONE` specifies that the previous contents of
    the image will be undefined: inside the render pass.
    No access type is used as the image is not accessed.

## See Also

reflink:VK_VERSION_1_0, [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAttachmentLoadOp).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md).

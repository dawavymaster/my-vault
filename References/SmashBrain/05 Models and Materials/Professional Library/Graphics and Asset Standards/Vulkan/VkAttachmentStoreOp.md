---
title: "VkAttachmentStoreOp"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkAttachmentStoreOp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAttachmentStoreOp - Specify how contents of an attachment are treated at the end of the subpass where it is last used

## C Specification

Possible values of [VkAttachmentDescription](VkAttachmentDescription.md)::`storeOp` and
`stencilStoreOp`, specifying how the contents of the attachment are
treated, are:

```c
typedef enum VkAttachmentStoreOp {
    VK_ATTACHMENT_STORE_OP_STORE = 0,
    VK_ATTACHMENT_STORE_OP_DONT_CARE = 1,
  // Provided by VK_VERSION_1_3
    VK_ATTACHMENT_STORE_OP_NONE = 1000301000,
  // Provided by VK_KHR_dynamic_rendering, VK_KHR_load_store_op_none
    VK_ATTACHMENT_STORE_OP_NONE_KHR = VK_ATTACHMENT_STORE_OP_NONE,
  // Provided by VK_QCOM_render_pass_store_ops
    VK_ATTACHMENT_STORE_OP_NONE_QCOM = VK_ATTACHMENT_STORE_OP_NONE,
  // Provided by VK_EXT_load_store_op_none
    VK_ATTACHMENT_STORE_OP_NONE_EXT = VK_ATTACHMENT_STORE_OP_NONE,
} VkAttachmentStoreOp;
```

## Description

  * `VK_ATTACHMENT_STORE_OP_STORE` specifies the contents generated
    during the render pass and within the render area are written to memory.
    For attachments with a depth/stencil format, this uses the access type
    `VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT`.
    For attachments with a color format, this uses the access type
    `VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT`.
  * `VK_ATTACHMENT_STORE_OP_DONT_CARE` specifies the contents within the
    render area are not needed after rendering, and may be discarded; the
    contents of the attachment will be undefined: inside the render area.
    For attachments with a depth/stencil format, this uses the access type
    `VK_ACCESS_DEPTH_STENCIL_ATTACHMENT_WRITE_BIT`.
    For attachments with a color format, this uses the access type
    `VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT`.
  * `VK_ATTACHMENT_STORE_OP_NONE` specifies the contents within the
    render area are not accessed by the store operation as long as no values
    are written to the attachment during the render pass.
    If values are written during the render pass, this behaves identically
    to `VK_ATTACHMENT_STORE_OP_DONT_CARE` and with matching access
    semantics.

**NOTE**
`VK_ATTACHMENT_STORE_OP_DONT_CARE` can cause contents generated during
previous render passes to be discarded before reaching memory, even if no
write to the attachment occurs during the current render pass.

## See Also

reflink:VK_VERSION_1_0, [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAttachmentStoreOp).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAttachmentDescription](VkAttachmentDescription.md), [VkAttachmentDescription2](VkAttachmentDescription2.md), [VkRenderingAttachmentInfo](VkRenderingAttachmentInfo.md).

---
title: "vkCmdSetAttachmentFeedbackLoopEnableEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetAttachmentFeedbackLoopEnableEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetAttachmentFeedbackLoopEnableEXT - Specify whether attachment feedback loops are enabled dynamically on a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) whether a pipeline can
access a resource as a non-attachment while it is also used as an attachment
that is written to, call:

```c
void vkCmdSetAttachmentFeedbackLoopEnableEXT(
    VkCommandBuffer                             commandBuffer,
    VkImageAspectFlags                          aspectMask);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `aspectMask` specifies the types of attachments for which feedback
    loops will be enabled.
    Attachment types whose aspects are not included in `aspectMask` will
    have feedback loops disabled.

## Description

For attachments that are written to in a render pass, only attachments with
the aspects specified in `aspectMask` can be accessed as
non-attachments by subsequent [drawing commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#drawing).

### Valid Usage
  * 
    The [`attachmentFeedbackLoopDynamicState`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFeedbackLoopDynamicState) feature must be enabled
  * 
    `aspectMask` must only include `VK_IMAGE_ASPECT_NONE`,
    `VK_IMAGE_ASPECT_COLOR_BIT`, `VK_IMAGE_ASPECT_DEPTH_BIT`, and
    `VK_IMAGE_ASPECT_STENCIL_BIT`
  * 
    If the [`attachmentFeedbackLoopLayout`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-attachmentFeedbackLoopLayout) feature is not enabled,
    `aspectMask` must be `VK_IMAGE_ASPECT_NONE`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `aspectMask` is not `0`, `aspectMask` must be a valid combination of [VkImageAspectFlagBits](VkImageAspectFlagBits.md) values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdSetAttachmentFeedbackLoopEnableEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_attachment_feedback_loop_dynamic_state, [VkCommandBuffer](VkCommandBuffer.md), tlink:VkImageAspectFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetAttachmentFeedbackLoopEnableEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkImageAspectFlagBits](VkImageAspectFlagBits.md).

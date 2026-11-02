---
title: "VkSubpassContents"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# VkSubpassContents

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubpassContents - Specify how commands in the first subpass of a render pass are provided

## C Specification

Possible values of [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md)::`contents`, specifying
how the commands in the first subpass will be provided, are:

WARNING: This functionality is superseded by Vulkan Version 1.4. See Legacy Functionality for more information.

```c
typedef enum VkSubpassContents {
    VK_SUBPASS_CONTENTS_INLINE = 0,
    VK_SUBPASS_CONTENTS_SECONDARY_COMMAND_BUFFERS = 1,
  // Provided by VK_KHR_maintenance7
    VK_SUBPASS_CONTENTS_INLINE_AND_SECONDARY_COMMAND_BUFFERS_KHR = 1000451000,
  // Provided by VK_EXT_nested_command_buffer
    VK_SUBPASS_CONTENTS_INLINE_AND_SECONDARY_COMMAND_BUFFERS_EXT = VK_SUBPASS_CONTENTS_INLINE_AND_SECONDARY_COMMAND_BUFFERS_KHR,
} VkSubpassContents;
```

## Description

  * `VK_SUBPASS_CONTENTS_INLINE` specifies that the contents of the
    subpass will be recorded inline in the primary command buffer, and
    secondary command buffers must not be executed within the subpass.
  * `VK_SUBPASS_CONTENTS_SECONDARY_COMMAND_BUFFERS` specifies that the
    contents are recorded in secondary command buffers that will be called
    from the primary command buffer, and [vkCmdExecuteCommands](vkCmdExecuteCommands.md) is the
    only valid command in the command buffer until [vkCmdNextSubpass](vkCmdNextSubpass.md) or
    `vkCmdEndRenderPass`.
  * `VK_SUBPASS_CONTENTS_INLINE_AND_SECONDARY_COMMAND_BUFFERS_KHR`
    specifies that the contents of the subpass can be recorded both inline
    and in secondary command buffers executed from this command buffer with
    [vkCmdExecuteCommands](vkCmdExecuteCommands.md).

## See Also

reflink:VK_VERSION_1_0, `VkSubpassBeginInfo`, [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkCmdNextSubpass](vkCmdNextSubpass.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubpassContents).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkCmdExecuteCommands](vkCmdExecuteCommands.md), [vkCmdNextSubpass](vkCmdNextSubpass.md).

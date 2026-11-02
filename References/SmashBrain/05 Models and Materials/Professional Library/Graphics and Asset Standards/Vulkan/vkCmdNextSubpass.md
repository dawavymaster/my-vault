---
title: "vkCmdNextSubpass"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkCmdNextSubpass

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdNextSubpass - Transition to the next subpass of a render pass

## C Specification

To transition to the next subpass in the render pass instance after
recording the commands for a subpass, call:

WARNING: This functionality is superseded by vkCmdNextSubpass2. See Legacy Functionality for more information.

```c
void vkCmdNextSubpass(
    VkCommandBuffer                             commandBuffer,
    VkSubpassContents                           contents);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `contents` specifies how the commands in the next subpass will be
    provided, in the same fashion as the corresponding parameter of
    [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md).

## Description

The subpass index for a render pass begins at zero when
[vkCmdBeginRenderPass](vkCmdBeginRenderPass.md) is recorded, and increments each time
`vkCmdNextSubpass` is recorded.

After transitioning to the next subpass, the application can record the
commands for that subpass.

### Valid Usage
  * 
    The current subpass index must be less than the number of subpasses in
    the render pass minus one
  * 
    This command must not be recorded when transform feedback is active

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `contents` must be a valid [VkSubpassContents](VkSubpassContents.md) value
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called inside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `commandBuffer` must be a primary [VkCommandBuffer](VkCommandBuffer.md)

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary|Inside|Outside|VK_QUEUE_GRAPHICS_BIT|Action + 
State + 
Synchronization
```

### Conditional Rendering
vkCmdNextSubpass is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), [VkSubpassContents](VkSubpassContents.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdNextSubpass).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkSubpassContents](VkSubpassContents.md), [vkCmdBeginRenderPass](vkCmdBeginRenderPass.md), [vkCmdNextSubpass2](vkCmdNextSubpass2.md).

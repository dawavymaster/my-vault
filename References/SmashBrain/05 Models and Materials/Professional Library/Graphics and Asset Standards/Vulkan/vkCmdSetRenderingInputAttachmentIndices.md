---
title: "vkCmdSetRenderingInputAttachmentIndices"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetRenderingInputAttachmentIndices

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/interfaces.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdSetRenderingInputAttachmentIndices - Set input attachment index mappings for a command buffer

## C Specification

To set the input attachment index mappings during dynamic rendering, call:

```c
void vkCmdSetRenderingInputAttachmentIndices(
    VkCommandBuffer                             commandBuffer,
    const VkRenderingInputAttachmentIndexInfo*  pInputAttachmentIndexInfo);
```

```c
void vkCmdSetRenderingInputAttachmentIndicesKHR(
    VkCommandBuffer                             commandBuffer,
    const VkRenderingInputAttachmentIndexInfo*  pInputAttachmentIndexInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pInputAttachmentIndexInfo` is a
    [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md) structure indicating the new
    mappings.

## Description

This command sets the input attachment index mappings for subsequent drawing
commands, and must match the mappings provided to the bound pipeline,
if one is bound,
which can be set by chaining [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md) to
[VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md).

Until this command is called, mappings in the command buffer state are
treated as each color attachment specified in [vkCmdBeginRendering](vkCmdBeginRendering.md)
mapping to subpass inputs with a `InputAttachmentIndex` equal to its
index in [VkRenderingInfo](VkRenderingInfo.md)::`pColorAttachments`, and depth/stencil
attachments mapping to input attachments without these decorations.
This state is reset whenever [vkCmdBeginRendering](vkCmdBeginRendering.md) is called.

### Valid Usage
  * 
    [`dynamicRenderingLocalRead`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicRenderingLocalRead)
    must be enabled
  * 
    `pInputAttachmentIndexInfo`->colorAttachmentCount must be equal to
    the value of [VkRenderingInfo](VkRenderingInfo.md)::`colorAttachmentCount` used to
    begin the current render pass instance
  * 
    The current render pass instance must have been started or resumed by
    [vkCmdBeginRendering](vkCmdBeginRendering.md) in this `commandBuffer`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInputAttachmentIndexInfo` must be a valid pointer to a valid [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called inside of a render pass instance
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Inside|Outside|VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdSetRenderingInputAttachmentIndices is not affected by conditional rendering

## See Also

reflink:VK_KHR_dynamic_rendering_local_read, reflink:VK_VERSION_1_4, [VkCommandBuffer](VkCommandBuffer.md), [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetRenderingInputAttachmentIndices).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkRenderingInfo](VkRenderingInfo.md), [VkRenderingInputAttachmentIndexInfo](VkRenderingInputAttachmentIndexInfo.md), [vkCmdBeginRendering](vkCmdBeginRendering.md).

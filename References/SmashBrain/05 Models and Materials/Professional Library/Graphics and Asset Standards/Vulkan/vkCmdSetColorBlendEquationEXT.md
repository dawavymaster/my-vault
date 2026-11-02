---
title: "vkCmdSetColorBlendEquationEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetColorBlendEquationEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/framebuffer.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetColorBlendEquationEXT - Specify the blend factors and operations dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) color blend factors and
operations, call:

```c
void vkCmdSetColorBlendEquationEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstAttachment,
    uint32_t                                    attachmentCount,
    const VkColorBlendEquationEXT*              pColorBlendEquations);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `firstAttachment` the first color attachment the color blend factors
    and operations apply to.
  * `attachmentCount` the number of [VkColorBlendEquationEXT](VkColorBlendEquationEXT.md)
    elements in the `pColorBlendEquations` array.
  * `pColorBlendEquations` an array of [VkColorBlendEquationEXT](VkColorBlendEquationEXT.md)
    structs that specify the color blend factors and operations for the
    corresponding attachments.

## Description

This command sets the color blending factors and operations of the specified
attachments for subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_COLOR_BLEND_EQUATION_EXT` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)::`srcColorBlendFactor`,
[VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)::`dstColorBlendFactor`,
[VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)::`colorBlendOp`,
[VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)::`srcAlphaBlendFactor`,
[VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)::`dstAlphaBlendFactor`, and
[VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md)::`alphaBlendOp` values used to
create the currently active pipeline.

### Valid Usage

  * 
    At least one of the following must be true:
    * The `extendedDynamicState3ColorBlendEquation` feature is
     enabled
    * The `shaderObject` feature is enabled
  * 
    The sum of `firstAttachment` and `attachmentCount` must be less
    than or equal to
    [`maxColorAttachments`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxColorAttachments)

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pColorBlendEquations` must be a valid pointer to an array of `attachmentCount` valid [VkColorBlendEquationEXT](VkColorBlendEquationEXT.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `attachmentCount` must be greater than `0`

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
vkCmdSetColorBlendEquationEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_extended_dynamic_state3, reflink:VK_EXT_shader_object, [VkColorBlendEquationEXT](VkColorBlendEquationEXT.md), [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetColorBlendEquationEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkColorBlendEquationEXT](VkColorBlendEquationEXT.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineColorBlendAttachmentState](VkPipelineColorBlendAttachmentState.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md).

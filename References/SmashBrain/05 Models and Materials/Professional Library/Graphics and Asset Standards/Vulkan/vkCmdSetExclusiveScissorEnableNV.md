---
title: "vkCmdSetExclusiveScissorEnableNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetExclusiveScissorEnableNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetExclusiveScissorEnableNV - Dynamically enable each exclusive scissor for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) whether an exclusive scissor
is enabled or not, call:

```c
void vkCmdSetExclusiveScissorEnableNV(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstExclusiveScissor,
    uint32_t                                    exclusiveScissorCount,
    const VkBool32*                             pExclusiveScissorEnables);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `firstExclusiveScissor` is the index of the first exclusive scissor
    rectangle whose state is updated by the command.
  * `exclusiveScissorCount` is the number of exclusive scissor
    rectangles updated by the command.
  * `pExclusiveScissorEnables` is a pointer to an array of
    `VkBool32` values defining whether the exclusive scissor is
    enabled.

## Description

The exclusive scissor enables taken from element $i$ of
`pExclusiveScissorEnables` replace the current state for the scissor
index $`firstExclusiveScissor` {plus} i$, for $i$ in $[0,
`exclusiveScissorCount`)$.

This command sets the exclusive scissor enable for subsequent drawing
commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_EXCLUSIVE_SCISSOR_ENABLE_NV` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is implied by the
[VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md)::`exclusiveScissorCount`
value used to create the currently active pipeline, where all
`exclusiveScissorCount` exclusive scissors are implicitly enabled and
the remainder up to [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports` are
implicitly disabled.

### Valid Usage
  * 
    The [`exclusiveScissor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-exclusiveScissor) feature must
    be enabled, and the implementation must support at least
    `specVersion` `2` of the ``VK_NV_scissor_exclusive`` extension

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pExclusiveScissorEnables` must be a valid pointer to an array of `exclusiveScissorCount` `VkBool32` values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `exclusiveScissorCount` must be greater than `0`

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
vkCmdSetExclusiveScissorEnableNV is not affected by conditional rendering

## See Also

reflink:VK_NV_scissor_exclusive, `VkBool32`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetExclusiveScissorEnableNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md).

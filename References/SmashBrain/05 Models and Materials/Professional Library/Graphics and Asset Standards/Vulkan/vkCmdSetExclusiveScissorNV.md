---
title: "vkCmdSetExclusiveScissorNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetExclusiveScissorNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetExclusiveScissorNV - Set exclusive scissor rectangles dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the exclusive scissor
rectangles, call:

```c
void vkCmdSetExclusiveScissorNV(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstExclusiveScissor,
    uint32_t                                    exclusiveScissorCount,
    const VkRect2D*                             pExclusiveScissors);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `firstExclusiveScissor` is the index of the first exclusive scissor
    rectangle whose state is updated by the command.
  * `exclusiveScissorCount` is the number of exclusive scissor
    rectangles updated by the command.
  * `pExclusiveScissors` is a pointer to an array of `VkRect2D`
    structures defining exclusive scissor rectangles.

## Description

The scissor rectangles taken from element $i$ of
`pExclusiveScissors` replace the current state for the scissor index
$`firstExclusiveScissor` {plus} i$, for $i$ in $[0,
`exclusiveScissorCount`)$.

This command sets the exclusive scissor rectangles for subsequent drawing
commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_EXCLUSIVE_SCISSOR_NV` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md)::`pExclusiveScissors`
values used to create the currently active pipeline.

### Valid Usage
  * 
    The [`exclusiveScissor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-exclusiveScissor) feature must
    be enabled
  * 
    The sum of `firstExclusiveScissor` and `exclusiveScissorCount`
    must be between `1` and
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxViewports`, inclusive
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `firstExclusiveScissor` must be `0`
  * 
    If the [`multiViewport`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-multiViewport) feature is not
    enabled, `exclusiveScissorCount` must be `1`
  * 
    The `x` and `y` members of `offset` in each member of
    `pExclusiveScissors` must be greater than or equal to `0`
  * 
    Evaluation of $(`offset`.x {plus} `extent`.width)$ for each
    member of `pExclusiveScissors` must not cause a signed integer
    addition overflow
  * 
    Evaluation of $(`offset`.y {plus} `extent`.height)$ for each
    member of `pExclusiveScissors` must not cause a signed integer
    addition overflow

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pExclusiveScissors` must be a valid pointer to an array of `exclusiveScissorCount` `VkRect2D` structures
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
vkCmdSetExclusiveScissorNV is not affected by conditional rendering

## See Also

reflink:VK_NV_scissor_exclusive, [VkCommandBuffer](VkCommandBuffer.md), `VkRect2D`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetExclusiveScissorNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md), [VkPipelineViewportExclusiveScissorStateCreateInfoNV](VkPipelineViewportExclusiveScissorStateCreateInfoNV.md).

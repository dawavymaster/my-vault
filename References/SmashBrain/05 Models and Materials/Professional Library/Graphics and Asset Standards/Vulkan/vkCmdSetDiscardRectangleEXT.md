---
title: "vkCmdSetDiscardRectangleEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetDiscardRectangleEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/fragops.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetDiscardRectangleEXT - Set discard rectangles dynamically for a command buffer

## C Specification

To [dynamically set](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-dynamic-state) the discard rectangles,
call:

```c
void vkCmdSetDiscardRectangleEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstDiscardRectangle,
    uint32_t                                    discardRectangleCount,
    const VkRect2D*                             pDiscardRectangles);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `firstDiscardRectangle` is the index of the first discard rectangle
    whose state is updated by the command.
  * `discardRectangleCount` is the number of discard rectangles whose
    state is updated by the command.
  * `pDiscardRectangles` is a pointer to an array of `VkRect2D`
    structures specifying discard rectangles.

## Description

The discard rectangle taken from element $i$ of `pDiscardRectangles`
replaces the current state for the discard rectangle at index
$`firstDiscardRectangle` {plus} i$, for $i$ in $[0,
`discardRectangleCount`)$.

This command sets the discard rectangles for subsequent drawing commands
when drawing using [shader objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects), or
when the graphics pipeline is created with
`VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT` set in
[VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md)::`pDynamicStates`.
Otherwise, this state is specified by the
[VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md)::`pDiscardRectangles`
values used to create the currently active pipeline.

### Valid Usage
  * 
    The sum of `firstDiscardRectangle` and `discardRectangleCount`
    must be less than or equal to
    `VkPhysicalDeviceDiscardRectanglePropertiesEXT`::`maxDiscardRectangles`
  * 
    The `x` and `y` members of `offset` in each `VkRect2D`
    element of `pDiscardRectangles` must be greater than or equal to
    `0`
  * 
    Evaluation of $(`offset`.x {plus} `extent`.width)$ in each
    `VkRect2D` element of `pDiscardRectangles` must not cause a
    signed integer addition overflow
  * 
    Evaluation of $(`offset`.y {plus} `extent`.height)$ in each
    `VkRect2D` element of `pDiscardRectangles` must not cause a
    signed integer addition overflow
  * 
    If this command is recorded in a secondary command buffer with
    [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md)::`viewportScissor2D`
    enabled, then this function must not be called

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pDiscardRectangles` must be a valid pointer to an array of `discardRectangleCount` `VkRect2D` structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `discardRectangleCount` must be greater than `0`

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
vkCmdSetDiscardRectangleEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_discard_rectangles, [VkCommandBuffer](VkCommandBuffer.md), `VkRect2D`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetDiscardRectangleEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md), [VkPipelineDynamicStateCreateInfo](VkPipelineDynamicStateCreateInfo.md).

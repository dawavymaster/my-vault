---
title: "vkCmdBeginPerTileExecutionQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginPerTileExecutionQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/renderpass.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBeginPerTileExecutionQCOM - Begin per-tile execution mode

## C Specification

To enable the per-tile execution model, call:

```c
void vkCmdBeginPerTileExecutionQCOM(
    VkCommandBuffer                             commandBuffer,
    const VkPerTileBeginInfoQCOM*               pPerTileBeginInfo);
```

## Parameters

  * `commandBuffer` is the command buffer in which to record the
    command.
  * `pPerTileBeginInfo` is a pointer to a `VkPerTileBeginInfoQCOM`
    structure containing information about how the _per-tile execution
    model_ is started.

## Description

When _per-tile execution model_ is enabled, recorded [vkCmdDraw](vkCmdDraw.md)* or
[vkCmdDispatch](vkCmdDispatch.md)* commands are invoked per tile.
That is, the recorded draw or dispatch is invoked exactly once for each
_covered tile_.
The set of _covered tiles_ for a given render pass instance consists of the
set of render pass tiles, which can be queried with
``VK_QCOM_tile_properties``, that are completely or partially covered
by the `renderArea` for the render pass instance.
The draw or dispatch commands may be invoked for uncovered tiles.

Each per-tile command invocation is associated with a single tile, the
_active tile_.
These per-tile invocations are not specified to execute in any particular
order, but the size and offset of the _active tile_ is available via shader
built-ins.

When _per-tile execution model_ is enabled, the following restrictions
apply:

  * Transform feedback commands such as
    [vkCmdBeginTransformFeedbackEXT](vkCmdBeginTransformFeedbackEXT.md),
    [vkCmdEndTransformFeedbackEXT](vkCmdEndTransformFeedbackEXT.md), [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), and
    [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md), must not be recorded.
  * Query commands such as [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md),
    `vkCmdDebugMarkerBeginEXT`, [vkCmdDebugMarkerEndEXT](vkCmdDebugMarkerEndEXT.md),
    `vkCmdDebugMarkerInsertEXT`,
    [vkCmdBeginQuery](vkCmdBeginQuery.md), and [vkCmdEndQuery](vkCmdEndQuery.md), must not be recorded.
  * Event commands such as
[vkCmdWaitEvents2](vkCmdWaitEvents2.md) and
    [vkCmdWaitEvents](vkCmdWaitEvents.md) must not be recorded.
  * Render pass clears like [vkCmdClearAttachments](vkCmdClearAttachments.md) must not be
    recorded.
  * Access of an attachment with layout
    `VK_IMAGE_LAYOUT_ATTACHMENT_FEEDBACK_LOOP_OPTIMAL_EXT` as provided
    by ``VK_EXT_attachment_feedback_loop_layout`` is disallowed.
  * Any commands that would cause invocations of one of the following shader
    stages are not allowed
    * tessellation
    * geometry
    * ray tracing
    * mesh shading

### Valid Usage
  * 
    The current render pass must be a [tile
    shading render pass](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-tile-shading)
  * 
    The [tileShadingPerTileDispatch](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingPerTileDispatch)
    or [tileShadingPerTileDraw](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileShadingPerTileDraw) feature
    must be enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pPerTileBeginInfo` must be a valid pointer to a valid `VkPerTileBeginInfoQCOM` structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called inside of a render pass instance
*  This command must only be called outside of a video coding scope

### {externsynctitle}
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Inside|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBeginPerTileExecutionQCOM is not affected by conditional rendering

## See Also

reflink:VK_QCOM_tile_shading, [VkCommandBuffer](VkCommandBuffer.md), `VkPerTileBeginInfoQCOM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginPerTileExecutionQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [vkCmdBeginQuery](vkCmdBeginQuery.md), [vkCmdBeginQueryIndexedEXT](vkCmdBeginQueryIndexedEXT.md), [vkCmdBeginTransformFeedbackEXT](vkCmdBeginTransformFeedbackEXT.md), [vkCmdClearAttachments](vkCmdClearAttachments.md), [vkCmdDebugMarkerEndEXT](vkCmdDebugMarkerEndEXT.md), [vkCmdDispatch](vkCmdDispatch.md), [vkCmdDraw](vkCmdDraw.md), [vkCmdEndQuery](vkCmdEndQuery.md), [vkCmdEndQueryIndexedEXT](vkCmdEndQueryIndexedEXT.md), [vkCmdEndTransformFeedbackEXT](vkCmdEndTransformFeedbackEXT.md), [vkCmdWaitEvents](vkCmdWaitEvents.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md), [vkCmdWriteTimestamp](vkCmdWriteTimestamp.md).

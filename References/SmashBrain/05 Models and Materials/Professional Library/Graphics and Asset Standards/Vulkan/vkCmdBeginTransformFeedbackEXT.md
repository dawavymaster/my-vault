---
title: "vkCmdBeginTransformFeedbackEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# vkCmdBeginTransformFeedbackEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBeginTransformFeedbackEXT - Make transform feedback active in the command buffer

## C Specification

Transform feedback for specific transform feedback buffers is made active by
calling:

WARNING: This functionality is superseded by vkCmdBeginTransformFeedback2EXT. See Legacy Functionality for more information.

```c
void vkCmdBeginTransformFeedbackEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstCounterBuffer,
    uint32_t                                    counterBufferCount,
    const VkBuffer*                             pCounterBuffers,
    const VkDeviceSize*                         pCounterBufferOffsets);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `firstCounterBuffer` is the index of the first transform feedback
    buffer corresponding to `pCounterBuffers`[0] and
    `pCounterBufferOffsets`[0].
  * `counterBufferCount` is the size of the `pCounterBuffers` and
    `pCounterBufferOffsets` arrays.
  * `pCounterBuffers` is `NULL` or a pointer to an array of
    `VkBuffer` handles to counter buffers.
    Each buffer contains a 4 byte integer value representing the byte offset
    from the start of the corresponding transform feedback buffer from where
    to start capturing vertex data.
    If the byte offset stored to the counter buffer location was done using
    [vkCmdEndTransformFeedbackEXT](vkCmdEndTransformFeedbackEXT.md) it can be used to resume transform
    feedback from the previous location.
    In that case, a pipeline barrier is required between the calls to
    [vkCmdEndTransformFeedbackEXT](vkCmdEndTransformFeedbackEXT.md) and
    `vkCmdBeginTransformFeedbackEXT`, with
    `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT` as the source and
    destination stages,
    `VK_ACCESS_TRANSFORM_FEEDBACK_COUNTER_WRITE_BIT_EXT` as the source
    access and `VK_ACCESS_TRANSFORM_FEEDBACK_COUNTER_READ_BIT_EXT` as
    the destination access.
    If `pCounterBuffers` is `NULL`, then transform feedback will start
    capturing vertex data to byte offset zero in all bound transform
    feedback buffers.
    For each element of `pCounterBuffers` that is dlink:VK_NULL_HANDLE,
    transform feedback will start capturing vertex data to byte zero in the
    corresponding bound transform feedback buffer.
  * `pCounterBufferOffsets` is `NULL` or a pointer to an array of
    `VkDeviceSize` values specifying offsets within each of the
    `pCounterBuffers` where the counter values were previously written.
    The location in each counter buffer at these offsets must be large
    enough to contain 4 bytes of data.
    This data is the number of bytes captured by the previous transform
    feedback to this buffer.
    If `pCounterBufferOffsets` is `NULL`, then it is assumed the offsets
    are zero.

## Description

The active transform feedback buffers will capture primitives emitted from
the corresponding `XfbBuffer` in the bound graphics pipeline.
Any `XfbBuffer` emitted that does not output to an active transform
feedback buffer will not be captured.

### Valid Usage

  * 
    `VkPhysicalDeviceTransformFeedbackFeaturesEXT`::`transformFeedback`
    must be enabled
  * 
    Transform feedback must not be active
  * 
    pname:{firstCounter} must be less than
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackBuffers`
  * 
    The sum of pname:{firstCounter} and pname:{counterCount} must be less
    than or equal to
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackBuffers`
  * 
    The sum of pname:{firstCounter} and pname:{counterCount} must be less
    than or equal to the number of transform feedback buffers bound by
    [vkCmdBindTransformFeedbackBuffersEXT](vkCmdBindTransformFeedbackBuffersEXT.md)
  * 
    If the `shaderObject` feature is not
    enabled, a
    valid graphics pipeline must be bound to
    `VK_PIPELINE_BIND_POINT_GRAPHICS`
  * 
    The last
    pre-rasterization shader     stage of the bound graphics pipeline must have been declared with the
    `Xfb` execution mode
  * 
    Transform feedback must not be made active in a render pass instance
    with multiview enabled
  * 
    This command must not be recorded when
    per-tile execution model is
    enabled

  * 
    If `counterBufferCount` is not `0`, and `pCounterBuffers` is not
    `NULL`, `pCounterBuffers` must be a valid pointer to an array of
    `counterBufferCount` `VkBuffer` handles that are either valid or
    dlink:VK_NULL_HANDLE
  * 
    For each buffer handle in the array, if it is not dlink:VK_NULL_HANDLE
    it must reference a buffer large enough to hold 4 bytes at the
    corresponding offset from the `pCounterBufferOffsets` array
  * 
    If `pCounterBuffers` is `NULL`, then `pCounterBufferOffsets`
    must also be `NULL`
  * 
    For each buffer handle in the `pCounterBuffers` array that is not
    dlink:VK_NULL_HANDLE it must have been created with the
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_COUNTER_BUFFER_BIT_EXT` usage
    flag set

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `counterBufferCount` is not `0`, and `pCounterBufferOffsets` is not `NULL`, `pCounterBufferOffsets` must be a valid pointer to an array of `counterBufferCount` `VkDeviceSize` values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called inside of a render pass instance
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and the elements of `pCounterBuffers` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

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
vkCmdBeginTransformFeedbackEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_transform_feedback, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBeginTransformFeedbackEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md), [vkCmdBeginTransformFeedback2EXT](vkCmdBeginTransformFeedback2EXT.md), [vkCmdBindTransformFeedbackBuffersEXT](vkCmdBindTransformFeedbackBuffersEXT.md), [vkCmdEndTransformFeedbackEXT](vkCmdEndTransformFeedbackEXT.md).

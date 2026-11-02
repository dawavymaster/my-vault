---
title: "vkCmdEndTransformFeedbackEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# vkCmdEndTransformFeedbackEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdEndTransformFeedbackEXT - Make transform feedback inactive in the command buffer

## C Specification

Transform feedback for specific transform feedback buffers is made inactive
by calling:

WARNING: This functionality is superseded by vkCmdEndTransformFeedback2EXT. See Legacy Functionality for more information.

```c
void vkCmdEndTransformFeedbackEXT(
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
    The counter buffers are used to record the current byte positions of
    each transform feedback buffer where the next vertex output data would
    be captured.
    This can be used by a subsequent [vkCmdBeginTransformFeedbackEXT](vkCmdBeginTransformFeedbackEXT.md)
    call to resume transform feedback capture from this position.
    It can also be used by [vkCmdDrawIndirectByteCountEXT](vkCmdDrawIndirectByteCountEXT.md) to determine
    the vertex count of the draw call.
  * `pCounterBufferOffsets` is `NULL` or a pointer to an array of
    `VkDeviceSize` values specifying offsets within each of the
    `pCounterBuffers` where the counter values can be written.
    The location in each counter buffer at these offsets must be large
    enough to contain 4 bytes of data.
    The data stored at this location is the byte offset from the start of
    the transform feedback buffer binding where the next vertex data would
    be written.
    If `pCounterBufferOffsets` is `NULL`, then it is assumed the offsets
    are zero.

## Description

### Valid Usage

  * 
    `VkPhysicalDeviceTransformFeedbackFeaturesEXT`::`transformFeedback`
    must be enabled
  * 
    Transform feedback must be active
  * 
    `firstCounterBuffer` must be less than
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackBuffers`
  * 
    The sum of `firstCounterBuffer` and pname:{counterCount} must be
    less than or equal to
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackBuffers`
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
vkCmdEndTransformFeedbackEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_transform_feedback, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdEndTransformFeedbackEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md), [vkCmdBeginTransformFeedbackEXT](vkCmdBeginTransformFeedbackEXT.md), [vkCmdDrawIndirectByteCountEXT](vkCmdDrawIndirectByteCountEXT.md), [vkCmdEndTransformFeedback2EXT](vkCmdEndTransformFeedback2EXT.md).

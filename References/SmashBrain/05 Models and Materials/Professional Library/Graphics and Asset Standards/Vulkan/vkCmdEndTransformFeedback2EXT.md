---
title: "vkCmdEndTransformFeedback2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# vkCmdEndTransformFeedback2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdEndTransformFeedback2EXT - Make transform feedback inactive in the command buffer

## C Specification

Transform feedback for specific transform feedback buffers is made inactive
by calling:

```c
void vkCmdEndTransformFeedback2EXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstCounterRange,
    uint32_t                                    counterRangeCount,
    const VkBindTransformFeedbackBuffer2InfoEXT* pCounterInfos);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `firstCounterRange` is the index of the first transform feedback
    buffer corresponding to `pCounterInfos`[0].
  * `counterRangeCount` is the size of the `pCounterInfos` array.
  * `pCounterInfos` is `NULL` or a pointer to an array of
    `VkBindTransformFeedbackBuffer2InfoEXT` structures defining memory
    ranges used to write counters used to later resume transform feedback.

## Description

If `pCounterInfos` is `NULL`, it is equivalent to an array of
`VkBindTransformFeedbackBuffer2InfoEXT` structures with each element
having a `addressRange`.size of 0.

If the `addressRange`.size of an element of `pCounterInfos` at index
$i$ is 0, no data is written to the address range.
If the `addressRange`.size of an element of `pCounterInfos` at index
$i$ is not 0, the byte offset, where the next vertex data would be
written to in the transform feedback buffer at a binding equal to the sum of
$i$ and `firstCounterRange`, is written to that range's
`address`.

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
    Each element of `pCounterInfos` must have a `addressRange`.size
    that is either 0 or greater than or equal to 4
  * 
    For each element of `pCounterInfos` with a non-zero address, the
    buffer the address was queried from must have been created with the
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_COUNTER_BUFFER_BIT_EXT` usage
    flag set

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `counterRangeCount` is not `0`, and `pCounterInfos` is not `NULL`, `pCounterInfos` must be a valid pointer to an array of `counterRangeCount` valid `VkBindTransformFeedbackBuffer2InfoEXT` structures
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
vkCmdEndTransformFeedback2EXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_transform_feedback, reflink:VK_KHR_device_address_commands, `VkBindTransformFeedbackBuffer2InfoEXT`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdEndTransformFeedback2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md).

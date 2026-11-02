---
title: "vkCmdBindTransformFeedbackBuffersEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindTransformFeedbackBuffersEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindTransformFeedbackBuffersEXT - Bind transform feedback buffers to a command buffer

## C Specification

To bind transform feedback buffers to a command buffer for use in subsequent
drawing commands, call:

WARNING: This functionality is superseded by vkCmdBindTransformFeedbackBuffers2EXT. See Legacy Functionality for more information.

```c
void vkCmdBindTransformFeedbackBuffersEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstBinding,
    uint32_t                                    bindingCount,
    const VkBuffer*                             pBuffers,
    const VkDeviceSize*                         pOffsets,
    const VkDeviceSize*                         pSizes);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `firstBinding` is the index of the first transform feedback binding
    whose state is updated by the command.
  * `bindingCount` is the number of transform feedback bindings whose
    state is updated by the command.
  * `pBuffers` is a pointer to an array of buffer handles.
  * `pOffsets` is a pointer to an array of buffer offsets.
  * `pSizes` is `NULL` or a pointer to an array of `VkDeviceSize`
    buffer sizes, specifying the maximum number of bytes to capture to the
    corresponding transform feedback buffer.
    If `pSizes` is `NULL`, it is equivalent to setting a `pSizes`
    array where every element is `VK_WHOLE_SIZE`.

## Description

The values taken from elements $i$ of `pBuffers`, `pOffsets` and
`pSizes` replace the current state for the transform feedback binding
$`firstBinding` {plus} i$, for $i$ in $[0,
`bindingCount`)$.
The transform feedback binding is updated to start at the offset indicated
by `pOffsets`[i] from the start of the buffer `pBuffers`[i].

When an element of `pSizes`[i] is `VK_WHOLE_SIZE`, or `pSizes`
is `NULL`, the effective range is calculated by taking the size of
`pBuffers`[i] minus `pOffsets`[i].
Otherwise, the effective range is equal to the element in `pSizes`[i].

### Valid Usage

  * 
    `VkPhysicalDeviceTransformFeedbackFeaturesEXT`::`transformFeedback`
    must be enabled
  * 
    `firstBinding` must be less than
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackBuffers`
  * 
    The sum of `firstBinding` and `bindingCount` must be less than
    or equal to
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackBuffers`
  * 
    Transform feedback must not be active when the `vkCmdBindTransformFeedbackBuffersEXT` command
    is recorded

  * 
    All elements of `pOffsets` must be less than the size of the
    corresponding element in `pBuffers`
  * 
    All elements of `pOffsets` must be a multiple of 4
  * 
    All elements of `pBuffers` must have been created with the
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT` usage flag set
  * 
    All elements of `pOffsets` plus the
    [effective size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#transform-feedback-effective-size) of the element,
    must be less than or equal to the size of the corresponding buffer in
    `pBuffers`
  * 
    Each element of `pBuffers` that is non-sparse must be bound
    completely and contiguously to a single `VkDeviceMemory` object

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBuffers` must be a valid pointer to an array of `bindingCount` valid `VkBuffer` handles
*  `pOffsets` must be a valid pointer to an array of `bindingCount` `VkDeviceSize` values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `bindingCount` must be greater than `0`
*  Both of `commandBuffer`, and the elements of `pBuffers` must have been created, allocated, or retrieved from the same `VkDevice`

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
vkCmdBindTransformFeedbackBuffersEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_transform_feedback, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindTransformFeedbackBuffersEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md), [vkCmdBindTransformFeedbackBuffers2EXT](vkCmdBindTransformFeedbackBuffers2EXT.md).

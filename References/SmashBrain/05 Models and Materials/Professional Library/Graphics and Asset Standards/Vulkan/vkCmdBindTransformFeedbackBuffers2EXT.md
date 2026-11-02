---
title: "vkCmdBindTransformFeedbackBuffers2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindTransformFeedbackBuffers2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/vertexpostproc.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindTransformFeedbackBuffers2EXT - Bind transform feedback memory ranges to a command buffer

## C Specification

To bind transform feedback memory ranges to a command buffer for use in
subsequent drawing commands, call:

```c
void vkCmdBindTransformFeedbackBuffers2EXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    firstBinding,
    uint32_t                                    bindingCount,
    const VkBindTransformFeedbackBuffer2InfoEXT* pBindingInfos);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `firstBinding` is the index of the first transform feedback binding
    whose state is updated by the command.
  * `bindingCount` is the number of transform feedback bindings whose
    state is updated by the command.
  * `pBindingInfos` is a pointer to an array of
    `VkBindTransformFeedbackBuffer2InfoEXT` structures specifying the
    ranges of memory to be used to capture transform feedback data.

## Description

Element $i$ of `pBindingInfos` replaces the current state for the
transform feedback binding $`firstBinding` {plus} i$, for $i$ in
$[0,`bindingCount`)$.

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
    Transform feedback must not be active when the `vkCmdBindTransformFeedbackBuffers2EXT` command
    is recorded

  * 
    The `addressRange`.address member of all elements of
    `pBindingInfos` must be a multiple of 4
  * 
    The buffer that the `addressRange` of each element of
    `pBindingInfos` was queried from must have been created with
    `VK_BUFFER_USAGE_TRANSFORM_FEEDBACK_BUFFER_BIT_EXT`
  * 
    The `addressRange`.size member of all elements of
    `pBindingInfos` must be less than or equal to
    [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md)::`maxTransformFeedbackBufferSize`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `pBindingInfos` is not `NULL`, `pBindingInfos` must be a valid pointer to an array of `bindingCount` valid `VkBindTransformFeedbackBuffer2InfoEXT` structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  If `pBindingInfos` is not `NULL`, `bindingCount` must be greater than `0`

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
vkCmdBindTransformFeedbackBuffers2EXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_transform_feedback, reflink:VK_KHR_device_address_commands, `VkBindTransformFeedbackBuffer2InfoEXT`, [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindTransformFeedbackBuffers2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceTransformFeedbackPropertiesEXT](VkPhysicalDeviceTransformFeedbackPropertiesEXT.md).

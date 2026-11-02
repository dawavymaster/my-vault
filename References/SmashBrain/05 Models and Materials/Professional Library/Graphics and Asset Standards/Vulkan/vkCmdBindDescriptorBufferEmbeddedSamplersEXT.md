---
title: "vkCmdBindDescriptorBufferEmbeddedSamplersEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindDescriptorBufferEmbeddedSamplersEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindDescriptorBufferEmbeddedSamplersEXT - Setting embedded immutable samplers offsets in a command buffer

## C Specification

To bind an embedded immutable sampler set to a command buffer, call:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
void vkCmdBindDescriptorBufferEmbeddedSamplersEXT(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipelineLayout                            layout,
    uint32_t                                    set);
```

## Parameters

  * `commandBuffer` is the command buffer that the embedded immutable
    samplers will be bound to.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` indicating the
    type of the pipeline that will use the embedded immutable samplers.
  * `layout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program the
    bindings.
  * `set` is the number of the set to be bound.

## Description

`vkCmdBindDescriptorBufferEmbeddedSamplersEXT` binds the embedded
immutable samplers in `set` of `layout` to `set` for the command
buffer for subsequent [bound pipeline
commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-bindpoint-commands) set by `pipelineBindPoint`.
Any previous binding to this set by [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md)
or this command is overwritten.
Any sets that were last bound by a call to [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md) are
invalidated upon calling this command.
Other sets will also be invalidated upon calling this command if
`layout` differs from the pipeline layout used to bind those other sets,
as described in [Pipeline Layout Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility).

### Valid Usage

  * 
    If `commandBuffer` is a secondary command buffer, it must have
    begun with
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pSamplerHeapBindInfo`
    equal to `NULL`
  * 
    If `commandBuffer` is a secondary command buffer, it must have
    begun with
    [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md)::`pResourceHeapBindInfo`
    equal to `NULL`

  * 
    The `VkDescriptorSetLayout` at index `set` when `layout` was
    created must have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`
    bit set
  * 
    `set` must be less than
    [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)::`setLayoutCount` provided when
    `layout` was created
  * 
    The [`descriptorBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBuffer) feature must
    be enabled
  * 
    `pipelineBindPoint` must be supported by the `commandBuffer`'s
    parent `VkCommandPool`'s queue family

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `layout` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindDescriptorBufferEmbeddedSamplersEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_descriptor_buffer, [VkCommandBuffer](VkCommandBuffer.md), `VkPipelineBindPoint`, [VkPipelineLayout](VkPipelineLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindDescriptorBufferEmbeddedSamplersEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md), [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md).

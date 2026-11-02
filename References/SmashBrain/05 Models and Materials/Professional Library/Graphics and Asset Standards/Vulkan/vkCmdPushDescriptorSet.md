---
title: "vkCmdPushDescriptorSet"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkCmdPushDescriptorSet

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdPushDescriptorSet - Pushes descriptor updates into a command buffer

## C Specification

To push descriptor updates into a command buffer, call:

```c
void vkCmdPushDescriptorSet(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipelineLayout                            layout,
    uint32_t                                    set,
    uint32_t                                    descriptorWriteCount,
    const VkWriteDescriptorSet*                 pDescriptorWrites);
```

```c
void vkCmdPushDescriptorSetKHR(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipelineLayout                            layout,
    uint32_t                                    set,
    uint32_t                                    descriptorWriteCount,
    const VkWriteDescriptorSet*                 pDescriptorWrites);
```

## Parameters

  * `commandBuffer` is the command buffer that the descriptors will be
    recorded in.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` indicating the
    type of the pipeline that will use the descriptors.
    There is a separate set of push descriptor bindings for each pipeline
    type, so binding one does not disturb the others.
  * `layout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program the
    bindings.
  * `set` is the set number of the descriptor set in the pipeline layout
    that will be updated.
  * `descriptorWriteCount` is the number of elements in the
    `pDescriptorWrites` array.
  * `pDescriptorWrites` is a pointer to an array of
    [VkWriteDescriptorSet](VkWriteDescriptorSet.md) structures describing the descriptors to be
    updated.

## Description

_Push descriptors_ are a small bank of descriptors whose storage is
internally managed by the command buffer rather than being written into a
descriptor set and later bound to a command buffer.
Push descriptors allow for incremental updates of descriptors without
managing the lifetime of descriptor sets.

When a command buffer begins recording, all push descriptors are undefined:.
Push descriptors can be updated incrementally and cause shaders to use the
updated descriptors for subsequent [bound
pipeline commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-bindpoint-commands) with the pipeline type set by `pipelineBindPoint`
until the descriptor is overwritten, or else until the set is disturbed as
described in [Pipeline Layout Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility).
When the set is disturbed or push descriptors with a different descriptor
set layout are set, all push descriptors are undefined:.

Push descriptors that are [statically used](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-staticuse) by a
pipeline must not be undefined: at the time that a drawing or dispatching
command is recorded to execute using that pipeline.
This includes immutable sampler descriptors, which must be pushed before
they are accessed by a pipeline (the immutable samplers are pushed, rather
than the samplers in `pDescriptorWrites`).
Push descriptors that are not statically used can remain undefined:.

Push descriptors do not use dynamic offsets.
Instead, the corresponding non-dynamic descriptor types can be used and the
`offset` member of [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md) can be changed each
time the descriptor is written.

Each element of `pDescriptorWrites` is interpreted as in
[VkWriteDescriptorSet](VkWriteDescriptorSet.md), except the `dstSet` member is ignored.

To push an immutable sampler, use a [VkWriteDescriptorSet](VkWriteDescriptorSet.md) with
`dstBinding` and `dstArrayElement` selecting the immutable sampler's
binding.
If the descriptor type is `VK_DESCRIPTOR_TYPE_SAMPLER`, the
`pImageInfo` parameter is ignored and the immutable sampler is taken
from the push descriptor set layout in the pipeline layout.
If the descriptor type is `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
the `sampler` member of the `pImageInfo` parameter is ignored and
the immutable sampler is taken from the push descriptor set layout in the
pipeline layout.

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
    `set` must be less than
    [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)::`setLayoutCount` provided when
    `layout` was created
  * 
    `set` must be the unique set number in the pipeline layout that
    uses a descriptor set layout that was created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, or
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`,
    `pDescriptorWrites`[i].`pImageInfo` must be a valid pointer to
    an array of `pDescriptorWrites`[i].`descriptorCount` valid
    [VkDescriptorImageInfo](VkDescriptorImageInfo.md) structures
  * 
    `pipelineBindPoint` must be supported by the `commandBuffer`'s
    parent `VkCommandPool`'s queue family
  * 
    {empty}
    If the `VK_KHR_push_descriptor` extension is not enabled,
    [`pushDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pushDescriptor) must be enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `pDescriptorWrites` must be a valid pointer to an array of `descriptorWriteCount` valid [VkWriteDescriptorSet](VkWriteDescriptorSet.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `descriptorWriteCount` must be greater than `0`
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
vkCmdPushDescriptorSet is not affected by conditional rendering

## See Also

reflink:VK_KHR_push_descriptor, reflink:VK_VERSION_1_4, [VkCommandBuffer](VkCommandBuffer.md), `VkPipelineBindPoint`, [VkPipelineLayout](VkPipelineLayout.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdPushDescriptorSet).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md).

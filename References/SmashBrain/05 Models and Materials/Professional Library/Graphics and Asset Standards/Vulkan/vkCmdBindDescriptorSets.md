---
title: "vkCmdBindDescriptorSets"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindDescriptorSets

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindDescriptorSets - Binds descriptor sets to a command buffer

## C Specification

To bind one or more descriptor sets to a command buffer, call:

```c
void vkCmdBindDescriptorSets(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipelineLayout                            layout,
    uint32_t                                    firstSet,
    uint32_t                                    descriptorSetCount,
    const VkDescriptorSet*                      pDescriptorSets,
    uint32_t                                    dynamicOffsetCount,
    const uint32_t*                             pDynamicOffsets);
```

## Parameters

  * `commandBuffer` is the command buffer that the descriptor sets will
    be bound to.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` indicating the
    type of the pipeline that will use the descriptors.
    There is a separate set of bind points for each pipeline type, so
    binding one does not disturb the others.
  * `layout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program the
    bindings.
  * `firstSet` is the set number of the first descriptor set to be
    bound.
  * `descriptorSetCount` is the number of elements in the
    `pDescriptorSets` array.
  * `pDescriptorSets` is a pointer to an array of handles to
    `VkDescriptorSet` objects describing the descriptor sets to bind to.
  * `dynamicOffsetCount` is the number of dynamic offsets in the
    `pDynamicOffsets` array.
  * `pDynamicOffsets` is a pointer to an array of `uint32_t` values
    specifying dynamic offsets.

## Description

`vkCmdBindDescriptorSets` binds descriptor sets
`pDescriptorSets`[0..`descriptorSetCount`-1] to set numbers
[`firstSet`..`firstSet`+`descriptorSetCount`-1] for subsequent
[bound pipeline commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-bindpoint-commands) set by
`pipelineBindPoint`.
Any bindings that were previously applied via these sets
, or calls to [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md) or
[vkCmdBindDescriptorBufferEmbeddedSamplersEXT](vkCmdBindDescriptorBufferEmbeddedSamplersEXT.md),
are no longer valid.

Once bound, a descriptor set affects rendering of subsequent commands that
interact with the given pipeline type in the command buffer until either a
different set is bound to the same set number, or the set is disturbed as
described in [Pipeline Layout Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility).

A compatible descriptor set must be bound for all set numbers that any
shaders in a pipeline access, at the time that a drawing or dispatching
command is recorded to execute using that pipeline.
However, if none of the shaders in a pipeline statically use any bindings
with a particular set number, then no descriptor set need be bound for that
set number, even if the pipeline layout includes a non-trivial descriptor
set layout for that set number.

When consuming a descriptor, a descriptor is considered valid if the
descriptor is not undefined: as described by
[descriptor set allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptor-set-initial-state).
If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
a null descriptor is also considered valid.
A descriptor that was disturbed by [Pipeline
Layout Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility), or was never bound by `vkCmdBindDescriptorSets`
is not considered valid.
For any given descriptor, [VkDescriptorBindingFlagBits](VkDescriptorBindingFlagBits.md) and
[VkDescriptorSetLayoutCreateFlagBits](VkDescriptorSetLayoutCreateFlagBits.md) determine if validity is defined
in terms of the descriptor being statically accessed, or dynamically
accessed.
If the descriptor is determined to be accessed by the appropriate
definition, the consuming descriptor type in the pipeline must match the
[VkDescriptorType](VkDescriptorType.md) in [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) for the
descriptor to be considered valid.
If a descriptor is a mutable descriptor, the consuming descriptor type in
the pipeline must match the active descriptor type for the descriptor to be
considered valid.

**NOTE**
Further validation may be carried out beyond validation for descriptor
types, e.g. [Texel Input Validation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#textures-input-validation).

If any of the sets being bound include dynamic uniform or storage buffers,
then `pDynamicOffsets` includes one element for each array element in
each dynamic descriptor type binding in each set.
Values are taken from `pDynamicOffsets` in an order such that all
entries for set N come before set N+1; within a set, entries are ordered by
the binding numbers in the descriptor set layouts; and within a binding
array, elements are in order.
`dynamicOffsetCount` must equal the total number of dynamic descriptors
in the sets being bound.

The effective offset used for dynamic uniform and storage buffer bindings is
the sum of the relative offset taken from `pDynamicOffsets`, and the
base address of the buffer plus base offset in the descriptor set.
The range of the dynamic uniform and storage buffer bindings is the buffer
range as specified in the descriptor set.

Each of the `pDescriptorSets` must be compatible with the pipeline
layout specified by `layout`.
The layout used to program the bindings must also be compatible with the
pipeline used in subsequent [bound pipeline
commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-bindpoint-commands) with that pipeline type, as defined in the
[Pipeline Layout Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility) section.

The descriptor set contents bound by a call to `vkCmdBindDescriptorSets`
may be consumed at the following times:

  * For descriptor bindings created with the
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` bit set, the contents
    may be consumed when the command buffer is submitted to a queue, or
    during shader execution of the resulting draws and dispatches, or any
    time in between.
    Otherwise,
  * during host execution of the command, or during shader execution of the
    resulting draws and dispatches, or any time in between.

Thus, the contents of a descriptor set binding must not be altered
(overwritten by an update command, or freed) between the first point in time
that it may be consumed, and when the command completes executing on the
queue.

The contents of `pDynamicOffsets` are consumed immediately during
execution of `vkCmdBindDescriptorSets`.
Once all pending uses have completed, it is legal to update and reuse a
descriptor set.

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
    Each element of `pDescriptorSets`
that is not dlink:VK_NULL_HANDLE
    must have been allocated with a `VkDescriptorSetLayout` that
    matches (is the same as, or identically defined as) the
    `VkDescriptorSetLayout` at set _n_ in `layout`, where _n_ is the
    sum of `firstSet` and the index into `pDescriptorSets`
  * 
    `dynamicOffsetCount` must be equal to the total number of dynamic
    descriptors in `pDescriptorSets`
  * 
    The sum of `firstSet` and `descriptorSetCount` must be less
    than or equal to [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)::`setLayoutCount`
    provided when `layout` was created
  * 
    Each element of `pDynamicOffsets` which corresponds to a descriptor
    binding with type `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` must
    be a multiple of
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`minUniformBufferOffsetAlignment`
  * 
    Each element of `pDynamicOffsets` which corresponds to a descriptor
    binding with type `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` must
    be a multiple of
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`minStorageBufferOffsetAlignment`
  * 
    For each dynamic uniform or storage buffer binding in
    `pDescriptorSets`, the sum of the effective offset and the range of the binding must be less than or
    equal to the size of the buffer
  * 
    For each dynamic uniform or storage buffer binding in
    `pDescriptorSets`, if the range was set with `VK_WHOLE_SIZE`
    then `pDynamicOffsets` which corresponds to the descriptor binding
    must be 0
  * 
    Each element of `pDescriptorSets` must not have been allocated from
    a `VkDescriptorPool` with the
    `VK_DESCRIPTOR_POOL_CREATE_HOST_ONLY_BIT_EXT` flag set
  * 
    {empty}
    If the `graphicsPipelineLibrary` feature is not enabled, each
    element of `pDescriptorSets` must be a valid `VkDescriptorSet`
  * 
    Each element of `pDescriptorSets` must have been allocated with a
    `VkDescriptorSetLayout` which was not created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    If any element of `pDescriptorSets` was allocated from a descriptor
    pool created with a [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md) structure that had
    a `VkDataGraphProcessingEngineCreateInfoARM` structure specifying
    foreign data processing engines in its `pNext` chain, then the
    command pool from which `commandBuffer` was allocated must have
    been created with a [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md) structure that had a
    `VkDataGraphProcessingEngineCreateInfoARM` structure in its
    `pNext` chain specifying a superset of all the foreign data
    processing engines specified when creating the descriptor pools from
    which the elements of `pDescriptorSets` were allocated
  * 
    If none of the elements of `pDescriptorSets` were allocated from a
    descriptor pool created with a [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md)
    structure that had a `VkDataGraphProcessingEngineCreateInfoARM`
    structure specifying foreign data processing engines in its `pNext`
    chain, then the command pool from which `commandBuffer` was
    allocated must not have been created with a
    [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md) structure that had a
    `VkDataGraphProcessingEngineCreateInfoARM` structure in its
    `pNext` chain
  * 
    `pipelineBindPoint` must be supported by the `commandBuffer`'s
    parent `VkCommandPool`'s queue family

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `pDescriptorSets` must be a valid pointer to an array of `descriptorSetCount` valid or dlink:VK_NULL_HANDLE `VkDescriptorSet` handles
*  If `dynamicOffsetCount` is not `0`, `pDynamicOffsets` must be a valid pointer to an array of `dynamicOffsetCount` `uint32_t` values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_DATA_GRAPH_BIT_ARM`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `descriptorSetCount` must be greater than `0`
*  Each of `commandBuffer`, `layout`, and the elements of `pDescriptorSets` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_DATA_GRAPH_BIT_ARM + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindDescriptorSets is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), `VkDescriptorSet`, `VkPipelineBindPoint`, [VkPipelineLayout](VkPipelineLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindDescriptorSets).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkDescriptorBindingFlagBits](VkDescriptorBindingFlagBits.md), [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md), [VkDescriptorSetLayoutCreateFlagBits](VkDescriptorSetLayoutCreateFlagBits.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkDescriptorType](VkDescriptorType.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [vkCmdBindDescriptorBufferEmbeddedSamplersEXT](vkCmdBindDescriptorBufferEmbeddedSamplersEXT.md), [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md).

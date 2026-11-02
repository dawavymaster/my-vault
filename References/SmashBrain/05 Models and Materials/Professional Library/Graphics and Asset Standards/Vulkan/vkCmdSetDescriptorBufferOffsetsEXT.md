---
title: "vkCmdSetDescriptorBufferOffsetsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetDescriptorBufferOffsetsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdSetDescriptorBufferOffsetsEXT - Setting descriptor buffer offsets in a command buffer

## C Specification

To set descriptor buffer offsets in a command buffer, call:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
void vkCmdSetDescriptorBufferOffsetsEXT(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipelineLayout                            layout,
    uint32_t                                    firstSet,
    uint32_t                                    setCount,
    const uint32_t*                             pBufferIndices,
    const VkDeviceSize*                         pOffsets);
```

## Parameters

  * `commandBuffer` is the command buffer in which the descriptor buffer
    offsets will be set.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` indicating the
    type of the pipeline that will use the descriptors.
  * `layout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program the
    bindings.
  * `firstSet` is the number of the first set to be bound.
  * `setCount` is the number of elements in the `pBufferIndices` and
    `pOffsets` arrays.
  * `pBufferIndices` is a pointer to an array of indices into the
    descriptor buffer binding points set by
    [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md).
  * `pOffsets` is a pointer to an array of `VkDeviceSize` offsets
    to apply to the bound descriptor buffers.

## Description

`vkCmdSetDescriptorBufferOffsetsEXT` binds `setCount` pairs of
descriptor buffers, specified by indices into the binding points bound using
[vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md), and buffer offsets to set numbers
[`firstSet`..`firstSet`+`setCount`-1] for subsequent
[bound pipeline commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-bindpoint-commands) set by
`pipelineBindPoint`.
Set [`firstSet` + i] is bound to the descriptor buffer at binding
`pBufferIndices`[i] at an offset of `pOffsets`[i].
Any bindings that were previously applied via these sets, or calls to
[vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md), are no longer valid.
Other sets will also be invalidated upon calling this command if
`layout` differs from the pipeline layout used to bind those other sets,
as described in [Pipeline Layout Compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility).

After binding descriptors, applications can modify descriptor memory either
by performing writes on the host or with device commands.
When descriptor memory is updated with device commands, visibility for the
shader stage accessing a descriptor is ensured with the
`VK_ACCESS_2_DESCRIPTOR_BUFFER_READ_BIT_EXT` access flag.
Implementations must not access resources referenced by these descriptors
unless they are dynamically accessed by shaders.
Descriptors bound with this call can be undefined: if they are not
dynamically accessed by shaders.

Implementations may read descriptor data for any statically accessed
descriptor if the `binding` in `layout` is not declared with the
`VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT` flag.
If the `binding` in `layout` is declared with
`VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`, implementations
must not read descriptor data that is not dynamically accessed.

Applications must ensure that any descriptor which the implementation may
read must be in-bounds of the underlying descriptor buffer binding.

**NOTE**
Applications can freely decide how large a variable descriptor buffer
binding is, so it may not be safe to read such descriptor payloads
statically.
The intention of these rules is to allow implementations to speculatively
prefetch descriptor payloads where feasible.

Dynamically accessing a resource through descriptor data from an unbound
region of a [sparse
partially-resident buffer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory-partially-resident-buffers) will result in invalid descriptor data being
read, and therefore undefined: behavior.

**NOTE**
For descriptors written by the host, visibility is implied through the
automatic visibility operation on queue submit, and there is no need to
consider etext:VK_ACCESS_2_DESCRIPTOR_BUFFER_READ_BIT.
Explicit synchronization for descriptors is only required when descriptors
are updated on the device.

**NOTE**
The requirements above imply that all descriptor bindings have been defined
with the equivalent of `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT`,
`VK_DESCRIPTOR_BINDING_UPDATE_UNUSED_WHILE_PENDING_BIT` and
`VK_DESCRIPTOR_BINDING_PARTIALLY_BOUND_BIT`, but enabling those features
is not required to get this behavior.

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
    The offsets in `pOffsets` must be aligned to
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`descriptorBufferOffsetAlignment`
  * 
    The offsets in `pOffsets` must be small enough such that any
    descriptor binding referenced by `layout`
    without the `VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`
    flag
    computes a valid address inside the underlying `VkBuffer`
  * 
    The offsets in `pOffsets` must be small enough such that any
    location accessed by a shader as a sampler descriptor must be within
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxSamplerDescriptorBufferRange`
    of the sampler descriptor buffer binding
  * 
    The offsets in `pOffsets` must be small enough such that any
    location accessed by a shader as a resource descriptor must be within
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxResourceDescriptorBufferRange`
    of the resource descriptor buffer binding
  * 
    Each element of `pBufferIndices` must be less than
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxDescriptorBufferBindings`
  * 
    Each element of `pBufferIndices` must reference a valid descriptor
    buffer binding set by a previous call to
    [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md) in `commandBuffer`
  * 
    The sum of `firstSet` and `setCount` must be less than or equal
    to [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)::`setLayoutCount` provided when
    `layout` was created
  * 
    The `VkDescriptorSetLayout` for each set from `firstSet` to
    $`firstSet` {plus} `setCount`$ when `layout` was created
    must have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT` bit set
  * 
    The `VkDescriptorSetLayout` for each set from `firstSet` to
    $`firstSet` {plus} `setCount`$ when `layout` was created
    must not have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT_KHR` bit set
  * 
    The `VkDescriptorSetLayout` for each set from `firstSet` to
    $`firstSet` {plus} `setCount`$ when `layout` was created
    must not have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_EMBEDDED_IMMUTABLE_SAMPLERS_BIT_EXT`
    bit set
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
*  `pBufferIndices` must be a valid pointer to an array of `setCount` `uint32_t` values
*  `pOffsets` must be a valid pointer to an array of `setCount` `VkDeviceSize` values
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_DATA_GRAPH_BIT_ARM`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `setCount` must be greater than `0`
*  Both of `commandBuffer`, and `layout` must have been created, allocated, or retrieved from the same `VkDevice`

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
vkCmdSetDescriptorBufferOffsetsEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_descriptor_buffer, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`, `VkPipelineBindPoint`, [VkPipelineLayout](VkPipelineLayout.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetDescriptorBufferOffsetsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md), [vkCmdBindDescriptorSets](vkCmdBindDescriptorSets.md).

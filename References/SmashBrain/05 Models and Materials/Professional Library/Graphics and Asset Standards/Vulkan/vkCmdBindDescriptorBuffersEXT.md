---
title: "vkCmdBindDescriptorBuffersEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindDescriptorBuffersEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindDescriptorBuffersEXT - Binding descriptor buffers to a command buffer

## C Specification

To bind descriptor buffers to a command buffer, call:

WARNING: This functionality is superseded by `VK_EXT_descriptor_heap`. See Legacy Functionality for more information.

```c
void vkCmdBindDescriptorBuffersEXT(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    bufferCount,
    const VkDescriptorBufferBindingInfoEXT*     pBindingInfos);
```

## Parameters

  * `commandBuffer` is the command buffer that the descriptor buffers
    will be bound to.
  * `bufferCount` is the number of elements in the `pBindingInfos`
    array.
  * `pBindingInfos` is a pointer to an array of
    [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md) structures.

## Description

`vkCmdBindDescriptorBuffersEXT` causes any offsets previously set by
[vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md) that use the bindings numbered
[`0`..
`bufferCount`-1] to be no longer valid for subsequent bound pipeline
commands.
Any previously bound buffers at binding points greater than or equal to
`bufferCount` are unbound.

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
    The [`descriptorBuffer`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorBuffer) feature must
    be enabled
  * 
    There must be no more than
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxSamplerDescriptorBufferBindings`
    elements in `pBindingInfos` with
    [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md)::`usage` containing
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    There must be no more than
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxResourceDescriptorBufferBindings`
    elements in `pBindingInfos` with
    [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md)::`usage` containing
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    There must be no more than `1` element in `pBindingInfos` with
    [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md)::`usage` containing
    `VK_BUFFER_USAGE_PUSH_DESCRIPTORS_DESCRIPTOR_BUFFER_BIT_EXT`
  * 
    `bufferCount` must be less than or equal to
    [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md)::`maxDescriptorBufferBindings`
  * 
    For each element of `pBindingInfos`, the buffer from which
    `address` was queried must have been created with the
    `VK_BUFFER_USAGE_SAMPLER_DESCRIPTOR_BUFFER_BIT_EXT` usage flag set
    if it contains sampler descriptor data
  * 
    For each element of `pBindingInfos`, the buffer from which
    `address` was queried must have been created with the
    `VK_BUFFER_USAGE_RESOURCE_DESCRIPTOR_BUFFER_BIT_EXT` usage flag set
    if it contains resource descriptor data
  * 
    For each element of `pBindingInfos`, at least one buffer from which
    `address` was queried must contain `usage`
  * 
    For all elements of `pBindingInfos`, the buffer from which
    `address` was queried must have been created with the
    `VK_BUFFER_USAGE_2_DATA_GRAPH_FOREIGN_DESCRIPTOR_BIT_ARM` usage flag
    set if the command pool from which `commandBuffer` was allocated was
    created with any element of
    `VkDataGraphProcessingEngineCreateInfoARM`::`pProcessingEngines`
    with `isForeign` set to `VK_TRUE`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pBindingInfos` must be a valid pointer to an array of `bufferCount` valid [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_DATA_GRAPH_BIT_ARM`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  `bufferCount` must be greater than `0`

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
vkCmdBindDescriptorBuffersEXT is not affected by conditional rendering

## See Also

reflink:VK_EXT_descriptor_buffer, [VkCommandBuffer](VkCommandBuffer.md), [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindDescriptorBuffersEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceDescriptorHeapInfoEXT](VkCommandBufferInheritanceDescriptorHeapInfoEXT.md), [VkDescriptorBufferBindingInfoEXT](VkDescriptorBufferBindingInfoEXT.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [vkCmdSetDescriptorBufferOffsetsEXT](vkCmdSetDescriptorBufferOffsetsEXT.md).

---
title: "VkSetDescriptorBufferOffsetsInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc"
license: "CC-BY-4.0"
---

# VkSetDescriptorBufferOffsetsInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSetDescriptorBufferOffsetsInfoEXT - Structure specifying descriptor buffer offsets to set in a command buffer

## C Specification

The `VkSetDescriptorBufferOffsetsInfoEXT` structure is defined as:

```c
typedef struct VkSetDescriptorBufferOffsetsInfoEXT {
    VkStructureType        sType;
    const void*            pNext;
    VkShaderStageFlags     stageFlags;
    VkPipelineLayout       layout;
    uint32_t               firstSet;
    uint32_t               setCount;
    const uint32_t*        pBufferIndices;
    const VkDeviceSize*    pOffsets;
} VkSetDescriptorBufferOffsetsInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stageFlags` is a bitmask of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) specifying
    the shader stages the descriptor sets will be bound to.
  * `layout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program the
    bindings.
    If the [`dynamicPipelineLayout`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicPipelineLayout)
    feature is enabled, `layout` can be dlink:VK_NULL_HANDLE and the
    layout must be specified by chaining [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
    structure off the `pNext`.
  * `firstSet` is the number of the first set to be bound.
  * `setCount` is the number of elements in the `pBufferIndices` and
    `pOffsets` arrays.
  * `pBufferIndices` is a pointer to an array of indices into the
    descriptor buffer binding points set by
    [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md).
  * `pOffsets` is a pointer to an array of `VkDeviceSize` offsets
    to apply to the bound descriptor buffers.

## Description

If `stageFlags` specifies a subset of all stages corresponding to one or
more pipeline bind points, the binding operation still affects all stages
corresponding to the given pipeline bind point(s) as if the equivalent
original version of this command had been called with the same parameters.
For example, specifying a `stageFlags` value of
`VK_SHADER_STAGE_VERTEX_BIT` | `VK_SHADER_STAGE_FRAGMENT_BIT` |
`VK_SHADER_STAGE_COMPUTE_BIT` is equivalent to calling the original
version of this command once with `VK_PIPELINE_BIND_POINT_GRAPHICS` and
once with `VK_PIPELINE_BIND_POINT_COMPUTE`.

### Valid Usage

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
    {empty}
    If the `dynamicPipelineLayout`
    feature is not enabled,
    `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If `layout` is dlink:VK_NULL_HANDLE, the `pNext` chain must
    include a valid [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SET_DESCRIPTOR_BUFFER_OFFSETS_INFO_EXT`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `stageFlags` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  If `layout` is not dlink:VK_NULL_HANDLE, `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `pBufferIndices` must be a valid pointer to an array of `setCount` `uint32_t` values
*  `pOffsets` must be a valid pointer to an array of `setCount` `VkDeviceSize` values
*  `setCount` must be greater than `0`

## See Also

reflink:VK_EXT_descriptor_buffer, reflink:VK_KHR_maintenance6, `VkDeviceSize`, [VkPipelineLayout](VkPipelineLayout.md), tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), `vkCmdSetDescriptorBufferOffsets2EXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSetDescriptorBufferOffsetsInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceDescriptorBufferPropertiesEXT](VkPhysicalDeviceDescriptorBufferPropertiesEXT.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [vkCmdBindDescriptorBuffersEXT](vkCmdBindDescriptorBuffersEXT.md).

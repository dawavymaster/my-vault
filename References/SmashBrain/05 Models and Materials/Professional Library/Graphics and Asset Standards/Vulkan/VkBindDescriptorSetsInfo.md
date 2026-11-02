---
title: "VkBindDescriptorSetsInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkBindDescriptorSetsInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBindDescriptorSetsInfo - Structure specifying a descriptor set binding operation

## C Specification

The `VkBindDescriptorSetsInfo` structure is defined as:

```c
typedef struct VkBindDescriptorSetsInfo {
    VkStructureType           sType;
    const void*               pNext;
    VkShaderStageFlags        stageFlags;
    VkPipelineLayout          layout;
    uint32_t                  firstSet;
    uint32_t                  descriptorSetCount;
    const VkDescriptorSet*    pDescriptorSets;
    uint32_t                  dynamicOffsetCount;
    const uint32_t*           pDynamicOffsets;
} VkBindDescriptorSetsInfo;
```

```c
typedef VkBindDescriptorSetsInfo VkBindDescriptorSetsInfoKHR;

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
    layout must be specified by chaining the
    [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure off the `pNext`.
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
    {empty}
    If the `dynamicPipelineLayout`
    feature is not enabled,
    `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If `layout` is dlink:VK_NULL_HANDLE, the `pNext` chain must
    include a valid [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_DESCRIPTOR_SETS_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `stageFlags` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  If `layout` is not dlink:VK_NULL_HANDLE, `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `pDescriptorSets` must be a valid pointer to an array of `descriptorSetCount` valid `VkDescriptorSet` handles
*  If `dynamicOffsetCount` is not `0`, `pDynamicOffsets` must be a valid pointer to an array of `dynamicOffsetCount` `uint32_t` values
*  `descriptorSetCount` must be greater than `0`
*  Both of `layout`, and the elements of `pDescriptorSets` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_maintenance6, reflink:VK_VERSION_1_4, `VkDescriptorSet`, [VkPipelineLayout](VkPipelineLayout.md), tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), `vkCmdBindDescriptorSets2`, `vkCmdBindDescriptorSets2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindDescriptorSetsInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkDescriptorPoolCreateInfo](VkDescriptorPoolCreateInfo.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md).

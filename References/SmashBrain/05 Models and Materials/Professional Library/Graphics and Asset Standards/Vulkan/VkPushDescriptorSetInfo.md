---
title: "VkPushDescriptorSetInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkPushDescriptorSetInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkPushDescriptorSetInfo - Structure specifying a descriptor set push operation

## C Specification

The `VkPushDescriptorSetInfo` structure is defined as:

```c
typedef struct VkPushDescriptorSetInfo {
    VkStructureType                sType;
    const void*                    pNext;
    VkShaderStageFlags             stageFlags;
    VkPipelineLayout               layout;
    uint32_t                       set;
    uint32_t                       descriptorWriteCount;
    const VkWriteDescriptorSet*    pDescriptorWrites;
} VkPushDescriptorSetInfo;
```

```c
typedef VkPushDescriptorSetInfo VkPushDescriptorSetInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stageFlags` is a bitmask of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) specifying
    the shader stages that will use the descriptors.
  * `layout` is a [VkPipelineLayout](VkPipelineLayout.md) object used to program the
    bindings.
    If the [`dynamicPipelineLayout`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicPipelineLayout)
    feature is enabled, `layout` can be dlink:VK_NULL_HANDLE and the
    layout must be specified by chaining a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
    structure off the `pNext`.
  * `set` is the set number of the descriptor set in the pipeline layout
    that will be updated.
  * `descriptorWriteCount` is the number of elements in the
    `pDescriptorWrites` array.
  * `pDescriptorWrites` is a pointer to an array of
    [VkWriteDescriptorSet](VkWriteDescriptorSet.md) structures describing the descriptors to be
    updated.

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
    {empty}
    If the `dynamicPipelineLayout`
    feature is not enabled,
    `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
  * 
    If `layout` is dlink:VK_NULL_HANDLE, the `pNext` chain must
    include a valid [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PUSH_DESCRIPTOR_SET_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `stageFlags` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  If `layout` is not dlink:VK_NULL_HANDLE, `layout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `pDescriptorWrites` must be a valid pointer to an array of `descriptorWriteCount` valid [VkWriteDescriptorSet](VkWriteDescriptorSet.md) structures
*  `descriptorWriteCount` must be greater than `0`

## See Also

reflink:VK_KHR_maintenance6, reflink:VK_KHR_push_descriptor, reflink:VK_VERSION_1_4, [VkPipelineLayout](VkPipelineLayout.md), tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md), `vkCmdPushDescriptorSet2`, `vkCmdPushDescriptorSet2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPushDescriptorSetInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md).

---
title: "VkDescriptorSetAllocateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorSetAllocateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorSetAllocateInfo - Structure specifying the allocation parameters for descriptor sets

## C Specification

The `VkDescriptorSetAllocateInfo` structure is defined as:

```c
typedef struct VkDescriptorSetAllocateInfo {
    VkStructureType                 sType;
    const void*                     pNext;
    VkDescriptorPool                descriptorPool;
    uint32_t                        descriptorSetCount;
    const VkDescriptorSetLayout*    pSetLayouts;
} VkDescriptorSetAllocateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `descriptorPool` is the pool which the sets will be allocated from.
  * `descriptorSetCount` determines the number of descriptor sets to be
    allocated from the pool.
  * `pSetLayouts` is a pointer to an array of descriptor set layouts,
    with each member specifying how the corresponding descriptor set is
    allocated.

## Description

### Valid Usage
  * 
    If the `VK_KHR_maintenance1` extension is not enabled and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
    `descriptorSetCount` must not be greater than the number of sets
    that are currently available for allocation in `descriptorPool`
  * 
    If the `VK_KHR_maintenance1` extension is not enabled and
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
    `descriptorPool` must have enough free descriptor capacity
    remaining to allocate the descriptor sets of the specified layouts
  * 
    Each element of `pSetLayouts` must not have been created with
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_PUSH_DESCRIPTOR_BIT` set
  * 
    If any element of `pSetLayouts` was created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set, `descriptorPool` must have been created with the
    `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT` flag set
  * 
    If `pSetLayouts`[i] was created with an element of
    `pBindingFlags` that includes
    `VK_DESCRIPTOR_BINDING_VARIABLE_DESCRIPTOR_COUNT_BIT`, and
    [VkDescriptorSetVariableDescriptorCountAllocateInfo](VkDescriptorSetVariableDescriptorCountAllocateInfo.md) is included in
    the `pNext` chain, and
    [VkDescriptorSetVariableDescriptorCountAllocateInfo](VkDescriptorSetVariableDescriptorCountAllocateInfo.md)::`descriptorSetCount`
    is not zero, then
    [VkDescriptorSetVariableDescriptorCountAllocateInfo](VkDescriptorSetVariableDescriptorCountAllocateInfo.md)::`pDescriptorCounts`[i]
    must be less than or equal to
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)::`descriptorCount` for the
    corresponding binding used to create `pSetLayouts`[i]
  * 
    If any element of `pSetLayouts` was created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT` bit set,
    `descriptorPool` must have been created with the
    `VK_DESCRIPTOR_POOL_CREATE_HOST_ONLY_BIT_EXT` flag set
  * 
    Each element of `pSetLayouts` must not have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_DESCRIPTOR_BUFFER_BIT_EXT` bit set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_SET_ALLOCATE_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkDescriptorSetVariableDescriptorCountAllocateInfo](VkDescriptorSetVariableDescriptorCountAllocateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `descriptorPool` must be a valid `VkDescriptorPool` handle
*  `pSetLayouts` must be a valid pointer to an array of `descriptorSetCount` valid `VkDescriptorSetLayout` handles
*  `descriptorSetCount` must be greater than `0`
*  Both of `descriptorPool`, and the elements of `pSetLayouts` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `descriptorPool` must be externally synchronized

## See Also

reflink:VK_VERSION_1_0, `VkDescriptorPool`, `VkDescriptorSetLayout`, [VkStructureType](VkStructureType.md), [vkAllocateDescriptorSets](vkAllocateDescriptorSets.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorSetAllocateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkDescriptorSetVariableDescriptorCountAllocateInfo](VkDescriptorSetVariableDescriptorCountAllocateInfo.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkStructureType](VkStructureType.md), [vkAllocateDescriptorSets](vkAllocateDescriptorSets.md).

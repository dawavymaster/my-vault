---
title: "VkDescriptorPoolCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorPoolCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorPoolCreateInfo - Structure specifying parameters of a newly created descriptor pool

## C Specification

Additional information about the pool is passed in a
`VkDescriptorPoolCreateInfo` structure:

```c
typedef struct VkDescriptorPoolCreateInfo {
    VkStructureType                sType;
    const void*                    pNext;
    VkDescriptorPoolCreateFlags    flags;
    uint32_t                       maxSets;
    uint32_t                       poolSizeCount;
    const VkDescriptorPoolSize*    pPoolSizes;
} VkDescriptorPoolCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkDescriptorPoolCreateFlagBits](VkDescriptorPoolCreateFlagBits.md)
    specifying certain supported operations on the pool.
  * `maxSets` is the maximum number of descriptor sets that can be
    allocated from the pool.
  * `poolSizeCount` is the number of elements in `pPoolSizes`.
  * `pPoolSizes` is a pointer to an array of [VkDescriptorPoolSize](VkDescriptorPoolSize.md)
    structures, each containing a descriptor type and number of descriptors
    of that type to be allocated in the pool.

## Description

If multiple [VkDescriptorPoolSize](VkDescriptorPoolSize.md) structures containing the same
descriptor type appear in the `pPoolSizes` array then the pool will be
created with enough storage for the total number of descriptors of each
type.

Fragmentation of a descriptor pool is possible and may lead to descriptor
set allocation failures.
A failure due to fragmentation is defined as failing a descriptor set
allocation despite the sum of all outstanding descriptor set allocations
from the pool plus the requested allocation requiring no more than the total
number of descriptors requested at pool creation.
Implementations provide certain guarantees of when fragmentation must not
cause allocation failure, as described below.

If a descriptor pool has not had any descriptor sets freed since it was
created or most recently reset then fragmentation must not cause an
allocation failure (note that this is always the case for a pool created
without the `VK_DESCRIPTOR_POOL_CREATE_FREE_DESCRIPTOR_SET_BIT` bit
set).
Additionally, if all sets allocated from the pool since it was created or
most recently reset use the same number of descriptors (of each type) and
the requested allocation also uses that same number of descriptors (of each
type), then fragmentation must not cause an allocation failure.

If an allocation failure occurs due to fragmentation, an application can
create an additional descriptor pool to perform further descriptor set
allocations.

If `flags` has the `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT`
bit set, descriptor pool creation may fail with the error
`VK_ERROR_FRAGMENTATION` if the total number of descriptors across all
pools (including this one) created with this bit set exceeds
`maxUpdateAfterBindDescriptorsInAllPools`, or if fragmentation of the
underlying hardware resources occurs.

If a `pPoolSizes`[i]::`type` is
`VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, a
[VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md) structure in the `pNext`
chain can be used to specify which mutable descriptor types can be
allocated from the pool.
If included in the `pNext` chain,
[VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md)::`pMutableDescriptorTypeLists`[i]
specifies which kind of `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` descriptors
can be allocated from this pool entry.
If [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md) does not exist in the
`pNext` chain, or
[VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md)::`pMutableDescriptorTypeLists`[i]
is out of range, the descriptor pool allocates enough memory to be able to
allocate a `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` descriptor with any
supported [VkDescriptorType](VkDescriptorType.md) as a mutable descriptor.
A mutable descriptor can be allocated from a pool entry if the type list in
[VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md) is a subset of the type list declared
in the descriptor pool, or if the pool entry is created without a descriptor
type list.
Multiple `pPoolSizes` entries with `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`
can be declared.
When multiple such pool entries are present in `pPoolSizes`, they
specify sets of supported descriptor types which either fully overlap,
partially overlap, or are disjoint.
Two sets fully overlap if the sets of supported descriptor types are equal.
If the sets are not disjoint they partially overlap.
A pool entry without a `VkMutableDescriptorTypeListEXT` assigned to it
is considered to partially overlap any other pool entry which has a
`VkMutableDescriptorTypeListEXT` assigned to it.
The application must ensure that partial overlap does not exist in
`pPoolSizes`.

**NOTE**
The requirement of no partial overlap is intended to resolve ambiguity for
validation as there is no confusion which `pPoolSizes` entries will be
allocated from.
An implementation is not expected to depend on this requirement.

### Valid Usage
  * 
    If the [`descriptorPoolOverallocation`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorPoolOverallocation) feature is not enabled, or
    `flags` does not have
    `VK_DESCRIPTOR_POOL_CREATE_ALLOW_OVERALLOCATION_SETS_BIT_NV` set,
    `maxSets` must be greater than `0`
  * 
    If `flags` has the
    `VK_DESCRIPTOR_POOL_CREATE_ALLOW_OVERALLOCATION_SETS_BIT_NV` or
    `VK_DESCRIPTOR_POOL_CREATE_ALLOW_OVERALLOCATION_POOLS_BIT_NV` bits
    set, then [`descriptorPoolOverallocation`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorPoolOverallocation) must be enabled
  * 
    If `flags` has the `VK_DESCRIPTOR_POOL_CREATE_HOST_ONLY_BIT_EXT`
    bit set, then the `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT`
    bit must not be set
  * 
    If
    [VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT](VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT.md)::`mutableDescriptorType`
    is not enabled, `pPoolSizes` must not contain a
    `descriptorType` of `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`
  * 
    If `flags` has the `VK_DESCRIPTOR_POOL_CREATE_HOST_ONLY_BIT_EXT`
    bit set,
    [VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT](VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT.md)::`mutableDescriptorType`
    must be enabled
  * 
    If `pPoolSizes` contains a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, any other
    `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` element in `pPoolSizes` must
    not have sets of supported descriptor types which partially overlap
  * 
    If `pPoolSizes` contains a `descriptorType` of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, the `pNext` chain
    must include a [VkDescriptorPoolInlineUniformBlockCreateInfo](VkDescriptorPoolInlineUniformBlockCreateInfo.md)
    structure whose `maxInlineUniformBlockBindings` member is not zero
  * 
    If a `VkDataGraphProcessingEngineCreateInfoARM` structure is
    included in the `pNext` chain, each member of
    `pProcessingEngines` must be identical to an
    `VkQueueFamilyDataGraphPropertiesARM`::`engine` retrieved from
    [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md) with the
    `physicalDevice` that was used to create `device`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DESCRIPTOR_POOL_CREATE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkDataGraphProcessingEngineCreateInfoARM`, [VkDescriptorPoolInlineUniformBlockCreateInfo](VkDescriptorPoolInlineUniformBlockCreateInfo.md), or [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkDescriptorPoolCreateFlagBits](VkDescriptorPoolCreateFlagBits.md) values
*  If `poolSizeCount` is not `0`, `pPoolSizes` must be a valid pointer to an array of `poolSizeCount` valid [VkDescriptorPoolSize](VkDescriptorPoolSize.md) structures

## See Also

reflink:VK_VERSION_1_0, tlink:VkDescriptorPoolCreateFlags, [VkDescriptorPoolSize](VkDescriptorPoolSize.md), [VkStructureType](VkStructureType.md), [vkCreateDescriptorPool](vkCreateDescriptorPool.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorPoolCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorPoolCreateFlagBits](VkDescriptorPoolCreateFlagBits.md), [VkDescriptorPoolInlineUniformBlockCreateInfo](VkDescriptorPoolInlineUniformBlockCreateInfo.md), [VkDescriptorPoolSize](VkDescriptorPoolSize.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkDescriptorType](VkDescriptorType.md), [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md), [VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT](VkPhysicalDeviceMutableDescriptorTypeFeaturesEXT.md), [VkStructureType](VkStructureType.md), [vkCreateDescriptorPool](vkCreateDescriptorPool.md), [vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphPropertiesARM.md).

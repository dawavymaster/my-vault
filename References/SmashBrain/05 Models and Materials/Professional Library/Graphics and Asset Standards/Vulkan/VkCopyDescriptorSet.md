---
title: "VkCopyDescriptorSet"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkCopyDescriptorSet

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyDescriptorSet - Structure specifying a copy descriptor set operation

## C Specification

The `VkCopyDescriptorSet` structure is defined as:

```c
typedef struct VkCopyDescriptorSet {
    VkStructureType    sType;
    const void*        pNext;
    VkDescriptorSet    srcSet;
    uint32_t           srcBinding;
    uint32_t           srcArrayElement;
    VkDescriptorSet    dstSet;
    uint32_t           dstBinding;
    uint32_t           dstArrayElement;
    uint32_t           descriptorCount;
} VkCopyDescriptorSet;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcSet`, `srcBinding`, and `srcArrayElement` are the source
    set, binding, and array element, respectively.
    If the descriptor binding identified by `srcSet` and
    `srcBinding` has a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then `srcArrayElement`
    specifies the starting byte offset within the binding to copy from.
  * `dstSet`, `dstBinding`, and `dstArrayElement` are the
    destination set, binding, and array element, respectively.
    If the descriptor binding identified by `dstSet` and
    `dstBinding` has a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then `dstArrayElement`
    specifies the starting byte offset within the binding to copy to.
  * `descriptorCount` is the number of descriptors to copy from the
    source to destination.
    If `descriptorCount` is greater than the number of remaining array
    elements in the source or destination binding, those affect consecutive
    bindings in a manner similar to [VkWriteDescriptorSet](VkWriteDescriptorSet.md) above.
    If the descriptor binding identified by `srcSet` and
    `srcBinding` has a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then `descriptorCount`
    specifies the number of bytes to copy and the remaining array elements
    in the source or destination binding refer to the remaining number of
    bytes in those.

## Description

If the [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `dstBinding` is
`VK_DESCRIPTOR_TYPE_MUTABLE_EXT` and `srcBinding` is not
`VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, the new active descriptor type becomes
the descriptor type of `srcBinding`.
If both [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `srcBinding` and
`dstBinding` are `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, the active
descriptor type in each source descriptor is copied into the corresponding
destination descriptor.
The active descriptor type can be different for each source descriptor.

**NOTE**
The intention is that copies to and from mutable descriptors are simple
memcpy operations.
Copies between non-mutable and mutable descriptors are expected to require
one memcpy per descriptor to handle the difference in size, but this use
case with more than one `descriptorCount` is considered rare.

### Valid Usage
  * 
    `srcBinding` must be a valid binding within `srcSet`
  * 
    The sum of `srcArrayElement` and `descriptorCount` must be less
    than or equal to the number of array elements in the descriptor set
    binding specified by `srcBinding`, and all applicable
    [consecutive bindings](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sets-updates-consecutive)
  * 
    `dstBinding` must be a valid binding within `dstSet`
  * 
    The sum of `dstArrayElement` and `descriptorCount` must be less
    than or equal to the number of array elements in the descriptor set
    binding specified by `dstBinding`, and all applicable
    [consecutive bindings](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sets-updates-consecutive)
  * 
    The type of `dstBinding` within `dstSet` must be equal to the
    type of `srcBinding` within `srcSet`
  * 
    If `srcSet` is equal to `dstSet`, then the source and
    destination ranges of descriptors must not overlap, where the ranges
    may include array elements from [consecutive bindings](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sets-updates-consecutive)
  * 
    If the descriptor type of the descriptor set binding specified by
    `srcBinding` is `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`,
    `srcArrayElement` must be an integer multiple of `4`
  * 
    If the descriptor type of the descriptor set binding specified by
    `dstBinding` is `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`,
    `dstArrayElement` must be an integer multiple of `4`
  * 
    If the descriptor type of the descriptor set binding specified by either
    `srcBinding` or `dstBinding` is
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, `descriptorCount`
    must be an integer multiple of `4`
  * 
    If `srcSet`'s layout was created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` flag
    set, then `dstSet`'s layout must also have been created with the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` flag
    set
  * 
    If `srcSet`'s layout was created without
    either the `VK_DESCRIPTOR_SET_LAYOUT_CREATE_HOST_ONLY_POOL_BIT_EXT`
    flag or
    the `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT`
    flag set, then `dstSet`'s layout must have been created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` flag
    set
  * 
    If the descriptor pool from which `srcSet` was allocated was created
    with the `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT` flag set,
    then the descriptor pool from which `dstSet` was allocated must
    also have been created with the
    `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT` flag set
  * 
    If the descriptor pool from which `srcSet` was allocated was created
    without
    either the `VK_DESCRIPTOR_POOL_CREATE_HOST_ONLY_BIT_EXT` flag or
    the `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT` flag set, then
    the descriptor pool from which `dstSet` was allocated must have
    been created without the
    `VK_DESCRIPTOR_POOL_CREATE_UPDATE_AFTER_BIND_BIT` flag set
  * 
    If the descriptor type of the descriptor set binding specified by
    `dstBinding` is `VK_DESCRIPTOR_TYPE_SAMPLER`, then `dstSet`
    must not have been allocated with a layout that included immutable
    samplers for `dstBinding`
  * 
    If [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `dstSet` at
    `dstBinding` is `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, the new active
    descriptor type must exist in the corresponding
    `pMutableDescriptorTypeLists` list for `dstBinding` if the new
    active descriptor type is not `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`
  * 
    If [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `srcSet` at
    `srcBinding` is `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` and the
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `dstSet` at `dstBinding`
    is not `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, the active descriptor type
    for the source descriptor must match the descriptor type of
    `dstBinding`
  * 
    If [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `dstSet` at
    `dstBinding` is `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, and the new
    active descriptor type is `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, the
    `pMutableDescriptorTypeLists` for `srcBinding` and
    `dstBinding` must match exactly

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_DESCRIPTOR_SET`
*  `pNext` must be `NULL`
*  `srcSet` must be a valid `VkDescriptorSet` handle
*  `dstSet` must be a valid `VkDescriptorSet` handle
*  Both of `dstSet`, and `srcSet` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, `VkDescriptorSet`, [VkStructureType](VkStructureType.md), [vkUpdateDescriptorSets](vkUpdateDescriptorSets.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyDescriptorSet).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkStructureType](VkStructureType.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md), [vkUpdateDescriptorSets](vkUpdateDescriptorSets.md).

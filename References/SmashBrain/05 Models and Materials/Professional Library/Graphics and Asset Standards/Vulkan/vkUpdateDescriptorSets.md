---
title: "vkUpdateDescriptorSets"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# vkUpdateDescriptorSets

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkUpdateDescriptorSets - Update the contents of a descriptor set object

## C Specification

Once allocated, descriptor sets can be updated with a combination of write
and copy operations.
To update descriptor sets, call:

```c
void vkUpdateDescriptorSets(
    VkDevice                                    device,
    uint32_t                                    descriptorWriteCount,
    const VkWriteDescriptorSet*                 pDescriptorWrites,
    uint32_t                                    descriptorCopyCount,
    const VkCopyDescriptorSet*                  pDescriptorCopies);
```

## Parameters

  * `device` is the logical device that updates the descriptor sets.
  * `descriptorWriteCount` is the number of elements in the
    `pDescriptorWrites` array.
  * `pDescriptorWrites` is a pointer to an array of
    [VkWriteDescriptorSet](VkWriteDescriptorSet.md) structures describing the descriptor sets to
    write to.
  * `descriptorCopyCount` is the number of elements in the
    `pDescriptorCopies` array.
  * `pDescriptorCopies` is a pointer to an array of
    [VkCopyDescriptorSet](VkCopyDescriptorSet.md) structures describing the descriptor sets to
    copy between.

## Description

The operations described by `pDescriptorWrites` are performed first,
followed by the operations described by `pDescriptorCopies`.
Within each array, the operations are performed in the order they appear in
the array.

Each element in the `pDescriptorWrites` array describes an operation
updating the descriptor set using descriptors for resources specified in the
structure.

Each element in the `pDescriptorCopies` array is a
[VkCopyDescriptorSet](VkCopyDescriptorSet.md) structure describing an operation copying
descriptors between sets.

If the `dstSet` member of any element of `pDescriptorWrites` or
`pDescriptorCopies` is bound, accessed, or modified by any command that
was recorded to a command buffer which is currently in the
[recording or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle),
and any of the descriptor bindings that are updated were not created with
the `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` or
`VK_DESCRIPTOR_BINDING_UPDATE_UNUSED_WHILE_PENDING_BIT` bits set,
that command buffer becomes [invalid](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

Copying a descriptor from a descriptor set does not constitute a use of the
referenced resource or view, as it is the reference itself that is copied.
Applications can copy a descriptor referencing a destroyed resource, and it
can copy an undefined: descriptor.
The destination descriptor becomes undefined: in both cases.

### Valid Usage
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` or
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`, elements of the
    `pTexelBufferView` member of `pDescriptorWrites`[i] must have
    been created on `device`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`,
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`,
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`, or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`, the `buffer` member
    of any element of the `pBufferInfo` member of
    `pDescriptorWrites`[i] must have been created on `device`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_SAMPLER` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and `dstSet` was
    not allocated with a layout that included immutable samplers for
    `dstBinding` with `descriptorType`, the `sampler` member of
    any element of the `pImageInfo` member of `pDescriptorWrites`[i]
    must have been created on `device`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`,
    `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM`,
    or `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` the `imageView`
    member of any element of the `pImageInfo` member of
    `pDescriptorWrites`[i] must have been created on `device`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR`, elements of the
    `pAccelerationStructures` member of a
    `VkWriteDescriptorSetAccelerationStructureKHR` structure in the
    `pNext` chain of `pDescriptorWrites`[i] must have been created
    on `device`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV`, elements of the
    `pAccelerationStructures` member of a
    `VkWriteDescriptorSetAccelerationStructureNV` structure in the
    `pNext` chain of `pDescriptorWrites`[i] must have been created
    on `device`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_TENSOR_ARM`, elements of the `pTensorViews`
    member of a `VkWriteDescriptorSetTensorARM` structure in the
    `pNext` chain of `pDescriptorWrites`[i] must have been created
    on `device`
  * 
    For each element $i$ where
    `pDescriptorWrites`[i].`descriptorType` is
    `VK_DESCRIPTOR_TYPE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`,
    `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM`,
    or `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`,
    `pDescriptorWrites`[i].`pImageInfo` must be a valid pointer to
    an array of `pDescriptorWrites`[i].`descriptorCount` valid
    [VkDescriptorImageInfo](VkDescriptorImageInfo.md) structures
  * 
    The `dstSet` member of each element of `pDescriptorWrites` or
    `pDescriptorCopies`
    for bindings which were created without the
    `VK_DESCRIPTOR_BINDING_UPDATE_AFTER_BIND_BIT` or
    `VK_DESCRIPTOR_BINDING_UPDATE_UNUSED_WHILE_PENDING_BIT` bits set
    must not be used by any command that was recorded to a command buffer
    which is in the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    Host access to `pDescriptorWrites`[i].`dstSet` and
    `pDescriptorCopies`[i].`dstSet` must be
    [externally synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-threadingbehavior)
    unless explicitly denoted otherwise for specific flags

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `descriptorWriteCount` is not `0`, `pDescriptorWrites` must be a valid pointer to an array of `descriptorWriteCount` valid [VkWriteDescriptorSet](VkWriteDescriptorSet.md) structures
*  If `descriptorCopyCount` is not `0`, `pDescriptorCopies` must be a valid pointer to an array of `descriptorCopyCount` valid [VkCopyDescriptorSet](VkCopyDescriptorSet.md) structures

## See Also

reflink:VK_VERSION_1_0, [VkCopyDescriptorSet](VkCopyDescriptorSet.md), `VkDevice`, [VkWriteDescriptorSet](VkWriteDescriptorSet.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkUpdateDescriptorSets).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyDescriptorSet](VkCopyDescriptorSet.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md).

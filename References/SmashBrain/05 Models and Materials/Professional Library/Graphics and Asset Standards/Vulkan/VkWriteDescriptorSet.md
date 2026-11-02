---
title: "VkWriteDescriptorSet"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkWriteDescriptorSet

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkWriteDescriptorSet - Structure specifying the parameters of a descriptor set write operation

## C Specification

The `VkWriteDescriptorSet` structure is defined as:

```c
typedef struct VkWriteDescriptorSet {
    VkStructureType                  sType;
    const void*                      pNext;
    VkDescriptorSet                  dstSet;
    uint32_t                         dstBinding;
    uint32_t                         dstArrayElement;
    uint32_t                         descriptorCount;
    VkDescriptorType                 descriptorType;
    const VkDescriptorImageInfo*     pImageInfo;
    const VkDescriptorBufferInfo*    pBufferInfo;
    const VkBufferView*              pTexelBufferView;
} VkWriteDescriptorSet;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `dstSet` is the destination descriptor set to update.
  * `dstBinding` is the descriptor binding within that set.
  * `dstArrayElement` is the starting element in that array.
    If the descriptor binding identified by `dstSet` and
    `dstBinding` has a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` then `dstArrayElement`
    specifies the starting byte offset within the binding.
  * `descriptorCount` is the number of descriptors to update.
    If the descriptor binding identified by `dstSet` and
    `dstBinding` has a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, then
    `descriptorCount` specifies the number of bytes to update.
    Otherwise,
    `descriptorCount` is one of
    * the number of elements in `pImageInfo`
    * the number of elements in `pBufferInfo`
    * the number of elements in `pTexelBufferView`
    * a value matching the `dataSize` member of a
     [VkWriteDescriptorSetInlineUniformBlock](VkWriteDescriptorSetInlineUniformBlock.md) structure in the
     `pNext` chain
    * a value matching the `accelerationStructureCount` of a
`VkWriteDescriptorSetAccelerationStructureKHR`
or
`VkWriteDescriptorSetAccelerationStructureNV`
     structure in the `pNext` chain
    * a value matching the `descriptorCount` of a
     `VkWriteDescriptorSetTensorARM` structure in the `pNext` chain
  * `descriptorType` is a [VkDescriptorType](VkDescriptorType.md) specifying the type of
    each descriptor in `pImageInfo`, `pBufferInfo`, or
    `pTexelBufferView`, as described below.
    If [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `dstSet` at
    `dstBinding` is not equal to `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`,
    `descriptorType` must
    be the same type as the `descriptorType` specified in
    [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `dstSet` at `dstBinding`.
    The type of the descriptor also controls which array the descriptors are
    taken from.
  * `pImageInfo` is a pointer to an array of [VkDescriptorImageInfo](VkDescriptorImageInfo.md)
    structures or is ignored, as described below.
  * `pBufferInfo` is a pointer to an array of
    [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md) structures or is ignored, as described
    below.
  * `pTexelBufferView` is a pointer to an array of `VkBufferView`
    handles as described in the [Buffer Views](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-views)
    section or is ignored, as described below.

## Description

Members of `pImageInfo`, `pBufferInfo` and `pTexelBufferView`
are only accessed by the implementation when they correspond to a descriptor
type being defined - otherwise they are ignored.
The members accessed are as follows for each descriptor type:

  * For `VK_DESCRIPTOR_TYPE_SAMPLER`, only the `sampler` member of
    each element of `VkWriteDescriptorSet`::`pImageInfo` is
    accessed.
  * For `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`,
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, or
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`, only the `imageView` and
    `imageLayout` members of each element of
    `VkWriteDescriptorSet`::`pImageInfo` are accessed.
  * For `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, all members of each
    element of `VkWriteDescriptorSet`::`pImageInfo` are accessed.
  * For `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`,
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`,
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`, or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`, all members of each
    element of `VkWriteDescriptorSet`::`pBufferInfo` are accessed.
  * For `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` or
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`, each element of
    `VkWriteDescriptorSet`::`pTexelBufferView` is accessed.

When updating descriptor sets with a `descriptorType` of
`VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, none of the `pImageInfo`,
`pBufferInfo`, or `pTexelBufferView` members are accessed, instead
the source data of the descriptor update operation is taken from the
[VkWriteDescriptorSetInlineUniformBlock](VkWriteDescriptorSetInlineUniformBlock.md) structure in the `pNext`
chain of `VkWriteDescriptorSet`.
When updating descriptor sets with a `descriptorType` of
`VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR`, none of the
`pImageInfo`, `pBufferInfo`, or `pTexelBufferView` members are
accessed, instead the source data of the descriptor update operation is
taken from the `VkWriteDescriptorSetAccelerationStructureKHR` structure
in the `pNext` chain of `VkWriteDescriptorSet`.
When updating descriptor sets with a `descriptorType` of
`VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV`, none of the
`pImageInfo`, `pBufferInfo`, or `pTexelBufferView` members are
accessed, instead the source data of the descriptor update operation is
taken from the `VkWriteDescriptorSetAccelerationStructureNV` structure
in the `pNext` chain of `VkWriteDescriptorSet`.
When updating descriptor sets with a `descriptorType` of
`VK_DESCRIPTOR_TYPE_TENSOR_ARM`, none of the `pImageInfo`,
`pBufferInfo`, or `pTexelBufferView` members are accessed, instead
the source data of the descriptor update operation is taken from the
instance of `VkWriteDescriptorSetTensorARM` in the `pNext` chain of
`VkWriteDescriptorSet`.

If the [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is enabled,
the buffer,
acceleration structure,
tensor,
imageView, or bufferView can be dlink:VK_NULL_HANDLE.
Loads from a null descriptor return zero values and stores and atomics to a
null descriptor are discarded.
A null acceleration structure descriptor results in the miss shader being
invoked.

If the destination descriptor is a mutable descriptor, the active descriptor
type for the destination descriptor becomes `descriptorType`.

## Consecutive Binding Updates

If the `dstBinding` has fewer than `descriptorCount` array elements
remaining starting from `dstArrayElement`, then the remainder will be
used to update the subsequent binding - $`dstBinding`+1$ starting at
array element zero.
If a binding has a `descriptorCount` of zero, it is skipped.
This behavior applies recursively, with the update affecting consecutive
bindings as needed to update all `descriptorCount` descriptors.
Consecutive bindings must have identical [VkDescriptorType](VkDescriptorType.md),
tlink:VkShaderStageFlags,
[VkDescriptorBindingFlagBits](VkDescriptorBindingFlagBits.md),
and immutable samplers references.
In addition, if the [VkDescriptorType](VkDescriptorType.md) is
`VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, the supported descriptor types in
[VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md) must be equally defined.

**NOTE**
The same behavior applies to bindings with a descriptor type of
`VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` where `descriptorCount`
specifies the number of bytes to update while `dstArrayElement`
specifies the starting byte offset, thus in this case if the
`dstBinding` has a smaller byte size than the sum of
`dstArrayElement` and `descriptorCount`, then the remainder will be
used to update the subsequent binding - $`dstBinding`+1$ starting at
offset zero.
This falls out as a special case of the above rule.

### Valid Usage
  * 
    `dstBinding` must be less than or equal to the maximum value of
    `binding` of all [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) structures
    specified when `dstSet`'s descriptor set layout was created
  * 
    `dstBinding` must be a binding with a non-zero
    `descriptorCount`
  * 
    `dstBinding` must be a binding with a non-zero
    [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md)::`bindingCount`
  * 
    All consecutive bindings updated via a single `VkWriteDescriptorSet`
    structure, except those with a `descriptorCount` of zero, must have
    identical `descriptorType`
  * 
    All consecutive bindings updated via a single `VkWriteDescriptorSet`
    structure, except those with a `descriptorCount` of zero, must have
    identical `stageFlags`
  * 
    All consecutive bindings updated via a single `VkWriteDescriptorSet`
    structure, except those with a `descriptorCount` of zero, must all
    either use immutable samplers or must all not use immutable samplers
  * 
    All consecutive bindings updated via a single `VkWriteDescriptorSet`
    structure, except those with a `descriptorCount` of zero, must have
    identical [VkDescriptorBindingFlagBits](VkDescriptorBindingFlagBits.md)
  * 
    `descriptorType` must match the type of `dstBinding` within
    `dstSet`
  * 
    `dstSet` must be a valid `VkDescriptorSet` handle
  * 
    The sum of `dstArrayElement` and `descriptorCount` must be less
    than or equal to the number of array elements in the descriptor set
    binding specified by `dstBinding`, and all applicable
    [consecutive bindings](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sets-updates-consecutive)
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, `dstArrayElement`
    must be an integer multiple of `4`
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, `descriptorCount`
    must be an integer multiple of `4`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`
    or `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`, each element of
    `pTexelBufferView` must be either a valid `VkBufferView` handle
    or dlink:VK_NULL_HANDLE
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`
    or `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, each element of `pTexelBufferView` must not be
    dlink:VK_NULL_HANDLE
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`,
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`,
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`, or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`, `pBufferInfo` must
    be a valid pointer to an array of `descriptorCount` valid
    [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md) structures
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_SAMPLER` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and `dstSet` was
    not allocated with a layout that included immutable samplers for
    `dstBinding` with `descriptorType`, the `sampler` member of
    each element of `pImageInfo` must be a valid `VkSampler` object
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, or
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, the `imageView` member of
    each element of `pImageInfo` must be either a valid
    `VkImageView` handle or dlink:VK_NULL_HANDLE
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`,
    `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, or
    `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, and the
    [`nullDescriptor`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-nullDescriptor) feature is not
    enabled, the `imageView` member of each element of `pImageInfo`
    must not be dlink:VK_NULL_HANDLE
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM`,
    `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM`, or
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`, then the `imageView`
    member of each element of `pImageInfo` must not be
    dlink:VK_NULL_HANDLE
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK`, the `pNext` chain
    must include a [VkWriteDescriptorSetInlineUniformBlock](VkWriteDescriptorSetInlineUniformBlock.md) structure
    whose `dataSize` member equals `descriptorCount`
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR`, the `pNext`
    chain must include a `VkWriteDescriptorSetAccelerationStructureKHR`
    structure whose `accelerationStructureCount` member equals
    `descriptorCount`
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV`, the `pNext`
    chain must include a `VkWriteDescriptorSetAccelerationStructureNV`
    structure whose `accelerationStructureCount` member equals
    `descriptorCount`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_TENSOR_ARM`, the
    `pNext` chain must include a `VkWriteDescriptorSetTensorARM`
    structure whose `tensorViewCount` member equals
    `descriptorCount`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE`, then
    the `imageView` member of each `pImageInfo` element must have
    been created without a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure in
    its `pNext` chain
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and if any element of
    `pImageInfo` has an `imageView` member that was created with a
    [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure in its `pNext` chain,
    then `dstSet` must have been allocated with a layout that included
    immutable samplers for `dstBinding`, and the corresponding immutable
    sampler must have been created with an
    [identically defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined)
    [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) object
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, and `dstSet` was
    allocated with a layout that included immutable samplers for
    `dstBinding`, then the `imageView` member of each element of
    `pImageInfo` which corresponds to an immutable sampler that enables
    [sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion) must have been
    created with a [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) structure in its
    `pNext` chain with an [identically
    defined](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#glossary-identically-defined) [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md) to the corresponding
    immutable sampler
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, `dstSet` was
    allocated with a layout that included immutable samplers for
    `dstBinding`, and those samplers enable
    [sampler {YCbCr} conversion](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#samplers-YCbCr-conversion), then
    `imageView` must not be dlink:VK_NULL_HANDLE
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` or
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`, the `offset` member
    of each element of `pBufferInfo` must be a multiple of
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`minUniformBufferOffsetAlignment`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`, the `offset` member
    of each element of `pBufferInfo` must be a multiple of
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`minStorageBufferOffsetAlignment`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER`,
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`,
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER`, or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`, and the `buffer`
    member of any element of `pBufferInfo` is the handle of a non-sparse
    buffer, then that buffer must be bound completely and contiguously to a
    single `VkDeviceMemory` object
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` or
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`, the `buffer` member
    of each element of `pBufferInfo` must have been created with the
    `VK_BUFFER_USAGE_UNIFORM_BUFFER_BIT` usage flag set
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`, the `buffer` member
    of each element of `pBufferInfo` must have been created with the
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage flag set
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` or
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC`, the `range` member
    of each element of `pBufferInfo`, or the
    [effective range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#buffer-info-effective-range) if `range` is
    `VK_WHOLE_SIZE`, must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxUniformBufferRange`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`,
    and the [`shader64BitIndexing`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shader64BitIndexing)
    feature is not enabled,
    the `range` member of each element of `pBufferInfo`, or the
    [effective range](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#buffer-info-effective-range) if `range` is
    `VK_WHOLE_SIZE`, must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxStorageBufferRange`
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER`, the
    `pTexelBufferView` [buffer view
    usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-views-usage) must include `VK_BUFFER_USAGE_UNIFORM_TEXEL_BUFFER_BIT`
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER`, the
    `pTexelBufferView` [buffer view
    usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-views-usage) must include `VK_BUFFER_USAGE_STORAGE_TEXEL_BUFFER_BIT`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE` or
    `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`, the `imageView` member of
    each element of `pImageInfo` must have been created with the
    [identity swizzle](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-image-views-identity-mappings)
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` or
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER`, the `imageView`
    member of each element of `pImageInfo` must have been created with
    the `VK_IMAGE_USAGE_SAMPLED_BIT` usage flag set
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` the
    `imageLayout` member of each element of `pImageInfo` must be a
    member of the list given in [Sampled Image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sampledimage)
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` the `imageLayout`
    member of each element of `pImageInfo` must be a member of the list
    given in [Combined Image Sampler](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-combinedimagesampler)
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` the
    `imageLayout` member of each element of `pImageInfo` must be a
    member of the list given in [Input
    Attachment](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-inputattachment)
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE` the
    `imageLayout` member of each element of `pImageInfo` must be a
    member of the list given in [Storage Image](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storageimage)
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`,
    the `imageView` member of each element of `pImageInfo` must
    have been created with the `VK_IMAGE_USAGE_INPUT_ATTACHMENT_BIT`
    usage flag set
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE`, the
    `imageView` member of each element of `pImageInfo` must have
    been created with the `VK_IMAGE_USAGE_STORAGE_BIT` usage flag set
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_SAMPLER`, then
    `dstSet` must not have been allocated with a layout that included
    immutable samplers for `dstBinding`
  * 
    If the [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md) for `dstSet` at
    `dstBinding` is `VK_DESCRIPTOR_TYPE_MUTABLE_EXT`, the new active
    descriptor type `descriptorType` must exist in the corresponding
    `pMutableDescriptorTypeLists` list for `dstBinding`
  * 
    If `descriptorType` is `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT`,
    the `imageView` member of each element of `pImageInfo` must
    have either been created without a [VkImageViewMinLodCreateInfoEXT](VkImageViewMinLodCreateInfoEXT.md)
    included in the `pNext` chain or with a
    [VkImageViewMinLodCreateInfoEXT](VkImageViewMinLodCreateInfoEXT.md)::`minLod` of `0.0`
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM`, the `imageView`
    member of each element of `pImageInfo` must have been created with
    a view created with an `image` created with the
    `VK_IMAGE_USAGE_SAMPLE_WEIGHT_BIT_QCOM` usage flag set
  * 
    If `descriptorType` is
    `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM`, the `imageView`
    member of each element of `pImageInfo` must have been created with
    a view created with an `image` created with the
    `VK_IMAGE_USAGE_SAMPLE_BLOCK_MATCH_BIT_QCOM` usage flag set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_WRITE_DESCRIPTOR_SET`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkWriteDescriptorSetAccelerationStructureKHR`, `VkWriteDescriptorSetAccelerationStructureNV`, [VkWriteDescriptorSetInlineUniformBlock](VkWriteDescriptorSetInlineUniformBlock.md), [VkWriteDescriptorSetPartitionedAccelerationStructureNV](VkWriteDescriptorSetPartitionedAccelerationStructureNV.md), or `VkWriteDescriptorSetTensorARM`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `descriptorType` must be a valid [VkDescriptorType](VkDescriptorType.md) value
*  `descriptorCount` must be greater than `0`
*  Both of `dstSet`, and the elements of `pTexelBufferView` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, `VkBufferView`, [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), `VkDescriptorSet`, [VkDescriptorType](VkDescriptorType.md), [VkPushDescriptorSetInfo](VkPushDescriptorSetInfo.md), [VkStructureType](VkStructureType.md), [vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md), [vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md), [vkUpdateDescriptorSets](vkUpdateDescriptorSets.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkWriteDescriptorSet).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorBindingFlagBits](VkDescriptorBindingFlagBits.md), [VkDescriptorBufferInfo](VkDescriptorBufferInfo.md), [VkDescriptorImageInfo](VkDescriptorImageInfo.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkDescriptorSetLayoutCreateInfo](VkDescriptorSetLayoutCreateInfo.md), [VkDescriptorType](VkDescriptorType.md), [VkImageViewMinLodCreateInfoEXT](VkImageViewMinLodCreateInfoEXT.md), [VkMutableDescriptorTypeCreateInfoEXT](VkMutableDescriptorTypeCreateInfoEXT.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPushDescriptorSetInfo](VkPushDescriptorSetInfo.md), [VkSamplerYcbcrConversionInfo](VkSamplerYcbcrConversionInfo.md), [VkStructureType](VkStructureType.md), [VkWriteDescriptorSetInlineUniformBlock](VkWriteDescriptorSetInlineUniformBlock.md), [VkWriteDescriptorSetPartitionedAccelerationStructureNV](VkWriteDescriptorSetPartitionedAccelerationStructureNV.md), [vkCmdPushDescriptorSet](vkCmdPushDescriptorSet.md), [vkUpdateDescriptorSets](vkUpdateDescriptorSets.md).

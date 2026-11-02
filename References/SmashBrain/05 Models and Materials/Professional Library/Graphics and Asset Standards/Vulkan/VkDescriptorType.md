---
title: "VkDescriptorType"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptors.adoc"
license: "CC-BY-4.0"
---

# VkDescriptorType

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptors.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDescriptorType - Specifies the type of a descriptor in a descriptor set

## C Specification

Possible descriptor types are:

```c
typedef enum VkDescriptorType {
    VK_DESCRIPTOR_TYPE_SAMPLER = 0,
    VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER = 1,
    VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE = 2,
    VK_DESCRIPTOR_TYPE_STORAGE_IMAGE = 3,
    VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER = 4,
    VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER = 5,
    VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER = 6,
    VK_DESCRIPTOR_TYPE_STORAGE_BUFFER = 7,
    VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC = 8,
    VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC = 9,
    VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT = 10,
  // Provided by VK_VERSION_1_3
    VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK = 1000138000,
  // Provided by VK_KHR_acceleration_structure
    VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR = 1000150000,
  // Provided by VK_NV_ray_tracing
    VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV = 1000165000,
  // Provided by VK_QCOM_image_processing
    VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM = 1000440000,
  // Provided by VK_QCOM_image_processing
    VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM = 1000440001,
  // Provided by VK_ARM_tensors
    VK_DESCRIPTOR_TYPE_TENSOR_ARM = 1000460000,
  // Provided by VK_EXT_mutable_descriptor_type
    VK_DESCRIPTOR_TYPE_MUTABLE_EXT = 1000351000,
  // Provided by VK_NV_partitioned_acceleration_structure
    VK_DESCRIPTOR_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_NV = 1000570000,
  // Provided by VK_EXT_inline_uniform_block
    VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK_EXT = VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK,
  // Provided by VK_VALVE_mutable_descriptor_type
    VK_DESCRIPTOR_TYPE_MUTABLE_VALVE = VK_DESCRIPTOR_TYPE_MUTABLE_EXT,
} VkDescriptorType;
```

## Description

  * `VK_DESCRIPTOR_TYPE_SAMPLER` specifies a [sampler descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sampler).
  * `VK_DESCRIPTOR_TYPE_COMBINED_IMAGE_SAMPLER` specifies a
    [combined image sampler descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-combinedimagesampler).
  * `VK_DESCRIPTOR_TYPE_SAMPLED_IMAGE` specifies a
    [sampled image descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-sampledimage).
  * `VK_DESCRIPTOR_TYPE_STORAGE_IMAGE` specifies a
    [storage image descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storageimage).
  * `VK_DESCRIPTOR_TYPE_UNIFORM_TEXEL_BUFFER` specifies a
    [uniform texel buffer descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-uniformtexelbuffer).
  * `VK_DESCRIPTOR_TYPE_STORAGE_TEXEL_BUFFER` specifies a
    [storage texel buffer descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagetexelbuffer).
  * `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER` specifies a
    [uniform buffer descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-uniformbuffer).
  * `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER` specifies a
    [storage buffer descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagebuffer).
  * `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` specifies a
    [dynamic uniform buffer descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-uniformbufferdynamic).
  * `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC` specifies a
    [dynamic storage buffer descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagebufferdynamic).
  * `VK_DESCRIPTOR_TYPE_INPUT_ATTACHMENT` specifies an
    [input attachment descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-inputattachment).
  * `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` specifies an
    [inline uniform block](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-inlineuniformblock).
  * `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_KHR` specifies an
    [acceleration structure
    descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-accelerationstructure).
  * `VK_DESCRIPTOR_TYPE_ACCELERATION_STRUCTURE_NV` specifies an
    [acceleration structure
    descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-accelerationstructure).
  * `VK_DESCRIPTOR_TYPE_MUTABLE_EXT` specifies a [descriptor of mutable type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-mutable).
  * `VK_DESCRIPTOR_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_NV` specifies
    a [partitioned
    acceleration structure descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-partitionedaccelerationstructure).
  * `VK_DESCRIPTOR_TYPE_SAMPLE_WEIGHT_IMAGE_QCOM` specifies a
    [sampled weight image descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-weightimage).
  * `VK_DESCRIPTOR_TYPE_BLOCK_MATCH_IMAGE_QCOM` specifies a
    [block matching image descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-blockmatch).
  * `VK_DESCRIPTOR_TYPE_TENSOR_ARM` specifies a
    [storage tensor descriptor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-storagetensor).

## See Also

reflink:VK_VERSION_1_0, `VkDescriptorGetInfoEXT`, [VkDescriptorPoolSize](VkDescriptorPoolSize.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkDescriptorUpdateTemplateEntry](VkDescriptorUpdateTemplateEntry.md), `VkImageViewHandleInfoNVX`, `VkMutableDescriptorTypeListEXT`, [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md), [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDescriptorType).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorPoolSize](VkDescriptorPoolSize.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkDescriptorUpdateTemplateEntry](VkDescriptorUpdateTemplateEntry.md), [VkResourceDescriptorInfoEXT](VkResourceDescriptorInfoEXT.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md), [vkGetPhysicalDeviceDescriptorSizeEXT](vkGetPhysicalDeviceDescriptorSizeEXT.md).

---
title: "VkSpirvResourceTypeFlagBitsEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc"
license: "CC-BY-4.0"
---

# VkSpirvResourceTypeFlagBitsEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorheaps.adoc). Copyright 2024-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSpirvResourceTypeFlagBitsEXT - Bitmask specifying different SPIR-V resource declarations

## C Specification

Bits which can be set in
[VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md)::`resourceMask`, are:

```c
typedef enum VkSpirvResourceTypeFlagBitsEXT {
    VK_SPIRV_RESOURCE_TYPE_ALL_EXT = 0x7FFFFFFF,
    VK_SPIRV_RESOURCE_TYPE_SAMPLER_BIT_EXT = 0x00000001,
    VK_SPIRV_RESOURCE_TYPE_SAMPLED_IMAGE_BIT_EXT = 0x00000002,
    VK_SPIRV_RESOURCE_TYPE_READ_ONLY_IMAGE_BIT_EXT = 0x00000004,
    VK_SPIRV_RESOURCE_TYPE_READ_WRITE_IMAGE_BIT_EXT = 0x00000008,
    VK_SPIRV_RESOURCE_TYPE_COMBINED_SAMPLED_IMAGE_BIT_EXT = 0x00000010,
    VK_SPIRV_RESOURCE_TYPE_UNIFORM_BUFFER_BIT_EXT = 0x00000020,
    VK_SPIRV_RESOURCE_TYPE_READ_ONLY_STORAGE_BUFFER_BIT_EXT = 0x00000040,
    VK_SPIRV_RESOURCE_TYPE_READ_WRITE_STORAGE_BUFFER_BIT_EXT = 0x00000080,
  // Provided by VK_EXT_descriptor_heap with VK_KHR_ray_tracing_pipeline or VK_NV_ray_tracing
    VK_SPIRV_RESOURCE_TYPE_ACCELERATION_STRUCTURE_BIT_EXT = 0x00000100,
  // Provided by VK_EXT_descriptor_heap with VK_ARM_tensors
    VK_SPIRV_RESOURCE_TYPE_TENSOR_BIT_ARM = 0x00000200,
} VkSpirvResourceTypeFlagBitsEXT;
```

## Description

  * `VK_SPIRV_RESOURCE_TYPE_ALL_EXT` specifies that all resource
    declarations are included.
  * `VK_SPIRV_RESOURCE_TYPE_SAMPLER_BIT_EXT` specifies
    `OpTypeSampler` variables.
  * `VK_SPIRV_RESOURCE_TYPE_SAMPLED_IMAGE_BIT_EXT` specifies
    `OpTypeImage` variables with a `Sampled` parameter of 1.
  * `VK_SPIRV_RESOURCE_TYPE_READ_ONLY_IMAGE_BIT_EXT` specifies
    `OpTypeImage` variables with a `Sampled` parameter of 2 and
    decorated with `NonWritable`.
  * `VK_SPIRV_RESOURCE_TYPE_READ_WRITE_IMAGE_BIT_EXT` specifies
    `OpTypeImage` variables with a `Sampled` parameter of 2 and not
    decorated with `NonWritable`.
  * `VK_SPIRV_RESOURCE_TYPE_COMBINED_SAMPLED_IMAGE_BIT_EXT` specifies
    `OpTypeSampledImage` variables.
  * `VK_SPIRV_RESOURCE_TYPE_UNIFORM_BUFFER_BIT_EXT` specifies
    `OpTypeStruct` variables in the `Uniform` storage class decorated
    with `Block`.
  * `VK_SPIRV_RESOURCE_TYPE_READ_ONLY_STORAGE_BUFFER_BIT_EXT` specifies
    `OpTypeStruct` variables either in the `StorageBuffer` storage
    class decorated with `Block` or in the `Uniform` storage class
    decorated with `BufferBlock`, and decorated with `NonWritable`.
  * `VK_SPIRV_RESOURCE_TYPE_READ_WRITE_STORAGE_BUFFER_BIT_EXT` specifies
    `OpTypeStruct` variables either in the `StorageBuffer` storage
    class decorated with `Block` or in the `Uniform` storage class
    decorated with `BufferBlock`, but not decorated with
    `NonWritable`.
  * `VK_SPIRV_RESOURCE_TYPE_ACCELERATION_STRUCTURE_BIT_EXT` specifies
    `OpTypeAccelerationStructureKHR` variables.
  * `VK_SPIRV_RESOURCE_TYPE_TENSOR_BIT_ARM` specifies
    `OpTypeTensorARM` variables.

## See Also

reflink:VK_EXT_descriptor_heap, tlink:VkSpirvResourceTypeFlagsEXT

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSpirvResourceTypeFlagBitsEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetAndBindingMappingEXT](VkDescriptorSetAndBindingMappingEXT.md).

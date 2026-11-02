---
title: "VkPhysicalDeviceTensorPropertiesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceTensorPropertiesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/limits.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceTensorPropertiesARM - Structure describing the tensor properties of a physical device

## C Specification

The `VkPhysicalDeviceTensorPropertiesARM` structure is defined as:

```c
typedef struct VkPhysicalDeviceTensorPropertiesARM {
    VkStructureType       sType;
    void*                 pNext;
    uint32_t              maxTensorDimensionCount;
    uint64_t              maxTensorElements;
    uint64_t              maxPerDimensionTensorElements;
    int64_t               maxTensorStride;
    uint64_t              maxTensorSize;
    uint32_t              maxTensorShaderAccessArrayLength;
    uint32_t              maxTensorShaderAccessSize;
    uint32_t              maxDescriptorSetStorageTensors;
    uint32_t              maxPerStageDescriptorSetStorageTensors;
    uint32_t              maxDescriptorSetUpdateAfterBindStorageTensors;
    uint32_t              maxPerStageDescriptorUpdateAfterBindStorageTensors;
    VkBool32              shaderStorageTensorArrayNonUniformIndexingNative;
    VkShaderStageFlags    shaderTensorSupportedStages;
} VkPhysicalDeviceTensorPropertiesARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  *  `maxTensorDimensionCount` is the
    maximum number of dimensions that can be specified in the
    `dimensionCount` member of [VkTensorDescriptionARM](VkTensorDescriptionARM.md).
  *  `maxTensorElements` is the maximum
    number of data elements in a created tensor as specified in the
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md) of [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md).
    The number of data elements in a tensor is computed as the product of
    $`pDimensions`[i]$ for all $0 {leq} i {leq}
    dimensionCount-1$.
  * 
    `maxPerDimensionTensorElements` is the maximum number of data
    elements alongside any dimension of a tensor.
  *  `maxTensorStride` is the maximum value
    for a tensor stride that can be used in
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pStrides`.
  *  `maxTensorSize` is the maximum size, in
    bytes, of a tensor.
  * 
    `maxTensorShaderAccessArrayLength` is the maximum number of elements
    in an array returned by `OpTensorReadARM` or consumed by
    `OpTensorWriteARM`.
  *  `maxTensorShaderAccessSize` is
    the maximum size in bytes of the data that can be read from a tensor
    with `OpTensorReadARM` or written to a tensor with
    `OpTensorWriteARM`.
  * 
    `maxDescriptorSetStorageTensors` is the maximum number of tensors
    that can be included in descriptor bindings in a pipeline layout across
    all pipeline shader stages and descriptor set numbers.
    Descriptors with a type of `VK_DESCRIPTOR_TYPE_TENSOR_ARM` count
    against this limit.
  * 
    `maxPerStageDescriptorSetStorageTensors` is the maximum number of
    tensors that can be accessible to a single shader stage in a pipeline
    layout.
    Descriptors with a type of `VK_DESCRIPTOR_TYPE_TENSOR_ARM` count
    against this limit.
    A descriptor is accessible to a pipeline shader stage when the
    `stageFlags` member of the [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md)
    structure has the bit for that shader stage set.
  * 
    `maxDescriptorSetUpdateAfterBindStorageTensors` is similar to
    `maxDescriptorSetStorageTensors` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * 
    `maxPerStageDescriptorUpdateAfterBindStorageTensors` is similar to
    `maxPerStageDescriptorSetStorageTensors` but counts descriptors from
    descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * 
    `shaderStorageTensorArrayNonUniformIndexingNative` is a boolean
    value indicating whether storage tensor descriptors natively support
    nonuniform indexing.
    If this is `VK_FALSE`, then a single dynamic instance of an
    instruction that nonuniformly indexes an array of storage tensors may
    execute multiple times in order to access all the descriptors.
  *  `shaderTensorSupportedStages`
    is a bitfield of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) describing the shader
    stages that can access tensor resources.
    `shaderTensorSupportedStages` will have the
    `VK_SHADER_STAGE_COMPUTE_BIT` bit set if any of the physical
    device's queues support `VK_QUEUE_COMPUTE_BIT`.

## Description

If the `VkPhysicalDeviceTensorPropertiesARM` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_TENSOR_PROPERTIES_ARM`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_ARM_tensors, `VkBool32`, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceTensorPropertiesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDescriptorSetLayoutBinding](VkDescriptorSetLayoutBinding.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md).

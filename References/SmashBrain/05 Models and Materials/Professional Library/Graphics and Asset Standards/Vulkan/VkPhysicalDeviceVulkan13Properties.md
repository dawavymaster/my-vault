---
title: "VkPhysicalDeviceVulkan13Properties"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc"
license: "CC-BY-4.0"
---

# VkPhysicalDeviceVulkan13Properties

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/devsandqueues.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPhysicalDeviceVulkan13Properties - Structure specifying physical device properties for functionality promoted to Vulkan 1.3

## C Specification

The `VkPhysicalDeviceVulkan13Properties` structure is defined as:

```c
typedef struct VkPhysicalDeviceVulkan13Properties {
    VkStructureType       sType;
    void*                 pNext;
    uint32_t              minSubgroupSize;
    uint32_t              maxSubgroupSize;
    uint32_t              maxComputeWorkgroupSubgroups;
    VkShaderStageFlags    requiredSubgroupSizeStages;
    uint32_t              maxInlineUniformBlockSize;
    uint32_t              maxPerStageDescriptorInlineUniformBlocks;
    uint32_t              maxPerStageDescriptorUpdateAfterBindInlineUniformBlocks;
    uint32_t              maxDescriptorSetInlineUniformBlocks;
    uint32_t              maxDescriptorSetUpdateAfterBindInlineUniformBlocks;
    uint32_t              maxInlineUniformTotalSize;
    VkBool32              integerDotProduct8BitUnsignedAccelerated;
    VkBool32              integerDotProduct8BitSignedAccelerated;
    VkBool32              integerDotProduct8BitMixedSignednessAccelerated;
    VkBool32              integerDotProduct4x8BitPackedUnsignedAccelerated;
    VkBool32              integerDotProduct4x8BitPackedSignedAccelerated;
    VkBool32              integerDotProduct4x8BitPackedMixedSignednessAccelerated;
    VkBool32              integerDotProduct16BitUnsignedAccelerated;
    VkBool32              integerDotProduct16BitSignedAccelerated;
    VkBool32              integerDotProduct16BitMixedSignednessAccelerated;
    VkBool32              integerDotProduct32BitUnsignedAccelerated;
    VkBool32              integerDotProduct32BitSignedAccelerated;
    VkBool32              integerDotProduct32BitMixedSignednessAccelerated;
    VkBool32              integerDotProduct64BitUnsignedAccelerated;
    VkBool32              integerDotProduct64BitSignedAccelerated;
    VkBool32              integerDotProduct64BitMixedSignednessAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating8BitUnsignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating8BitSignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating8BitMixedSignednessAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating4x8BitPackedUnsignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating4x8BitPackedSignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating4x8BitPackedMixedSignednessAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating16BitUnsignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating16BitSignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating16BitMixedSignednessAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating32BitUnsignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating32BitSignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating32BitMixedSignednessAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating64BitUnsignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating64BitSignedAccelerated;
    VkBool32              integerDotProductAccumulatingSaturating64BitMixedSignednessAccelerated;
    VkDeviceSize          storageTexelBufferOffsetAlignmentBytes;
    VkBool32              storageTexelBufferOffsetSingleTexelAlignment;
    VkDeviceSize          uniformTexelBufferOffsetAlignmentBytes;
    VkBool32              uniformTexelBufferOffsetSingleTexelAlignment;
    VkDeviceSize          maxBufferSize;
} VkPhysicalDeviceVulkan13Properties;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.

## Description

  *  `minSubgroupSize` is the
    minimum subgroup size supported by this device.
    `minSubgroupSize` is at least one if any of the physical device's
    queues support `VK_QUEUE_GRAPHICS_BIT` or
    `VK_QUEUE_COMPUTE_BIT`.
    `minSubgroupSize` is a power-of-two.
    `minSubgroupSize` is less than or equal to `maxSubgroupSize`.
    `minSubgroupSize` is less than or equal to `subgroupSize`.
  *  `maxSubgroupSize` is the
    maximum subgroup size supported by this device.
    `maxSubgroupSize` is at least one if any of the physical device's
    queues support `VK_QUEUE_GRAPHICS_BIT` or
    `VK_QUEUE_COMPUTE_BIT`.
    `maxSubgroupSize` is a power-of-two.
    `maxSubgroupSize` is greater than or equal to `minSubgroupSize`.
    `maxSubgroupSize` is greater than or equal to `subgroupSize`.
  * 
    `maxComputeWorkgroupSubgroups` is the maximum number of subgroups
    supported by the implementation within a workgroup.
  * 
    `requiredSubgroupSizeStages` is a bitfield of what shader stages
    support having a required subgroup size specified.
  * 
    `maxInlineUniformBlockSize` is the maximum size in bytes of an
    inline uniform block binding.
  * 
    `maxPerStageDescriptorInlineUniformBlocks` is the maximum number of
    inline uniform block bindings that can be accessible to a single shader
    stage in a pipeline layout.
    Descriptor bindings with a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` count against this limit.
    Only descriptor bindings in descriptor set layouts created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    count against this limit.
  * 
    `maxPerStageDescriptorUpdateAfterBindInlineUniformBlocks`
    is similar to `maxPerStageDescriptorInlineUniformBlocks` but counts
    descriptor bindings from descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * 
    `maxDescriptorSetInlineUniformBlocks` is the maximum number of
    inline uniform block bindings that can be included in descriptor
    bindings in a pipeline layout across all pipeline shader stages and
    descriptor set numbers.
    Descriptor bindings with a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` count against this limit.
    Only descriptor bindings in descriptor set layouts created without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit set
    count against this limit.
  * 
    `maxDescriptorSetUpdateAfterBindInlineUniformBlocks`
    is similar to `maxDescriptorSetInlineUniformBlocks` but counts
    descriptor bindings from descriptor sets created with or without the
    `VK_DESCRIPTOR_SET_LAYOUT_CREATE_UPDATE_AFTER_BIND_POOL_BIT` bit
    set.
  * 
    `maxInlineUniformTotalSize` is the maximum total size in bytes of
    all inline uniform block bindings, across all pipeline shader stages and
    descriptor set numbers, that can be included in a pipeline layout.
    Descriptor bindings with a descriptor type of
    `VK_DESCRIPTOR_TYPE_INLINE_UNIFORM_BLOCK` count against this limit.
  * `integerDotProduct8BitUnsignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 8-bit unsigned dot product operations
    using the `OpUDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct8BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 8-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct8BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 8-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated as defined     below.
  * `integerDotProduct4x8BitPackedUnsignedAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 8-bit unsigned dot product
    operations from operands packed into 32-bit integers using the
    `OpUDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct4x8BitPackedSignedAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 8-bit signed dot product
    operations from operands packed into 32-bit integers using the
    `OpSDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct4x8BitPackedMixedSignednessAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 8-bit mixed
    signedness dot product operations from operands packed into 32-bit
    integers using the `OpSUDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct16BitUnsignedAccelerated` is a boolean that will
    be `VK_TRUE` if the support for 16-bit unsigned dot product
    operations using the `OpUDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct16BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 16-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct16BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 16-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated as defined     below.
  * `integerDotProduct32BitUnsignedAccelerated` is a boolean that will
    be `VK_TRUE` if the support for 32-bit unsigned dot product
    operations using the `OpUDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct32BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 32-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct32BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 32-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated as defined     below.
  * `integerDotProduct64BitUnsignedAccelerated` is a boolean that will
    be `VK_TRUE` if the support for 64-bit unsigned dot product
    operations using the `OpUDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct64BitSignedAccelerated` is a boolean that will be
    `VK_TRUE` if the support for 64-bit signed dot product operations
    using the `OpSDotKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProduct64BitMixedSignednessAccelerated` is a boolean that
    will be `VK_TRUE` if the support for 64-bit mixed signedness dot
    product operations using the `OpSUDotKHR` SPIR-V instruction is
    accelerated as defined     below.
  * `integerDotProductAccumulatingSaturating8BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 8-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating8BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 8-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating8BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating4x8BitPackedUnsignedAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit
    unsigned accumulating saturating dot product operations from operands
    packed into 32-bit integers using the `OpUDotAccSatKHR` SPIR-V
    instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating4x8BitPackedSignedAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit signed
    accumulating saturating dot product operations from operands packed into
    32-bit integers using the `OpSDotAccSatKHR` SPIR-V instruction is
    accelerated as defined     below.
  * `integerDotProductAccumulatingSaturating4x8BitPackedMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 8-bit mixed
    signedness accumulating saturating dot product operations from operands
    packed into 32-bit integers using the `OpSUDotAccSatKHR` SPIR-V
    instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating16BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 16-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating16BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 16-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating16BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 16-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating32BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 32-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating32BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 32-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating32BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 32-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating64BitUnsignedAccelerated` is
    a boolean that will be `VK_TRUE` if the support for 64-bit unsigned
    accumulating saturating dot product operations using the
    `OpUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating64BitSignedAccelerated` is a
    boolean that will be `VK_TRUE` if the support for 64-bit signed
    accumulating saturating dot product operations using the
    `OpSDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * `integerDotProductAccumulatingSaturating64BitMixedSignednessAccelerated`
    is a boolean that will be `VK_TRUE` if the support for 64-bit mixed
    signedness accumulating saturating dot product operations using the
    `OpSUDotAccSatKHR` SPIR-V instruction is accelerated
    as defined below.
  * 
    `storageTexelBufferOffsetAlignmentBytes` is a byte alignment that is
    sufficient for a storage texel buffer of any format.
    The value must be a power of two.
  * 
    `storageTexelBufferOffsetSingleTexelAlignment` indicates whether
    single texel alignment is sufficient for a storage texel buffer of any
    format.
  * 
    `uniformTexelBufferOffsetAlignmentBytes` is a byte alignment that is
    sufficient for a uniform texel buffer of any format.
    The value must be a power of two.
  * 
    `uniformTexelBufferOffsetSingleTexelAlignment` indicates whether
    single texel alignment is sufficient for a uniform texel buffer of any
    format.
  *  `maxBufferSize` is the
    maximum size of a `VkBuffer` that can be created.

If the `VkPhysicalDeviceVulkan13Properties` structure is included in the `pNext` chain of the
[VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md) structure passed to
`vkGetPhysicalDeviceProperties2`, it is filled in with each
corresponding implementation-dependent property.

These properties correspond to Vulkan 1.3 functionality.

The members of `VkPhysicalDeviceVulkan13Properties` must have the same
values as the corresponding members of
[VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md) and
[VkPhysicalDeviceSubgroupSizeControlProperties](VkPhysicalDeviceSubgroupSizeControlProperties.md).

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PHYSICAL_DEVICE_VULKAN_1_3_PROPERTIES`

### Structure Chaining
Extends the structure::
  * [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md)

## See Also

reflink:VK_VERSION_1_3, `VkBool32`, `VkDeviceSize`, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPhysicalDeviceVulkan13Properties).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceInlineUniformBlockProperties](VkPhysicalDeviceInlineUniformBlockProperties.md), [VkPhysicalDeviceProperties2](VkPhysicalDeviceProperties2.md), [VkPhysicalDeviceSubgroupSizeControlProperties](VkPhysicalDeviceSubgroupSizeControlProperties.md), [VkStructureType](VkStructureType.md).

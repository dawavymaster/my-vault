---
title: "VkWriteDescriptorSetPartitionedAccelerationStructureNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc"
license: "CC-BY-4.0"
---

# VkWriteDescriptorSetPartitionedAccelerationStructureNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/descriptorsets.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkWriteDescriptorSetPartitionedAccelerationStructureNV - Structure specifying descriptor for PTLAS

## C Specification

If the `descriptorType` member of [VkWriteDescriptorSet](VkWriteDescriptorSet.md) is
`VK_DESCRIPTOR_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_NV`, then the
data to write to the descriptor set is specified through a
`VkWriteDescriptorSetPartitionedAccelerationStructureNV` structure
included in the `pNext` chain of [VkWriteDescriptorSet](VkWriteDescriptorSet.md).

The `VkWriteDescriptorSetPartitionedAccelerationStructureNV` structure
is defined as:

```c
typedef struct VkWriteDescriptorSetPartitionedAccelerationStructureNV {
    VkStructureType           sType;
    void*                     pNext;
    uint32_t                  accelerationStructureCount;
    const VkDeviceAddress*    pAccelerationStructures;
} VkWriteDescriptorSetPartitionedAccelerationStructureNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `accelerationStructureCount` is the number of elements in
    `pAccelerationStructures`.
  * `pAccelerationStructures` is a pointer to an array of
    `accelerationStructureCount` device addresses pointing to previously
    built PTLAS.

## Description

### Valid Usage
  * 
    `accelerationStructureCount` must be equal to `descriptorCount`
    in the extended structure
  * 
    Each entry in `pAccelerationStructures` must be a valid address of
    a PTLAS

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_WRITE_DESCRIPTOR_SET_PARTITIONED_ACCELERATION_STRUCTURE_NV`
*  `pAccelerationStructures` must be a valid pointer to an array of `accelerationStructureCount` or dlink:VK_NULL_HANDLE `VkDeviceAddress` values
*  `accelerationStructureCount` must be greater than `0`

### Structure Chaining
Extends the structure::
  * [VkWriteDescriptorSet](VkWriteDescriptorSet.md)

## See Also

reflink:VK_NV_partitioned_acceleration_structure, `VkDeviceAddress`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkWriteDescriptorSetPartitionedAccelerationStructureNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkWriteDescriptorSet](VkWriteDescriptorSet.md).

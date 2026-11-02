---
title: "VkPartitionedAccelerationStructureWriteInstanceDataNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkPartitionedAccelerationStructureWriteInstanceDataNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPartitionedAccelerationStructureWriteInstanceDataNV - Structure describing instance data to write in PTLAS

## C Specification

The `VkPartitionedAccelerationStructureWriteInstanceDataNV` structure is
defined as:

```c
typedef struct VkPartitionedAccelerationStructureWriteInstanceDataNV {
    VkTransformMatrixKHR                                 transform;
    float                                                explicitAABB[6];
    uint32_t                                             instanceID;
    uint32_t                                             instanceMask;
    uint32_t                                             instanceContributionToHitGroupIndex;
    VkPartitionedAccelerationStructureInstanceFlagsNV    instanceFlags;
    uint32_t                                             instanceIndex;
    uint32_t                                             partitionIndex;
    VkDeviceAddress                                      accelerationStructure;
} VkPartitionedAccelerationStructureWriteInstanceDataNV;
```

## Members

  * `transform` is a `VkTransformMatrixKHR` structure describing the
    transformation to be applied to the instance in PTLAS.
  * `explicitAABB` specifies an axis aligned bounding box representing
    the maximum extent of any vertex within the used acceleration structure
    after applying the instance-to-world transformation.
    The [partition translation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ptlas-partition-translation) is not
    applied to the bounding box.
  * `instanceID` is a user specified constant assigned to an instance in
    the PTLAS.
  * `instanceMask` is an 8-bit mask assigned to the instance that may
    be used to include or reject group of instances.
  * `instanceContributionToHitGroupIndex` is a 24-bit per application
    specified instance value added in the indexing into the shader binding
    table to fetch the hit group to use.
  * `instanceFlags` is a bitmask of
    tlink:VkPartitionedAccelerationStructureInstanceFlagsNV specifying flags
    for an instance in the PTLAS.
  * `instanceIndex` is the index of the instance within the PTLAS.
  * `partitionIndex` is the index of the partition to which this
    instance belongs.
    [Global partitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ptlas-global-partition) are referred to by
    `VK_PARTITIONED_ACCELERATION_STRUCTURE_PARTITION_INDEX_GLOBAL_NV`.
  * `accelerationStructure` is the device address of the bottom level
    acceleration structure or a clustered bottom level acceleration
    structure that is being instanced.
    This instance is disabled if the device address is `0`.

## Description

### Valid Usage
  * 
    The most significant 24 bits of `instanceMask` must be `0`
  * 
    The most significant 8 bits of `instanceContributionToHitGroupIndex`
    must be `0`
  * 
    `instanceIndex` must be less than
    [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`input`.instanceCount
  * 
    `partitionIndex` must be less than
    [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md)::`input`.partitionCount
  * 
    `explicitAABB` must be a valid bounding box if instance was created
    with flag
    `VK_PARTITIONED_ACCELERATION_STRUCTURE_INSTANCE_FLAG_ENABLE_EXPLICIT_BOUNDING_BOX_NV`
    set

### Valid Usage (Implicit)
*  If `instanceFlags` is not `0`, `instanceFlags` must be a valid combination of `VkPartitionedAccelerationStructureInstanceFlagBitsNV` values
*  `accelerationStructure` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_NV_partitioned_acceleration_structure, `VkDeviceAddress`, tlink:VkPartitionedAccelerationStructureInstanceFlagsNV, `VkTransformMatrixKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPartitionedAccelerationStructureWriteInstanceDataNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md).

---
title: "VkBuildPartitionedAccelerationStructureInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkBuildPartitionedAccelerationStructureInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBuildPartitionedAccelerationStructureInfoNV - Structure describing build parameters for a PTLAS

## C Specification

The `VkBuildPartitionedAccelerationStructureInfoNV` structure is defined
as:

```c
typedef struct VkBuildPartitionedAccelerationStructureInfoNV {
    VkStructureType                                       sType;
    void*                                                 pNext;
    VkPartitionedAccelerationStructureInstancesInputNV    input;
    VkDeviceAddress                                       srcAccelerationStructureData;
    VkDeviceAddress                                       dstAccelerationStructureData;
    VkDeviceAddress                                       scratchData;
    VkDeviceAddress                                       srcInfos;
    VkDeviceAddress                                       srcInfosCount;
} VkBuildPartitionedAccelerationStructureInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `input` is a
    [VkPartitionedAccelerationStructureInstancesInputNV](VkPartitionedAccelerationStructureInstancesInputNV.md) structure
    describing the instance and partition count information in the PTLAS.
  * `srcAccelerationStructureData` is `NULL` or an address of a
    previously built PTLAS.
    If non-`NULL`, the PTLAS stored at this address is used as a basis to
    create new PTLAS.
  * `dstAccelerationStructureData` is the address to store the built
    PTLAS.
  * `scratchData` is the device address of scratch memory that will be
    used during PTLAS build.
  * `srcInfos` is the device address of an array of
    `VkBuildPartitionedAccelerationStructureIndirectCommandNV`
    structures describing the type of operation to perform.
  * `srcInfosCount` is a device address containing the size of
    `srcInfos` array.

## Description

Members `srcAccelerationStructureData` and
`dstAccelerationStructureData` may be the same or different.
If they are the same, the update happens in-place.
Otherwise, the destination acceleration structure is updated and the source
is not modified.

### Valid Usage
  * 
    If the `buildScratchSize` member of the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure returned from a
    call to [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md) is not
    `0`, then `scratchData` must be a valid `VkDeviceAddress`
  * 
    Memory at `scratchData` must be greater than or equal to the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md)::`buildScratchSize`
    value returned from
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md) with the same
    build parameters
  * 
    If `srcAccelerationStructureData` is not `NULL`, it must have
    previously been built as a PTLAS
  * 
    Memory at `dstAccelerationStructureData` must be greater than or
    equal to the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md)::`accelerationStructureSize`
    value returned from
    [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md) with the same
    build parameters
  * 
    `srcInfosCount` must be 4-byte aligned
  * 
    Each element of `srcInfos` array must have a unique
    `VkBuildPartitionedAccelerationStructureIndirectCommandNV`::`opType`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUILD_PARTITIONED_ACCELERATION_STRUCTURE_INFO_NV`
*  `pNext` must be `NULL`
*  `input` must be a valid [VkPartitionedAccelerationStructureInstancesInputNV](VkPartitionedAccelerationStructureInstancesInputNV.md) structure
*  If `srcAccelerationStructureData` is not `0`, `srcAccelerationStructureData` must be a valid `VkDeviceAddress` value
*  `dstAccelerationStructureData` must be a valid `VkDeviceAddress` value
*  `srcInfos` must be a valid `VkDeviceAddress` value
*  `srcInfosCount` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_NV_partitioned_acceleration_structure, `VkDeviceAddress`, [VkPartitionedAccelerationStructureInstancesInputNV](VkPartitionedAccelerationStructureInstancesInputNV.md), [VkStructureType](VkStructureType.md), [vkCmdBuildPartitionedAccelerationStructuresNV](vkCmdBuildPartitionedAccelerationStructuresNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBuildPartitionedAccelerationStructureInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkPartitionedAccelerationStructureInstancesInputNV](VkPartitionedAccelerationStructureInstancesInputNV.md), [VkStructureType](VkStructureType.md), [vkCmdBuildPartitionedAccelerationStructuresNV](vkCmdBuildPartitionedAccelerationStructuresNV.md), [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md).

---
title: "VkPartitionedAccelerationStructureInstancesInputNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkPartitionedAccelerationStructureInstancesInputNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPartitionedAccelerationStructureInstancesInputNV - Parameters describing a PTLAS structure

## C Specification

The `VkPartitionedAccelerationStructureInstancesInputNV` structure is
defined as:

```c
typedef struct VkPartitionedAccelerationStructureInstancesInputNV {
    VkStructureType                         sType;
    void*                                   pNext;
    VkBuildAccelerationStructureFlagsKHR    flags;
    uint32_t                                instanceCount;
    uint32_t                                maxInstancePerPartitionCount;
    uint32_t                                partitionCount;
    uint32_t                                maxInstanceInGlobalPartitionCount;
} VkPartitionedAccelerationStructureInstancesInputNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of tlink:VkBuildAccelerationStructureFlagsKHR
    specifying flags for the PTLAS build operation.
  * `instanceCount` is the number of instances in this PTLAS.
  * `maxInstancePerPartitionCount` is the maximum number of instances
    per partition in the PTLAS.
  * `partitionCount` is the number of partitions in the PTLAS.
  * `maxInstanceInGlobalPartitionCount` is the maximum number of
    instances in the [global partition](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ptlas-global-partition).

## Description

If the `pNext` chain includes a
`VkPartitionedAccelerationStructureFlagsNV` structure, then that
structure specifies additional flags for the PTLAS.

### Valid Usage
  * 
    The sum of `partitionCount` and
    `maxInstanceInGlobalPartitionCount` must be less than or equal to
    `VkPhysicalDevicePartitionedAccelerationStructurePropertiesNV`::`maxPartitionCount`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PARTITIONED_ACCELERATION_STRUCTURE_INSTANCES_INPUT_NV`
*  `pNext` must be `NULL` or a pointer to a valid instance of `VkPartitionedAccelerationStructureFlagsNV`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of [VkBuildAccelerationStructureFlagBitsKHR](VkBuildAccelerationStructureFlagBitsKHR.md) values

## See Also

reflink:VK_NV_partitioned_acceleration_structure, tlink:VkBuildAccelerationStructureFlagsKHR, [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md), [VkStructureType](VkStructureType.md), [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPartitionedAccelerationStructureInstancesInputNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBuildAccelerationStructureFlagBitsKHR](VkBuildAccelerationStructureFlagBitsKHR.md), [VkBuildPartitionedAccelerationStructureInfoNV](VkBuildPartitionedAccelerationStructureInfoNV.md), [VkStructureType](VkStructureType.md), [vkGetPartitionedAccelerationStructuresBuildSizesNV](vkGetPartitionedAccelerationStructuresBuildSizesNV.md).

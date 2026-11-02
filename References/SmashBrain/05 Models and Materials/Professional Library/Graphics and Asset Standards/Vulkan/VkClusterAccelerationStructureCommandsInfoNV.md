---
title: "VkClusterAccelerationStructureCommandsInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkClusterAccelerationStructureCommandsInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkClusterAccelerationStructureCommandsInfoNV - Structure describing parameters for building or moving an acceleration structure

## C Specification

The `VkClusterAccelerationStructureCommandsInfoNV` structure is defined
as:

```c
typedef struct VkClusterAccelerationStructureCommandsInfoNV {
    VkStructureType                                           sType;
    void*                                                     pNext;
    VkClusterAccelerationStructureInputInfoNV                 input;
    VkDeviceAddress                                           dstImplicitData;
    VkDeviceAddress                                           scratchData;
    VkStridedDeviceAddressRegionKHR                           dstAddressesArray;
    VkStridedDeviceAddressRegionKHR                           dstSizesArray;
    VkStridedDeviceAddressRegionKHR                           srcInfosArray;
    VkDeviceAddress                                           srcInfosCount;
    VkClusterAccelerationStructureAddressResolutionFlagsNV    addressResolutionFlags;
} VkClusterAccelerationStructureCommandsInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `input` is a [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)
    structure describing the build or move parameters for the cluster
    acceleration structure.
  * `dstImplicitData` is the device address for memory where the
    implicit build of cluster acceleration structure will be saved.
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`
    or `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_COMPUTE_SIZES_NV`,
    this value is ignored.
  * `scratchData` is the device address of scratch memory that will be
    used during cluster acceleration structure move or build.
  * `dstAddressesArray` is a `VkStridedDeviceAddressRegionKHR` that
    specifies addresses and stride for moved or built cluster acceleration
    structures, depending on the value of
    [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode`.
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_IMPLICIT_DESTINATIONS_NV`
    and `VkStridedDeviceAddressRegionKHR`::`deviceAddress` is not
    `0`, then the implementation writes the cluster addresses to the
    specified region.
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`,
    the implementation reads the cluster addresses from the specified
    region.
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_COMPUTE_SIZES_NV`, this
    member is ignored.
  * `dstSizesArray` is a `VkStridedDeviceAddressRegionKHR`
    containing sizes of moved or built cluster acceleration structures.
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_IMPLICIT_DESTINATIONS_NV`
    or `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_COMPUTE_SIZES_NV`,
    then the sizes are saved.
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`,
    then the sizes are read from.
  * `srcInfosArray` is a `VkStridedDeviceAddressRegionKHR` where
    input data for the build or move operation is read from.
    If the stride is `0`, the structures are assumed to be packed tightly.
    Its format is dependent on
    [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opType` as per the
    table below.
```text
| `input`.opType | Format of `srcInfosArray`
| `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_MOVE_OBJECTS_NV` |`VkClusterAccelerationStructureMoveObjectsInfoNV`
| `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_BUILD_CLUSTERS_BOTTOM_LEVEL_NV` |`VkClusterAccelerationStructureBuildClustersBottomLevelInfoNV`
| `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_BUILD_TRIANGLE_CLUSTER_NV` |[VkClusterAccelerationStructureBuildTriangleClusterInfoNV](VkClusterAccelerationStructureBuildTriangleClusterInfoNV.md)
| `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_BUILD_TRIANGLE_CLUSTER_TEMPLATE_NV` |[VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV](VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV.md)
| `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_INSTANTIATE_TRIANGLE_CLUSTER_NV` |[VkClusterAccelerationStructureInstantiateClusterInfoNV](VkClusterAccelerationStructureInstantiateClusterInfoNV.md)
| `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_GET_CLUSTER_TEMPLATE_INDICES_NV` |`VkClusterAccelerationStructureGetTemplateIndicesInfoNV`
```
  * `srcInfosCount` is the device address of memory containing the count
    of number of build or move operations to perform.
    The actual value is the minimum of this value and the value specified in
    `input`.maxAccelerationStructureCount.
    If this value is `0`, the count is determined by
    `input`.maxAccelerationStructureCount alone.
  * `addressResolutionFlags` is a bitmask of
    `VkClusterAccelerationStructureAddressResolutionFlagBitsNV` values
    specifying how an implementation will interpret the device addresses in
    this structure.

## Description

### Valid Usage
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_IMPLICIT_DESTINATIONS_NV`,
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_IMPLICIT_DATA_BIT_NV`,
    must be a valid `VkDeviceAddress`
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_IMPLICIT_DESTINATIONS_NV`
    and `input`.opType is not
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_MOVE_OBJECTS_NV`, the
    memory in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`,
    or the memory indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_IMPLICIT_DATA_BIT_NV`
    must be greater than or equal to the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md)::`accelerationStructureSize`
    value returned from [vkGetClusterAccelerationStructureBuildSizesNV](vkGetClusterAccelerationStructureBuildSizesNV.md)
    with same input parameters
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_IMPLICIT_DESTINATIONS_NV`
    and `input`.opType is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_MOVE_OBJECTS_NV`, the
    memory in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`,
    or the memory indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_IMPLICIT_DATA_BIT_NV`,
    must be greater than or equal to the sum of all the built acceleration
    structures that are being moved
  * 
    If `input`.opType is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_MOVE_OBJECTS_NV`, the
    total memory moved must not be larger than the size provided in
    [VkClusterAccelerationStructureMoveObjectsInputNV](VkClusterAccelerationStructureMoveObjectsInputNV.md)::`maxMovedBytes`
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_COMPUTE_SIZES_NV`,
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstSizesArray`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstSizesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_SIZES_ARRAY_BIT_NV`,
    must be a valid `VkDeviceAddress`
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`,
    the address in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_ADDRESS_ARRAY_BIT_NV`,
    must be a valid `VkDeviceAddress`
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`,
    the addresses in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`,
    or the memory indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_ADDRESS_ARRAY_BIT_NV`,
    must be large enough to accommodate built or moved clusters
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`,
    the buffers in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`,
    or the buffers indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_ADDRESS_ARRAY_BIT_NV`,
    must not overlap
  * 
    If [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode` is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_MODE_EXPLICIT_DESTINATIONS_NV`,
    the addresses in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`,
    or the addresses indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_ADDRESS_ARRAY_BIT_NV`,
    must be aligned based on the cluster acceleration structure type and
    its alignment properties as described in
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)
  * 
    The stride in `dstAddressesArray` must be greater than or equal to
    8
  * 
    The stride in `dstSizesArray` must be greater than or equal to 4
  * 
    If the stride in `srcInfosArray` is not `0`, it must be greater
    than or equal to the size of the structure selected by
    `input`.opType
  * 
    If `input`.opType is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_BUILD_TRIANGLE_CLUSTER_NV`,
    then depending on the
    [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode`,
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_IMPLICIT_DATA_BIT_NV`,
    or addresses specified in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`,
    or the addresses indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_ADDRESS_ARRAY_BIT_NV`,
    must be aligned to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`clusterByteAlignment`
  * 
    If `input`.opType is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_BUILD_TRIANGLE_CLUSTER_TEMPLATE_NV`,
    then depending on the
    [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode`,
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_IMPLICIT_DATA_BIT_NV`,
    or addresses specified in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`,
    or the addresses indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_ADDRESS_ARRAY_BIT_NV`,
    must be aligned to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`clusterTemplateByteAlignment`
  * 
    If `input`.opType is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_INSTANTIATE_TRIANGLE_CLUSTER_NV`,
    then depending on the
    [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`opMode`,
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstImplicitData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_IMPLICIT_DATA_BIT_NV`,
    or addresses specified in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`,
    or the addresses indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`dstAddressesArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_DST_ADDRESS_ARRAY_BIT_NV`,
    must be aligned to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`clusterByteAlignment`
  * 
    `VkClusterAccelerationStructureCommandsInfoNV`::`scratchData`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`scratchData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_SCRATCH_DATA_BIT_NV`,
    must be aligned to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`clusterScratchByteAlignment`
  * 
    If the `buildScratchSize` member of the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure returned from a
    call to [vkGetClusterAccelerationStructureBuildSizesNV](vkGetClusterAccelerationStructureBuildSizesNV.md) is not `0`,
    then
    `VkClusterAccelerationStructureCommandsInfoNV`::`scratchData`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`scratchData`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_SCRATCH_DATA_BIT_NV`,
    must be a valid `VkDeviceAddress`
  * 
    `VkClusterAccelerationStructureCommandsInfoNV`::`srcInfosCount`,
    or the address indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`srcInfosCount`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_SRC_INFOS_COUNT_BIT_NV`,
    must be 4-byte aligned
  * 
    If `input`.opType is
    `VK_CLUSTER_ACCELERATION_STRUCTURE_OP_TYPE_BUILD_CLUSTERS_BOTTOM_LEVEL_NV`,
    the total and per argument number of cluster acceleration structures
    referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`srcInfosArray`,
    or the structures indirectly referenced in
    `VkClusterAccelerationStructureCommandsInfoNV`::`srcInfosArray`
    when
    `VkClusterAccelerationStructureCommandsInfoNV`::`addressResolutionFlags`
    contains
    `VK_CLUSTER_ACCELERATION_STRUCTURE_ADDRESS_RESOLUTION_INDIRECTED_SRC_INFOS_ARRAY_BIT_NV`,
    must be less than or equal to the maximum values with which memory
    requirements were queried in
    [vkGetClusterAccelerationStructureBuildSizesNV](vkGetClusterAccelerationStructureBuildSizesNV.md) with
    `VkClusterAccelerationStructureOpInputNV`::`pClustersBottomLevel`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CLUSTER_ACCELERATION_STRUCTURE_COMMANDS_INFO_NV`
*  `pNext` must be `NULL`
*  `input` must be a valid [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md) structure
*  If `dstImplicitData` is not `0`, `dstImplicitData` must be a valid `VkDeviceAddress` value
*  `scratchData` must be a valid `VkDeviceAddress` value
*  If `srcInfosCount` is not `0`, `srcInfosCount` must be a valid `VkDeviceAddress` value
*  If `addressResolutionFlags` is not `0`, `addressResolutionFlags` must be a valid combination of `VkClusterAccelerationStructureAddressResolutionFlagBitsNV` values

## See Also

reflink:VK_NV_cluster_acceleration_structure, tlink:VkClusterAccelerationStructureAddressResolutionFlagsNV, [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md), `VkDeviceAddress`, `VkStridedDeviceAddressRegionKHR`, [VkStructureType](VkStructureType.md), [vkCmdBuildClusterAccelerationStructureIndirectNV](vkCmdBuildClusterAccelerationStructureIndirectNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkClusterAccelerationStructureCommandsInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkClusterAccelerationStructureBuildTriangleClusterInfoNV](VkClusterAccelerationStructureBuildTriangleClusterInfoNV.md), [VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV](VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV.md), [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md), [VkClusterAccelerationStructureInstantiateClusterInfoNV](VkClusterAccelerationStructureInstantiateClusterInfoNV.md), [VkClusterAccelerationStructureMoveObjectsInputNV](VkClusterAccelerationStructureMoveObjectsInputNV.md), [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md), [VkStructureType](VkStructureType.md), [vkCmdBuildClusterAccelerationStructureIndirectNV](vkCmdBuildClusterAccelerationStructureIndirectNV.md), [vkGetClusterAccelerationStructureBuildSizesNV](vkGetClusterAccelerationStructureBuildSizesNV.md).

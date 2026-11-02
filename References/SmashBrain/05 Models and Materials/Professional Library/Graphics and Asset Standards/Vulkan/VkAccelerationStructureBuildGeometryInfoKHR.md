---
title: "VkAccelerationStructureBuildGeometryInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureBuildGeometryInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureBuildGeometryInfoKHR - Structure specifying the geometry data used to build an acceleration structure

## C Specification

The `VkAccelerationStructureBuildGeometryInfoKHR` structure is defined
as:

```c
typedef struct VkAccelerationStructureBuildGeometryInfoKHR {
    VkStructureType                                     sType;
    const void*                                         pNext;
    VkAccelerationStructureTypeKHR                      type;
    VkBuildAccelerationStructureFlagsKHR                flags;
    VkBuildAccelerationStructureModeKHR                 mode;
    VkAccelerationStructureKHR                          srcAccelerationStructure;
    VkAccelerationStructureKHR                          dstAccelerationStructure;
    uint32_t                                            geometryCount;
    const VkAccelerationStructureGeometryKHR*           pGeometries;
    const VkAccelerationStructureGeometryKHR* const*    ppGeometries;
    VkDeviceOrHostAddressKHR                            scratchData;
} VkAccelerationStructureBuildGeometryInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` is a [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) value specifying
    the type of acceleration structure being built.
  * `flags` is a bitmask of
    [VkBuildAccelerationStructureFlagBitsKHR](VkBuildAccelerationStructureFlagBitsKHR.md) specifying additional
    parameters of the acceleration structure.
  * `mode` is a `VkBuildAccelerationStructureModeKHR` value
    specifying the type of operation to perform.
  * `srcAccelerationStructure` is a pointer to an existing acceleration
    structure that is to be used to update the
    `dstAccelerationStructure` acceleration structure when `mode` is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`.
  * `dstAccelerationStructure` is a pointer to the target acceleration
    structure for the build.
  * `geometryCount` specifies the number of geometries that will be
    built into `dstAccelerationStructure`.
  * `pGeometries` is a pointer to an array of
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structures.
  * `ppGeometries` is a pointer to an array of pointers to
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structures.
  * `scratchData` is the device or host address of memory that will be
    used as scratch memory for the build.

## Description

Only one of `pGeometries` or `ppGeometries` can be a valid pointer,
the other must be `NULL`.
Each element of the non-`NULL` array describes the data used to build each
acceleration structure geometry.

For bottom-level acceleration structures, the index of each element of the
`pGeometries` or `ppGeometries` members of
`VkAccelerationStructureBuildGeometryInfoKHR` is used as the _geometry
index_ during ray traversal.
The geometry index is available in ray shaders via the
[`RayGeometryIndexKHR`
built-in](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-builtin-variables-raygeometryindex), and is [used to
determine hit and intersection shaders executed during traversal](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shader-binding-table-hit-shader-indexing).
The geometry index is available to ray queries via the
`OpRayQueryGetIntersectionGeometryIndexKHR` instruction.

Setting `VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` in `flags`
indicates that this build is a motion top level acceleration structure.
A motion top level uses instances of format
[VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md) if
[VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md)::`arrayOfPointers`
is `VK_FALSE`.

If
[VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md)::`arrayOfPointers`
is `VK_TRUE`, the pointer for each element of the array of instance
pointers consists of 4 bits of
`VkAccelerationStructureMotionInstanceTypeNV` in the low 4 bits of the
pointer identifying the type of structure at the pointer.
The device address accessed is the value in the array with the low 4 bits
set to zero.
The structure at the pointer is one of
[VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md),
[VkAccelerationStructureMatrixMotionInstanceNV](VkAccelerationStructureMatrixMotionInstanceNV.md) or
[VkAccelerationStructureSRTMotionInstanceNV](VkAccelerationStructureSRTMotionInstanceNV.md), depending on the type
value encoded in the low 4 bits.

A top level acceleration structure with either motion instances or vertex
motion in its instances must set
`VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` in `flags`.

Members `srcAccelerationStructure` and `dstAccelerationStructure`
may be the same or different for an update operation (when `mode` is
`VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`).
If they are the same, the update happens in-place.
Otherwise, the target acceleration structure is updated and the source is
not modified.

### Valid Usage
  * 
    `type` must not be `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`
  * 
    If `geometryCount` is not `0`, exactly one of `pGeometries` or
    `ppGeometries` must be a valid pointer, the other must be `NULL`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR`, the
    `geometryType` member of elements of either `pGeometries` or
    `ppGeometries` must be `VK_GEOMETRY_TYPE_INSTANCES_KHR`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR`,
    `geometryCount` must be `1`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`
    the `geometryType` member of elements of either `pGeometries` or
    `ppGeometries` must not be `VK_GEOMETRY_TYPE_INSTANCES_KHR`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`
    then the `geometryType` member of each geometry in either
    `pGeometries` or `ppGeometries` must be the same
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`
    then `geometryCount` must be less than or equal to
    [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxGeometryCount`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`
    and the `geometryType` member of either `pGeometries` or
    `ppGeometries` is
    `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, then
    `geometryCount` must be `1`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`
    and the `geometryType` member of either `pGeometries` or
    `ppGeometries` is `VK_GEOMETRY_TYPE_AABBS_KHR`, the total number
    of AABBs in all geometries must be less than or equal to
    [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxPrimitiveCount`
  * 
    If `type` is `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`
    and the `geometryType` member of either `pGeometries` or
    `ppGeometries` is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, the total
    number of triangles in all geometries must be less than or equal to
    [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxPrimitiveCount`
  * 
    If `flags` has the
    `VK_BUILD_ACCELERATION_STRUCTURE_PREFER_FAST_TRACE_BIT_KHR` bit set,
    then it must not have the
    `VK_BUILD_ACCELERATION_STRUCTURE_PREFER_FAST_BUILD_BIT_KHR` bit set
  * 
    If `dstAccelerationStructure` was created with
    `VK_ACCELERATION_STRUCTURE_CREATE_MOTION_BIT_NV` set in
    [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`createFlags`,
    `VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` must be set in
    `flags`
  * 
    If `VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` is set in
    `flags`, `dstAccelerationStructure` must have been created with
    `VK_ACCELERATION_STRUCTURE_CREATE_MOTION_BIT_NV` set in
    [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`createFlags`
  * 
    If `VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` is set in
    `flags`, `type` must not be
    `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`
  * 
    If `flags` has the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_UPDATE_BIT_KHR`
    bit set then it must not have the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_DATA_UPDATE_BIT_EXT`
    bit set
  * 
    If `flags` has the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_DATA_UPDATE_BIT_EXT`
    bit set, the
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
    feature must be enabled
  * 
    If `flags` has the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_UPDATE_BIT_KHR`
    bit set, the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
or
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
    feature must be enabled
  * 
    If `flags` has the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_DISABLE_OPACITY_MICROMAPS_BIT_KHR`
    bit set, the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
or
    [[VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromapEXT)
    feature must be enabled
  * 
    If `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, the
    [`VkPhysicalDeviceOpacityMicromapFeaturesKHR`::`micromap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-micromap)
    feature must be enabled
  * 
    If `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`,
    `geometryCount` must be `1`
  * 
    If `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, the
    `geometryType` member of elements of either `pGeometries` or
    `ppGeometries` must be `VK_GEOMETRY_TYPE_MICROMAP_KHR`
  * 
    If `type` is not
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, the
    `geometryType` member of elements of either `pGeometries` or
    `ppGeometries` must not be `VK_GEOMETRY_TYPE_MICROMAP_KHR`
  * 
    If `type` is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, `flags`
    must only include the following bits:
    * `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_COMPACTION_BIT_KHR`
    * `VK_BUILD_ACCELERATION_STRUCTURE_PREFER_FAST_TRACE_BIT_KHR`
    * `VK_BUILD_ACCELERATION_STRUCTURE_PREFER_FAST_BUILD_BIT_KHR`
    * `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`
  * 
    If `flags` includes
    `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`, `type`
    must be `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`
  * 
    If `flags` includes
    `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`, for each
    element of `pGeometries` or `ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, each element of its `pUsageCounts` or
    `ppUsageCounts` members must have its `format` member equal to
    `VK_OPACITY_MICROMAP_FORMAT_4_STATE_KHR`
  * 
    If `flags` does not include
    `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`, for each
    element of `pGeometries` or `ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, for each element of its `pUsageCounts` or
    `ppUsageCounts` members, if its `format` member is
    `VK_OPACITY_MICROMAP_FORMAT_4_STATE_KHR`, its `subdivisionLevel`
    member must be less than or equal to
    [`maxOpacity4StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity4StateSubdivisionLevel)
  * 
    If `flags` includes
    `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`, for each
    element of `pGeometries` or `ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, for each element of its `pUsageCounts` or
    `ppUsageCounts` members, its `subdivisionLevel` member must be
    less than or equal to [`maxOpacityLossy4StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacityLossy4StateSubdivisionLevel)
  * 
    If `flags` includes
    `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`, for each
    element of `pGeometries` or `ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, each element of its `triangleArray` member must
    have its `format` member equal to
    `VK_OPACITY_MICROMAP_FORMAT_4_STATE_KHR`
  * 
    If `flags` does not include
    `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`, for each
    element of `pGeometries` or `ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, for each element of its `triangleArray` member,
    if its `format` member is
    `VK_OPACITY_MICROMAP_FORMAT_4_STATE_KHR`, its `subdivisionLevel`
    member must be less than or equal to
    [`maxOpacity4StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity4StateSubdivisionLevel)
  * 
    If `flags` includes
    `VK_BUILD_ACCELERATION_STRUCTURE_MICROMAP_LOSSY_BIT_KHR`, for each
    element of `pGeometries` or `ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, for each element of its `triangleArray` member,
    its `subdivisionLevel` member must be less than or equal to
    [`maxOpacityLossy4StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacityLossy4StateSubdivisionLevel)
### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_BUILD_GEOMETRY_INFO_KHR`
*  `pNext` must be `NULL`
*  `type` must be a valid [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md) value
*  If `flags` is not `0`, `flags` must be a valid combination of [VkBuildAccelerationStructureFlagBitsKHR](VkBuildAccelerationStructureFlagBitsKHR.md) values
*  If `geometryCount` is not `0`, and `pGeometries` is not `NULL`, `pGeometries` must be a valid pointer to an array of `geometryCount` valid [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structures
*  If `geometryCount` is not `0`, and `ppGeometries` is not `NULL`, `ppGeometries` must be a valid pointer to an array of `geometryCount` valid pointers to valid [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structures
*  Both of `dstAccelerationStructure`, and `srcAccelerationStructure` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_KHR_acceleration_structure, [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), `VkAccelerationStructureKHR`, [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), tlink:VkBuildAccelerationStructureFlagsKHR, `VkBuildAccelerationStructureModeKHR`, `VkDeviceOrHostAddressKHR`, [VkStructureType](VkStructureType.md), [vkBuildAccelerationStructuresKHR](vkBuildAccelerationStructuresKHR.md), [vkCmdBuildAccelerationStructuresIndirectKHR](vkCmdBuildAccelerationStructuresIndirectKHR.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md), [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureBuildGeometryInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md), [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md), [VkAccelerationStructureMatrixMotionInstanceNV](VkAccelerationStructureMatrixMotionInstanceNV.md), [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md), [VkAccelerationStructureSRTMotionInstanceNV](VkAccelerationStructureSRTMotionInstanceNV.md), [VkAccelerationStructureTypeKHR](VkAccelerationStructureTypeKHR.md), [VkBuildAccelerationStructureFlagBitsKHR](VkBuildAccelerationStructureFlagBitsKHR.md), [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkStructureType](VkStructureType.md), [vkBuildAccelerationStructuresKHR](vkBuildAccelerationStructuresKHR.md), [vkCmdBuildAccelerationStructuresIndirectKHR](vkCmdBuildAccelerationStructuresIndirectKHR.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md), [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md).

---
title: "vkCmdBuildAccelerationStructuresKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCmdBuildAccelerationStructuresKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBuildAccelerationStructuresKHR - Build an acceleration structure

## C Specification

To build acceleration structures call:

```c
void vkCmdBuildAccelerationStructuresKHR(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    infoCount,
    const VkAccelerationStructureBuildGeometryInfoKHR* pInfos,
    const VkAccelerationStructureBuildRangeInfoKHR* const* ppBuildRangeInfos);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `infoCount` is the number of acceleration structures to build.
    It specifies the number of the `pInfos` structures and
    `ppBuildRangeInfos` pointers that must be provided.
  * `pInfos` is a pointer to an array of `infoCount`
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structures defining
    the geometry used to build each acceleration structure.
  * `ppBuildRangeInfos` is a pointer to an array of `infoCount`
    pointers to arrays of [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md)
    structures.
    Each `ppBuildRangeInfos`[i] is a pointer to an array of
    `pInfos`[i].`geometryCount`
    [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structures defining
    dynamic offsets to the addresses where geometry data is stored, as
    defined by `pInfos`[i].

## Description

The `vkCmdBuildAccelerationStructuresKHR` command provides the ability
to initiate multiple acceleration structure builds, however there is no
ordering or synchronization implied between any of the individual
acceleration structure builds.

**NOTE**
This means that an application cannot build a top-level acceleration
structure in the same `vkCmdBuildAccelerationStructuresKHR` call as the
associated bottom-level or instance acceleration structures are being built.
Similarly, the application cannot build a bottom-level acceleration
structure in the same `vkCmdBuildAccelerationStructuresKHR` call as the
associated micromaps are being built.
There also cannot be any memory aliasing between any acceleration structure
memories or scratch memories being used by any of the builds.

The input buffers passed to this command will be referenced by the
implementation for the duration of this command's execution on the device.

After the command completes, the acceleration structure may hold a
reference to any acceleration structure specified by an active instance
contained therein.
Apart from this referencing, acceleration structures must be fully
self-contained.
Micromaps must always be fully-self-contained.

The application can reuse or free any memory which was used by the command
as an input or as scratch without affecting the results of future commands,
provided proper synchronization is used as described below.

**NOTE**
A [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structure is not used when
building an acceleration structure with any of the following geometry types,
and must be NULL:
    * `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`
    * `VK_GEOMETRY_TYPE_MICROMAP_KHR`

**NOTE**
The required alignment of the device addresses passed in to parameters below
might not be provided by the base address of a `VkBuffer` created with
the correct usage flags and must still be manually aligned by the
application code.

Accesses to the acceleration structure scratch buffers as identified by the
[VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md)::`scratchData` buffer
device addresses must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with
the `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
(`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR` |
`VK_ACCESS_ACCELERATION_STRUCTURE_WRITE_BIT_KHR`).
Accesses to each
[VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md)::`srcAccelerationStructure`
and
[VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md)::`dstAccelerationStructure`
must be [synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR` or
`VK_ACCESS_ACCELERATION_STRUCTURE_WRITE_BIT_KHR`, as appropriate.

Accesses to other input buffers as identified by any used values of
[VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md)::`vertexData`,
[VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md)::`data`,
[VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md)::`triangleArray`,
[VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)::`compressedData`,
[VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexData`,
[VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`indexData`,
[VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`transformData`,
[VkAccelerationStructureGeometryAabbsDataKHR](VkAccelerationStructureGeometryAabbsDataKHR.md)::`data`, and
[VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md)::`data` must be
[synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_SHADER_READ_BIT`.

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructure)
    feature must be enabled
  * 
    Each element of `ppBuildRangeInfos`[i] must be a valid pointer to
    an array of `pInfos`[i].`geometryCount`
    [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structures
    if the `pInfos`[i].type is not one of:
    * `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`
    * `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`
  * 
    For each element of `pInfos`[i] whose `pGeometries` or
    `ppGeometries` members have a `geometryType` of
    `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`,
    `ppBuildRangeInfos`[i] must be `NULL`
  * 
    For each element of `pInfos`[i] whose `pGeometries` or
    `ppGeometries` members have a `geometryType` of
    `VK_GEOMETRY_TYPE_MICROMAP_KHR`, `ppBuildRangeInfos`[i] must be
    `NULL`
  * 
    For each element of `pInfos`, if its `type` member is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, its
    `mode` must equal
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_BUILD_KHR`
  * 
    For each element of `pInfos`, if its `type` member is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, its
    `srcAccelerationStructure` must be dlink:VK_NULL_HANDLE
  * 
    For each element of `pInfos`, if its `type` member is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`, its
    `dstAccelerationStructure` member must have been created with a
    value of [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`type` equal to
    either `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR` or
    `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`
  * 
    The `dstAccelerationStructure` member of any element of `pInfos`
    must not be referenced by any
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md)::`micromap`
    member included in the `pNext` chain of any `geometry`.triangles
    member of any element of `pGeometries` or `ppGeometries` in any
    other element of `pInfos`
  * 
    The range of memory backing the `dstAccelerationStructure` member of
    any element of `pInfos` that is accessed by this command must not
    overlap the memory backing any
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md)::`micromap`
    member included in the `pNext` chain of any `geometry`.triangles
    member of any element of `pGeometries` or `ppGeometries` in any
    other element of `pInfos`, which is accessed by this command
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, its `data` and `triangleArray` members must
    be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, the buffers from which the buffer device addresses
    for its `data` and `triangleArray` members are queried must
    have been created with the
    `VK_BUFFER_USAGE_ACCELERATION_STRUCTURE_BUILD_INPUT_READ_ONLY_BIT_KHR`
    usage flag
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, its `data` and `triangleArray` members must
    be a multiple of `128`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, each element of its `triangleArray` member must
    specify an access within the range of the `VkBuffer` that `data`
    was retrieved from, given by $[`dataOffset`, `dataOffset` +
    triangleSize]$ where triangleSize is calculated using its `format`
    and `subdivisionLevel` members rounded up to the nearest byte
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, the range of $[`triangleArray`,
    `triangleArray` + (`triangleArrayStride` * numTriangles)]$ must
    be within the range of the `VkBuffer` from which the
    `triangleArray` member was retrieved, where _numTriangles_ is the
    sum of `count` of all elements of `pUsageCounts` or
    `ppUsageCounts`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, each element of its `geometry`.triangleArray
    member must have a `format` with a valid value from
    `VkOpacityMicromapFormatKHR`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, if it includes a
    [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
    `pNext` chain, for each element of its `triangleArray` member
    with a `format` equal to
    `VK_OPACITY_MICROMAP_FORMAT_2_STATE_KHR`, `subdivisionLevel`
    must be less than or equal to
    [`maxOpacity2StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity2StateSubdivisionLevel)
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` equal to
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if its `geometry`.triangles
    member includes a
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) structure in
    its `pNext` chain, the micromap's `indexType` member is not
    `VK_INDEX_TYPE_NONE_KHR`, and `micromap` is not
    dlink:VK_NULL_HANDLE, for each _index_ in `indexBuffer`[_j_] that is
    not one of the `VkOpacityMicromapSpecialIndexKHR` values, where _j_
    is within the range $[0, numTrianglesInGeometry - 1]$ where
    _numTrianglesInGeometry_ is equal to
    `ppBuildRangeInfos`[i]->primitiveCount, _index_ plus
    `baseTriangle` must be less than _numTriangles_, where
    _numTriangles_ is given by the sum of all `count` parameters in the
    `pUsageCounts` or `ppUsageCounts` provided to the micromap's
    build command
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` equal to
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if its `geometry`.triangles
    member includes a
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) structure in
    its `pNext` chain, and the micromap's `indexType` member is not
    `VK_INDEX_TYPE_NONE_KHR`, $`indexBuffer` +
    (`indexStride` * numTrianglesInGeometry)$ must be within the range
    of the `VkBuffer` from which the `indexBuffer` device address
    was obtained where _numTrianglesInGeometry_ is equal to
    `ppBuildRangeInfos`[i]->primitiveCount
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` equal to
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if its `geometry`.triangles
    member includes a
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) structure in
    its `pNext` chain, the micromap's `indexType` member is not
    `VK_INDEX_TYPE_NONE_KHR`, and `micromap` is
    dlink:VK_NULL_HANDLE, for each _index_ in `indexBuffer`[_j_] where
    _j_ is within the range from $[0, numTrianglesInGeometry - 1]$,
    _index_ must be a valid `VkOpacityMicromapSpecialIndexKHR` value
    where _numTrianglesInGeometry_ is equal to
    `ppBuildRangeInfos`[i]->primitiveCount

  * 
    The `mode` member of each element of `pInfos` must be a valid
    `VkBuildAccelerationStructureModeKHR` value
  * 
    If the `srcAccelerationStructure` member of any element of
    `pInfos` is not dlink:VK_NULL_HANDLE, the
    `srcAccelerationStructure` member must be a valid
    `VkAccelerationStructureKHR` handle
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its
    `srcAccelerationStructure` member must not be dlink:VK_NULL_HANDLE
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`,
    `srcAccelerationStructure` must be fully backed by physical memory
  * 
    The `srcAccelerationStructure` member of any element of `pInfos`
    must not be the same acceleration structure as the
    `dstAccelerationStructure` member of any other element of
    `pInfos`
  * 
    The `dstAccelerationStructure` member of any element of `pInfos`
    must not be the same acceleration structure as the
    `dstAccelerationStructure` member of any other element of
    `pInfos`
  * 
    The `dstAccelerationStructure` member of any element of `pInfos`
    must be a valid `VkAccelerationStructureKHR` handle
  * 
    For each element of `pInfos`, its `dstAccelerationStructure`
    member must be fully backed by physical memory
  * 
    For each element of `pInfos`, if its `type` member is
    `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR`, its
    `dstAccelerationStructure` member must have been created with a
    value of [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`type` equal to
    either `VK_ACCELERATION_STRUCTURE_TYPE_TOP_LEVEL_KHR` or
    `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`
  * 
    For each element of `pInfos`, if its `type` member is
    `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR`, its
    `dstAccelerationStructure` member must have been created with a
    value of [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`type` equal to
    either `VK_ACCELERATION_STRUCTURE_TYPE_BOTTOM_LEVEL_KHR` or
    `VK_ACCELERATION_STRUCTURE_TYPE_GENERIC_KHR`
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`,
    inactive primitives in its
    `srcAccelerationStructure` member must not be made active
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, active primitives
    in its `srcAccelerationStructure` member must not be made
    inactive
  * 
    For each element of `pInfos`, if an acceleration structure is
    referenced by the `geometry`.instances.data member of any element of
    `pGeometries` or `ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, it must be fully backed by
    physical memory
  * 
    The `dstAccelerationStructure` member of any element of `pInfos`
    must not be referenced by the `geometry`.instances.data member of
    any element of `pGeometries` or `ppGeometries` with a
    `geometryType` of `VK_GEOMETRY_TYPE_INSTANCES_KHR` in any other
    element of `pInfos`
  * 
    The range of memory backing the `dstAccelerationStructure` member of
    any element of `pInfos` that is accessed by this command must not
    overlap the memory backing the `srcAccelerationStructure` member of
    any other element of `pInfos` with a `mode` equal to
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, which is accessed
    by this command
  * 
    The range of memory backing the `dstAccelerationStructure` member of
    any element of `pInfos` that is accessed by this command must not
    overlap the memory backing the `dstAccelerationStructure` member of
    any other element of `pInfos`, which is accessed by this command
  * 
    The range of memory backing the `dstAccelerationStructure` member of
    any element of `pInfos` that is accessed by this command must not
    overlap the memory backing the `scratchData` member of any element
    of `pInfos` (including the same element), which is accessed by this
    command
  * 
    The range of memory backing the `scratchData` member of any element
    of `pInfos` that is accessed by this command must not overlap the
    memory backing the `scratchData` member of any other element of
    `pInfos`, which is accessed by this command
  * 
    The range of memory backing the `scratchData` member of any element
    of `pInfos` that is accessed by this command must not overlap the
    memory backing the `srcAccelerationStructure` member of any element
    of `pInfos` with a `mode` equal to
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR` (including the
    same element), which is accessed by this command
  * 
    The range of memory backing the `dstAccelerationStructure` member of
    any element of `pInfos` that is accessed by this command must not
    overlap the memory backing any acceleration structure referenced by the
    `geometry`.instances.data member of any element of `pGeometries`
    or `ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR` in any other element of
    `pInfos`, which is accessed by this command
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its
    `srcAccelerationStructure` member must have previously been
    constructed with
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_UPDATE_BIT_KHR` set in
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md)::`flags` in the
    build
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its
    `srcAccelerationStructure` and `dstAccelerationStructure`
    members must either be the same `VkAccelerationStructureKHR`, or
    not have any memory aliasing
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its
    `geometryCount` member must have the same value which was specified
    when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its `flags`
    member must have the same value which was specified when
    `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its `type`
    member must have the same value which was specified when
    `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, its `geometryType`
    member must have the same value which was specified when
    `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, its `flags` member
    must have the same value which was specified when
    `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, its
    `geometry`.triangles.vertexFormat member must have the same value
    which was specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, its
    `geometry`.triangles.maxVertex member must have the same value
    which was specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, its
    `geometry`.triangles.indexType member must have the same value
    which was specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if its
    `geometry`.triangles.transformData address was `NULL` when
    `srcAccelerationStructure` was last built, then it must be `NULL`
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if its
    `geometry`.triangles.transformData address was not `NULL` when
    `srcAccelerationStructure` was last built, then it must not be
    `NULL`
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
    `numTriangles` member of the
    [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
    structure in the `pNext` chain must have the same value which was
    specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
    `numVertices` member of the
    [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
    structure in the `pNext` chain must have the same value which was
    specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
    `maxPrimitiveIndex` member of the
    [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
    structure in the `pNext` chain must have the same value which was
    specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
    `maxGeometryIndex` member of the
    [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
    structure in the `pNext` chain must have the same value which was
    specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
    `format` member of the
    [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
    structure in the `pNext` chain must have the same value which was
    specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
    `dataSize` member of the
    [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
    structure in the `pNext` chain must have the same value which was
    specified when `srcAccelerationStructure` was last built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, and
    `geometry`.triangles.indexType is not `VK_INDEX_TYPE_NONE_KHR`,
    then the value of each index referenced must be the same as the
    corresponding index value when `srcAccelerationStructure` was last
    built
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, the
    `primitiveCount` member of its corresponding
    [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structure must have the
    same value which was specified when `srcAccelerationStructure` was
    last built
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, the corresponding
    `ppBuildRangeInfos`[i][j].`primitiveCount` must be less than or equal to
    [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxInstanceCount`

  * 
    If `pInfos`[i].`mode` is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_BUILD_KHR`, and N is not `0`,
    all addresses between `pInfos`[i].`scratchData`.deviceAddress
    and `pInfos`[i].`scratchData`.deviceAddress {plus} N - 1 must
    be in the buffer device address range of the same buffer, where N is
    given by the `buildScratchSize` member of the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure returned from a
    call to [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md) with an identical
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structure and
    primitive count
  * 
    If `pInfos`[i].`mode` is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, and N is not `0`,
    all addresses between `pInfos`[i].`scratchData`.deviceAddress
    and `pInfos`[i].`scratchData`.deviceAddress {plus} N - 1 must
    be in the buffer device address range of the same buffer, where N is
    given by the `updateScratchSize` member of the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure returned from a
    call to [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md) with an identical
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structure and
    primitive count
  * 
    The buffers from which the buffer device addresses for all of the
    `geometry`.triangles.vertexData, `geometry`.triangles.indexData,
    `geometry`.triangles.transformData, `geometry`.aabbs.data, and
    `geometry`.instances.data members of all
    `pInfos`[i].`pGeometries` and `pInfos`[i].`ppGeometries`
    are queried must have been created with the
    `VK_BUFFER_USAGE_ACCELERATION_STRUCTURE_BUILD_INPUT_READ_ONLY_BIT_KHR`
    usage flag set
  * 
    If `pInfos`[i].`mode` is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, and the size
    reported by the `updateScratchSize` member of the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure returned from a
    call to [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md) with an identical
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structure and
    primitive count is non-zero,
    `pInfos`[i].`scratchData`.deviceAddress must be a device
    address allocated to the application from a buffer created with the
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage flag set
  * 
    If `pInfos`[i].`mode` is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_BUILD_KHR`, and the size
    reported by the `buildScratchSize` member of the
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure returned from a
    call to [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md) with an identical
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structure and
    primitive count is non-zero,
    `pInfos`[i].`scratchData`.deviceAddress must be a device
    address allocated to the application from a buffer created with the
    `VK_BUFFER_USAGE_STORAGE_BUFFER_BIT` usage flag set
  * 
    For each element of `pInfos`, its `scratchData`.deviceAddress
    member must be a multiple of
    [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`minAccelerationStructureScratchOffsetAlignment`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`,
    `geometry`.triangles.vertexData.deviceAddress must be a valid
    `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`,
    `geometry`.triangles.vertexData.deviceAddress must be aligned to:
    * the size of the format specified in `vertexFormat`, in
     bytes, if that format is a packed format
    * the component size of the format specified in
     `vertexFormat`, in bytes, if that format is not a packed format
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if
    `geometry`.triangles.indexType is not `VK_INDEX_TYPE_NONE_KHR`,
    `geometry`.triangles.indexData.deviceAddress must be a valid
    `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, and with
    `geometry`.triangles.indexType not equal to
    `VK_INDEX_TYPE_NONE_KHR`,
    `geometry`.triangles.indexData.deviceAddress must be aligned to the
    size in bytes of the type in `indexType`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if
    `geometry`.triangles.transformData.deviceAddress is not `0`, it
    must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if
    `geometry`.triangles.transformData.deviceAddress is not `0`, it
    must be aligned to `16` bytes
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_AABBS_KHR`,
    `geometry`.aabbs.data.deviceAddress must be a valid
    `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_AABBS_KHR`,
    `geometry`.aabbs.data.deviceAddress must be aligned to `8` bytes
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, if `geometry`.arrayOfPointers
    is `VK_FALSE`, `geometry`.instances.data.deviceAddress must be
    aligned to `16` bytes
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, if `geometry`.arrayOfPointers
    is `VK_TRUE`, `geometry`.instances.data.deviceAddress must be
    aligned to `8` bytes
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, if `geometry`.arrayOfPointers
    is `VK_TRUE`, each element of
    `geometry`.instances.data.deviceAddress in device memory must be
    aligned to `16` bytes
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`,
    `geometry`.instances.data.deviceAddress must be a valid
    `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, each
    [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md)::`accelerationStructureReference`
    value in `geometry`.instances.data.deviceAddress must be `0` or a
    value obtained from [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md) for
    a valid bottom level acceleration structure
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, if
    `VK_GEOMETRY_INSTANCE_DISABLE_OPACITY_MICROMAPS_BIT_KHR` is set in
    [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md)::`flags` then
    `geometry`.instances.data.deviceAddress must refer to an
    acceleration structure that was built with
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_DISABLE_OPACITY_MICROMAPS_BIT_KHR`
    set in [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md)::`flags`
  * 
    `commandBuffer` must not be a protected command buffer
  * 
    For any element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in the
    `geometry`.triangles.pNext chain with a valid `micromap` member,
    then the `micromap` member must have been constructed prior to this
    command's execution on the device
  * 
    For any element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in the
    `geometry`.triangles.pNext chain with a valid `micromap` member,
    then the `micromap` member must have been built with a `type`
    of `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, and the same geometry in the
    original build of `srcAccelerationStructure` was built with an
    instance of [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in
    its `geometry`.triangles.pNext chain with a valid `micromap`
    member, then an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) must be
    included in the `geometry`.triangles.pNext chain with a valid
    `micromap` member
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, and the same geometry in the
    original build of `srcAccelerationStructure` was built with an
    instance of [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in
    its `geometry`.triangles.pNext chain with its `micromap` member
    equal to `VK_NULL_HANDLE`, then an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) must be
    included in the `geometry`.triangles.pNext chain with its
    `micromap` member equal to `VK_NULL_HANDLE`
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, then for each
    [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure referred to by its
    `pGeometries` or `ppGeometries` members, if `geometryType`
    is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, and the same geometry in the
    original build of `srcAccelerationStructure` was not built with an
    instance of [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in
    its `geometry`.triangles.pNext chain, then an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) must not be
    included in the `geometry`.triangles.pNext chain
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its
    `srcAccelerationStructure` was originally built without the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_UPDATE_BIT_KHR`
    flag, and `srcAccelerationStructure` was constructed by
    deserialization with [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md),
    then for each [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure
    referred to by its `pGeometries` or `ppGeometries` members, if
    `geometryType` is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, and the same
    geometry in the original build of `srcAccelerationStructure` was
    built with an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in its
    `geometry`.triangles.pNext chain with a valid `micromap` member,
    then an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) must be
    included in the `geometry`.triangles.pNext chain with a
    `micromap` that was deserialized from the serialized data of the
    `micromap` in the original build of `srcAccelerationStructure`
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its
    `srcAccelerationStructure` was originally built without
    either the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_DATA_UPDATE_BIT_EXT`
    or
    the
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_OPACITY_MICROMAP_UPDATE_BIT_KHR`
    flags, and `srcAccelerationStructure` was not constructed by
    deserialization with [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md),
    then for each [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure
    referred to by its `pGeometries` or `ppGeometries` members, if
    `geometryType` is `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, and the same
    geometry in the original build of `srcAccelerationStructure` was
    built with an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in its
    `geometry`.triangles.pNext chain with a valid `micromap` member,
    then an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) must be
    included in the `geometry`.triangles.pNext chain with the same
    `micromap` handle as the original build
  * 
    For any element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md) in the
    `geometry`.triangles.pNext chain, then its `micromap` member
    must have been constructed prior to this command's execution on the
    device
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md) in the
    `geometry`.triangles.pNext chain, and its `indexType` is
    `VK_INDEX_TYPE_NONE_KHR`, then its `indexBuffer`.deviceAddress
    must be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md) in the
    `geometry`.triangles.pNext chain, and its `indexType` is not
    `VK_INDEX_TYPE_NONE_KHR`, then its `indexBuffer`.deviceAddress
    must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`, if
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`indexType` is
    `VK_INDEX_TYPE_NONE_KHR`, then its `indexData`.deviceAddress
    must be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`, if
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`indexType` is
    not `VK_INDEX_TYPE_NONE_KHR`, then its `indexData`.deviceAddress
    must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`,
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`vertexData`.deviceAddress
    must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`,
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`radiusData`.deviceAddress
    must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`, if
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`indexType`
    is `VK_INDEX_TYPE_NONE_KHR`, then its `indexData`.deviceAddress
    must be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`, if
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`indexType`
    is not `VK_INDEX_TYPE_NONE_KHR`, then its
    `indexData`.deviceAddress must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`,
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`vertexData`.deviceAddress
    must be a valid `VkDeviceAddress`
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`,
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`radiusData`.deviceAddress
    must be a valid `VkDeviceAddress`

  * 
    For each `pInfos`[i], `dstAccelerationStructure` must have been
    created with a value of
    [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`size` greater than or
    equal to either:
    * the memory size required by the build operation, as returned by
     [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md) with
     $`pBuildInfo` = `pInfos`[i]$ and with each element of the
     `pMaxPrimitiveCounts` array greater than or equal to the equivalent
     `ppBuildRangeInfos`[i][j].`primitiveCount` values for `j` in
     $[0,`pInfos`[i].`geometryCount`)$ or,
    * the result of querying the corresponding
     `VK_QUERY_TYPE_ACCELERATION_STRUCTURE_COMPACTED_SIZE_KHR`, if
     updating a compacted acceleration structure
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md) in the
    `geometry`.triangles.pNext chain, then its
    `vertexData`.deviceAddress must be a valid `VkDeviceAddress`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfos` must be a valid pointer to an array of `infoCount` valid [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structures
*  `ppBuildRangeInfos` must be a valid pointer to an array of `infoCount` [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  `infoCount` must be greater than `0`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Outside|VK_QUEUE_COMPUTE_BIT|Action
```

### Conditional Rendering
vkCmdBuildAccelerationStructuresKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_acceleration_structure, [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md), [VkCommandBuffer](VkCommandBuffer.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBuildAccelerationStructuresKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md), [VkAccelerationStructureGeometryAabbsDataKHR](VkAccelerationStructureGeometryAabbsDataKHR.md), [VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md), [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md), [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md), [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md), [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md), [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md), [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md), [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md).

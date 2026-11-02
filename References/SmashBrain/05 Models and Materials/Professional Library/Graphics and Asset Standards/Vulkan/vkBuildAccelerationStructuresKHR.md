---
title: "vkBuildAccelerationStructuresKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkBuildAccelerationStructuresKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkBuildAccelerationStructuresKHR - Build an acceleration structure on the host

## C Specification

To build acceleration structures on the host, call:

WARNING: This functionality is superseded by vkCmdBuildAccelerationStructuresKHR. See Legacy Functionality for more information.

```c
VkResult vkBuildAccelerationStructuresKHR(
    VkDevice                                    device,
    VkDeferredOperationKHR                      deferredOperation,
    uint32_t                                    infoCount,
    const VkAccelerationStructureBuildGeometryInfoKHR* pInfos,
    const VkAccelerationStructureBuildRangeInfoKHR* const* ppBuildRangeInfos);
```

## Parameters

  * `device` is the `VkDevice` for which the acceleration structures
    are being built.
  * `deferredOperation` is an optional `VkDeferredOperationKHR` to
    [request deferral](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#deferred-host-operations-requesting) for this
    command.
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

This command fulfills the same task as
[vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md) but is executed by the host.

The `vkBuildAccelerationStructuresKHR` command provides the ability to
initiate multiple acceleration structure builds, however there is no
ordering or synchronization implied between any of the individual
acceleration structure builds.

**NOTE**
This means that an application cannot build a top-level acceleration
structure in the same `vkBuildAccelerationStructuresKHR` call as the
associated bottom-level or instance acceleration structures are being built.
There also cannot be any memory aliasing between any acceleration structure
memories or scratch memories being used by any of the builds.

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructureHostCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructureHostCommands)
    feature must be enabled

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
    Any previous deferred operation that was associated with
    `deferredOperation` must be complete
  * 
    Each element of `ppBuildRangeInfos`[i] must be a valid pointer to
    an array of `pInfos`[i].`geometryCount`
    [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structures
  * 
    For each element of `pInfos`, its `dstAccelerationStructure`
    member must have been created with
    [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md)
  * 
    For each element of `pInfos`, its `dstAccelerationStructure`
    member must be bound to host-visible device memory
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, its
    `srcAccelerationStructure` member must have been created with
    [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md)
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR` the `buffer`
    used to create its `srcAccelerationStructure` member must be bound
    to host-visible device memory
  * 
    For each element of `pInfos`, the acceleration structure referenced
    by the `geometry`.instances.data member of any element of
    `pGeometries` or `ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR` must have been created with
    [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md)
  * 
    For each element of `pInfos`, each acceleration structure referenced
    by the `geometry`.instances.data member of any element of
    `pGeometries` or `ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR` must be bound to host-visible
    device memory
  * 
    If `pInfos`[i].`mode` is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_BUILD_KHR`, and N is not `0`,
    all addresses between `pInfos`[i].`scratchData`.hostAddress and
    `pInfos`[i].`scratchData`.hostAddress ${plus} N - 1$ must
    be valid host memory, where N is given by the `buildScratchSize`
    member of the [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure
    returned from a call to [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md)
    with an identical [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md)
    structure and primitive count
  * 
    If `pInfos`[i].`mode` is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`, and N is not `0`,
    all addresses between `pInfos`[i].`scratchData`.hostAddress and
    `pInfos`[i].`scratchData`.hostAddress ${plus} N - 1$ must
    be valid host memory, where N is given by the `updateScratchSize`
    member of the [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure
    returned from a call to [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md)
    with an identical [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md)
    structure and primitive count
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`,
    `geometry`.triangles.vertexData.hostAddress must be a valid host
    address
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if
    `geometry`.triangles.indexType is not `VK_INDEX_TYPE_NONE_KHR`,
    `geometry`.triangles.indexData.hostAddress must be a valid host
    address
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if
    `geometry`.triangles.transformData.hostAddress is not `0`, it must
    be a valid host address
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_AABBS_KHR`, `geometry`.aabbs.data.hostAddress
    must be a valid host address
  * 
    For each element of `pInfos`, its `dstAccelerationStructure`
    member must be bound to memory that was not allocated with multiple
    instances
  * 
    For each element of `pInfos`, if its `mode` member is
    `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR` the `buffer`
    used to create its `srcAccelerationStructure` member must be bound
    to memory that was not allocated with multiple instances
  * 
    For each element of `pInfos`, each acceleration structure referenced
    by the `geometry`.instances.data member of any element of
    `pGeometries` or `ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR` must be bound to memory that was
    not allocated with multiple instances
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`,
    `geometry`.instances.data.hostAddress must be a valid host address
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR`, each
    [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md)::`accelerationStructureReference`
    value in `geometry`.instances.data.hostAddress must be a valid
    `VkAccelerationStructureKHR` object
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_INSTANCES_KHR` with
    `VK_BUILD_ACCELERATION_STRUCTURE_MOTION_BIT_NV` set, each
    `accelerationStructureReference` in any structure in
    [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md) value in
    `geometry`.instances.data.hostAddress must be a valid
    `VkAccelerationStructureKHR` object
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md) in the
    `geometry`.triangles.pNext chain, then its
    `vertexData`.hostAddress must not be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md) in the
    `geometry`.triangles.pNext chain, and its `indexType` is
    `VK_INDEX_TYPE_NONE_KHR`, then its `indexBuffer`.hostAddress
    must be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md) in the
    `geometry`.triangles.pNext chain, and its `indexType` is not
    `VK_INDEX_TYPE_NONE_KHR`, then its `indexBuffer`.hostAddress
    must not be 0
  * 
    For any element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if there is an instance of
    [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) in the
    `geometry`.triangles.pNext chain its `micromap` member must be
    dlink:VK_NULL_HANDLE
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`, if
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`indexType` is
    `VK_INDEX_TYPE_NONE_KHR`, then its `indexData`.hostAddress must
    be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`, if
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`indexType` is
    not `VK_INDEX_TYPE_NONE_KHR`, then its `indexData`.hostAddress
    must not be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`,
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`vertexData`.hostAddress
    must not be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_SPHERES_NV`,
    [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`radiusData`.hostAddress
    must not be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`, if
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`indexType`
    is `VK_INDEX_TYPE_NONE_KHR`, then its `indexData`.hostAddress
    must be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`, if
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`indexType`
    is not `VK_INDEX_TYPE_NONE_KHR`, then its
    `indexData`.hostAddress must not be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`,
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`vertexData`.hostAddress
    must not be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries` with a `geometryType` of
    `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`,
    [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`radiusData`.hostAddress
    must not be 0
  * 
    For each element of `pInfos`[i].`pGeometries` or
    `pInfos`[i].`ppGeometries`, `geometryType` must not be
    `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `deferredOperation` is not dlink:VK_NULL_HANDLE, `deferredOperation` must be a valid `VkDeferredOperationKHR` handle
*  `pInfos` must be a valid pointer to an array of `infoCount` valid [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structures
*  `ppBuildRangeInfos` must be a valid pointer to an array of `infoCount` [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structures
*  `infoCount` must be greater than `0`
*  If `deferredOperation` is a valid handle, it must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_OPERATION_DEFERRED_KHR`
* `VK_OPERATION_NOT_DEFERRED_KHR`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_acceleration_structure, [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md), `VkDeferredOperationKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkBuildAccelerationStructuresKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md), [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md), [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md), [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md), [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md), [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md), [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md), [VkResult](VkResult.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md), [vkCreateAccelerationStructureKHR](vkCreateAccelerationStructureKHR.md), [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md).

---
title: "vkCmdBuildAccelerationStructuresIndirectKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# vkCmdBuildAccelerationStructuresIndirectKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBuildAccelerationStructuresIndirectKHR - Build an acceleration structure with some parameters provided on the device

## C Specification

To build acceleration structures with some parameters sourced on the device
call:

```c
void vkCmdBuildAccelerationStructuresIndirectKHR(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    infoCount,
    const VkAccelerationStructureBuildGeometryInfoKHR* pInfos,
    const VkDeviceAddress*                      pIndirectDeviceAddresses,
    const uint32_t*                             pIndirectStrides,
    const uint32_t* const*                      ppMaxPrimitiveCounts);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `infoCount` is the number of acceleration structures to build.
  * `pInfos` is a pointer to an array of `infoCount`
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structures defining
    the geometry used to build each acceleration structure.
  * `pIndirectDeviceAddresses` is a pointer to an array of
    `infoCount` buffer device addresses which point to
    `pInfos`[i].`geometryCount`
    [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structures defining
    dynamic offsets to the addresses where geometry data is stored, as
    defined by `pInfos`[i].
  * `pIndirectStrides` is a pointer to an array of `infoCount` byte
    strides between elements of `pIndirectDeviceAddresses`.
  * `ppMaxPrimitiveCounts` is a pointer to an array of `infoCount`
    pointers to arrays of `pInfos`[i].`geometryCount` values
    indicating the maximum number of primitives that will be built by this
    command for each geometry.

## Description

Accesses to any device memory referenced by this command must be
synchronized as with
[vkCmdBuildAccelerationStructuresKHR](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#acceleration-structure-scratch).

Accesses to any element of `pIndirectDeviceAddresses` must be
[synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies) with the
`VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
[pipeline stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages) and an
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types) of
`VK_ACCESS_INDIRECT_COMMAND_READ_BIT`.

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructureIndirectBuild`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructureIndirectBuild)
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
    `ppMaxPrimitiveCounts`[i][j] must be less than or equal to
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
    For each element of `pIndirectDeviceAddresses`[i], all device
    addresses between `pIndirectDeviceAddresses`[i] and
    $`pIndirectDeviceAddresses`[i] {plus}
    (`pInfos`[i].`geometryCount` {times} `pIndirectStrides`[i]) -
    1$ must be in the buffer device address range of the same buffer
  * 
    For each element of `pIndirectDeviceAddresses`, the buffer from
    which it was queried must have been created with the
    `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage flag set
  * 
    Each element of `pIndirectDeviceAddresses` must be a multiple of
    `4`
  * 
    Each element of `pIndirectStrides` must be a multiple of `4`
  * 
    Each [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structure referenced
    by any element of `pIndirectDeviceAddresses` must be a valid
    [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structure
  * 
    `pInfos`[i].`dstAccelerationStructure` must have been created
    with a value of [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md)::`size`
    greater than or equal to the memory size required by the build
    operation, as returned by [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md)
    with $`pBuildInfo` = `pInfos`[i]$ and
    $`pMaxPrimitiveCounts` = `ppMaxPrimitiveCounts`[i]$
  * 
    Each `ppMaxPrimitiveCounts`[i][j] must be greater than or equal to
    the `primitiveCount` value specified by the
    [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structure located at
    $`pIndirectDeviceAddresses`[i] {plus} (`j` {times}
    `pIndirectStrides`[i])$
  * 
    For any element of `pInfos`, its `type` member must not be
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pInfos` must be a valid pointer to an array of `infoCount` valid [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structures
*  `pIndirectDeviceAddresses` must be a valid pointer to an array of `infoCount` `VkDeviceAddress` values
*  `pIndirectStrides` must be a valid pointer to an array of `infoCount` `uint32_t` values
*  `ppMaxPrimitiveCounts` must be a valid pointer to an array of `infoCount` `uint32_t` values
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
vkCmdBuildAccelerationStructuresIndirectKHR is not affected by conditional rendering

## See Also

reflink:VK_KHR_acceleration_structure, [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceAddress`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBuildAccelerationStructuresIndirectKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkAccelerationStructureCreateInfoKHR](VkAccelerationStructureCreateInfoKHR.md), [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md), [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md), [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md), [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md), [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md), [vkCmdCopyMemoryToAccelerationStructureKHR](vkCmdCopyMemoryToAccelerationStructureKHR.md), [vkGetAccelerationStructureBuildSizesKHR](vkGetAccelerationStructureBuildSizesKHR.md), [vkGetAccelerationStructureDeviceAddressKHR](vkGetAccelerationStructureDeviceAddressKHR.md).

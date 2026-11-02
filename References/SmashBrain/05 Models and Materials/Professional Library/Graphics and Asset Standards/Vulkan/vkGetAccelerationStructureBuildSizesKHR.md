---
title: "vkGetAccelerationStructureBuildSizesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkGetAccelerationStructureBuildSizesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetAccelerationStructureBuildSizesKHR - Retrieve the required size for an acceleration structure

## C Specification

To get the build sizes for an acceleration structure, call:

```c
void vkGetAccelerationStructureBuildSizesKHR(
    VkDevice                                    device,
    VkAccelerationStructureBuildTypeKHR         buildType,
    const VkAccelerationStructureBuildGeometryInfoKHR* pBuildInfo,
    const uint32_t*                             pMaxPrimitiveCounts,
    VkAccelerationStructureBuildSizesInfoKHR*   pSizeInfo);
```

## Parameters

  * `device` is the logical device that will be used for creating the
    acceleration structure.
  * `buildType` defines whether host or device operations (or both) are
    being queried for.
  * `pBuildInfo` is a pointer to a
    [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structure describing
    parameters of a build operation.
  * `pMaxPrimitiveCounts` is a pointer to an array of
    `pBuildInfo`->geometryCount `uint32_t` values defining the number
    of primitives built into each geometry.
  * `pSizeInfo` is a pointer to a
    [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure which returns
    the size required for an acceleration structure and the sizes required
    for the scratch buffers, given the build parameters.
    The size requirements for a scratch buffer may be zero.

## Description

The `srcAccelerationStructure`, `dstAccelerationStructure`, and
`mode` members of `pBuildInfo` are ignored.
Any `VkDeviceOrHostAddressKHR`, `VkDeviceOrHostAddressConstKHR`, or
`VkDeviceAddress` members of `pBuildInfo` are ignored by this
command, except that the `hostAddress` member of
[VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`transformData`
will be examined to check if it is `NULL`.

An acceleration structure created with the `accelerationStructureSize`
returned by this command supports any build or update with a
[VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structure and array of
[VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) structures subject to the
following properties:

  * The build command is a host build command, and `buildType` is
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_HOST_KHR` or
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_HOST_OR_DEVICE_KHR`
  * The build command is a device build command, and `buildType` is
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_DEVICE_KHR` or
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_HOST_OR_DEVICE_KHR`
  * For [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md):
    * Its `type` and `flags` members are equal to
     `pBuildInfo`->type and `pBuildInfo`->flags, respectively.
    * `geometryCount` is less than or equal to
     `pBuildInfo`->geometryCount.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, its `geometryType` member is equal to
     `pBuildInfo`->geometryType.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, its `flags` member is equal to the corresponding
     member of the same element in `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, the `vertexFormat` and
     `indexType` members of `geometry`.triangles are equal to the
     corresponding members of the same element in `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, the `maxVertex` member of
     `geometry`.triangles is less than or equal to the corresponding
     member of the same element in `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the applicable address in the
     `transformData` member of `geometry`.triangles is not `NULL`,
     the corresponding `transformData`.hostAddress parameter in
     `pBuildInfo` is not `NULL`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_MICROMAP_KHR`, the sum of usage information in
     either the `pUsageCounts` or `ppUsageCounts` members of the
     [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md) structure in its
     `pNext` chain is equal to the sum of usage information in the
     corresponding members of `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the `pNext` chain contains
     [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) the
     corresponding member of `pBuildInfo` also contains
     [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md) and with an
     equivalent `micromap`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
     `numTriangles` member of the
     [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
     structure in the `pNext` chain is less than or equal to the
     corresponding member of the same element in `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
     `numVertices` member of the
     [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
     structure in the `pNext` chain is less than or equal to the
     corresponding member of the same element in `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
     `maxPrimitiveIndex` member of the
     [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
     structure in the `pNext` chain is less than or equal to the
     corresponding member of the same element in `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
     `maxGeometryIndex` member of the
     [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
     structure in the `pNext` chain is less than or equal to the
     corresponding member of the same element in `pBuildInfo`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, the
     `format` member of the
     [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
     structure in the `pNext` chain is equal to the corresponding member
     of the same element in `pBuildInfo`.
  * For each [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) corresponding to
    the [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md):
    * Its `primitiveCount` member is less than or equal to the
     corresponding element of `pMaxPrimitiveCounts`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the `pNext` chain contains
     [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md) the
     corresponding member of `pBuildInfo` also contains
     [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md) and with an
     equivalent `micromap`.
    * For each element of either `pGeometries` or `ppGeometries` at a
     given index, with a `geometryType` member equal to
     `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the `pNext` chain contains
     [VkAccelerationStructureTrianglesDisplacementMicromapNV](VkAccelerationStructureTrianglesDisplacementMicromapNV.md) the
     corresponding member of `pBuildInfo` also contains
     [VkAccelerationStructureTrianglesDisplacementMicromapNV](VkAccelerationStructureTrianglesDisplacementMicromapNV.md) and with
     an equivalent `micromap`.
  * For each [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md) corresponding to
    the [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md):
    * Its `primitiveCount` member is less than or equal to the
     corresponding element of `pMaxPrimitiveCounts`.

Similarly, the `updateScratchSize` value will support any build command
specifying the `VK_BUILD_ACCELERATION_STRUCTURE_MODE_UPDATE_KHR`
`mode` under the above conditions, and the `buildScratchSize` value
will support any build command specifying the
`VK_BUILD_ACCELERATION_STRUCTURE_MODE_BUILD_KHR` `mode` under the
above conditions.

### Valid Usage
  * 
    The [[VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md)::`accelerationStructure`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-accelerationStructure)
    feature must be enabled
  * 
    If `device` was created with multiple physical devices, then the
    [`bufferDeviceAddressMultiDevice`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressMultiDevice) feature must be enabled
  * 
    If `pBuildInfo`->geometryCount is not `0`
    and `pBuildInfo`->type is not
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`
    , `pMaxPrimitiveCounts` must be a valid pointer to an array of
    `pBuildInfo`->geometryCount `uint32_t` values
  * 
    If `pBuildInfo`->type is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`,
    `pMaxPrimitiveCounts` must equal `NULL`
  * 
    If `pBuildInfo`->type is
    `VK_ACCELERATION_STRUCTURE_TYPE_OPACITY_MICROMAP_KHR`,
    `buildType` must equal
    `VK_ACCELERATION_STRUCTURE_BUILD_TYPE_DEVICE_KHR`
  * 
    If `pBuildInfo`->pGeometries or `pBuildInfo`->ppGeometries has a
    `geometryType` of `VK_GEOMETRY_TYPE_INSTANCES_KHR`, each
    `pMaxPrimitiveCounts`[i] must be less than or equal to
    [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md)::`maxInstanceCount`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `buildType` must be a valid `VkAccelerationStructureBuildTypeKHR` value
*  `pBuildInfo` must be a valid pointer to a valid [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md) structure
*  If `pMaxPrimitiveCounts` is not `NULL`, `pMaxPrimitiveCounts` must be a valid pointer to an array of `pBuildInfo`->geometryCount `uint32_t` values
*  `pSizeInfo` must be a valid pointer to a [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md) structure

## See Also

reflink:VK_KHR_acceleration_structure, [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), `VkAccelerationStructureBuildTypeKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetAccelerationStructureBuildSizesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureBuildGeometryInfoKHR](VkAccelerationStructureBuildGeometryInfoKHR.md), [VkAccelerationStructureBuildRangeInfoKHR](VkAccelerationStructureBuildRangeInfoKHR.md), [VkAccelerationStructureBuildSizesInfoKHR](VkAccelerationStructureBuildSizesInfoKHR.md), [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md), [VkAccelerationStructureGeometryMicromapDataKHR](VkAccelerationStructureGeometryMicromapDataKHR.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkAccelerationStructureTrianglesDisplacementMicromapNV](VkAccelerationStructureTrianglesDisplacementMicromapNV.md), [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md), [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md), [VkPhysicalDeviceAccelerationStructureFeaturesKHR](VkPhysicalDeviceAccelerationStructureFeaturesKHR.md), [VkPhysicalDeviceAccelerationStructurePropertiesKHR](VkPhysicalDeviceAccelerationStructurePropertiesKHR.md).

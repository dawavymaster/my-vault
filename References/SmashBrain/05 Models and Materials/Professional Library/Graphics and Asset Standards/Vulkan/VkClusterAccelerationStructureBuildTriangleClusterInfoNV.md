---
title: "VkClusterAccelerationStructureBuildTriangleClusterInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkClusterAccelerationStructureBuildTriangleClusterInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkClusterAccelerationStructureBuildTriangleClusterInfoNV - Parameters describing build operation for a cluster acceleration structure

## C Specification

The `VkClusterAccelerationStructureBuildTriangleClusterInfoNV` structure
is defined as:

```c
typedef struct VkClusterAccelerationStructureBuildTriangleClusterInfoNV {
    uint32_t                                                         clusterID;
    VkClusterAccelerationStructureClusterFlagsNV                     clusterFlags;
    uint32_t                                                         triangleCount:9;
    uint32_t                                                         vertexCount:9;
    uint32_t                                                         positionTruncateBitCount:6;
    uint32_t                                                         indexType:4;
    uint32_t                                                         opacityMicromapIndexType:4;
    VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV    baseGeometryIndexAndGeometryFlags;
    uint16_t                                                         indexBufferStride;
    uint16_t                                                         vertexBufferStride;
    uint16_t                                                         geometryIndexAndFlagsBufferStride;
    uint16_t                                                         opacityMicromapIndexBufferStride;
    VkDeviceAddress                                                  indexBuffer;
    VkDeviceAddress                                                  vertexBuffer;
    VkDeviceAddress                                                  geometryIndexAndFlagsBuffer;
    VkDeviceAddress                                                  opacityMicromapArray;
    VkDeviceAddress                                                  opacityMicromapIndexBuffer;
} VkClusterAccelerationStructureBuildTriangleClusterInfoNV;
```

## Members

  * `clusterID` is a user specified identifier assigned to this cluster.
  * `clusterFlags` is a bitmask of
    `VkClusterAccelerationStructureClusterFlagBitsNV` values describing
    flags how the cluster should be built.
  * `triangleCount` is the number of triangles in this cluster.
  * `vertexCount` is the number of unique vertices in this cluster.
  * `positionTruncateBitCount` is the number of bits starting at the
    lowest bit (i.e. the LSBs of the mantissa), of each vertex position that
    will be truncated to zero to improve floating-point compression.
  * `indexType` is a single
    `VkClusterAccelerationStructureIndexFormatFlagBitsNV` value
    specifying the index type in `indexBuffer`.
  * `opacityMicromapIndexType` is a single
    `VkClusterAccelerationStructureIndexFormatFlagBitsNV` value
    specifying the index type in `opacityMicromapIndexBuffer`.
  * `baseGeometryIndexAndGeometryFlags` is a
    [VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV](VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV.md)
    value specifying the base geometry index and flags for all triangles in
    the cluster.
  * `indexBufferStride` is the stride in bytes in `indexBuffer` with
    `0` meaning the values are tightly-packed.
  * `vertexBufferStride` is the stride in bytes in `vertexBuffer`
    with `0` meaning the values are tightly-packed.
  * `geometryIndexAndFlagsBufferStride` is the stride in bytes in
    `geometryIndexAndFlagsBuffer` with `0` meaning the values are
    tightly-packed.
  * `opacityMicromapIndexBufferStride` is the stride in bytes in
    `opacityMicromapIndexBuffer` with `0` meaning the values are
    tightly-packed.
  * `indexBuffer` is a device address containing the indices of the
    vertices in the cluster and are of type `indexType`.
  * `vertexBuffer` is a device address containing the vertex data of the
    triangles in the cluster with format specified in
    [VkClusterAccelerationStructureTriangleClusterInputNV](VkClusterAccelerationStructureTriangleClusterInputNV.md)::`vertexFormat`.
  *  `geometryIndexAndFlagsBuffer` is
    either `0` or an address containing strided
    [VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV](VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV.md)
    values specifying the geometry index and flag for every triangle in the
    cluster.
  * `opacityMicromapArray` is either `0` or specifies the address of a
    valid opacity micromap array to reference from the cluster acceleration
    structure.
    If it is `0`, then opacity micromaps will be disabled for this cluster
    acceleration structure.
  * `opacityMicromapIndexBuffer` is either `0` or specifies the address
    of a strided array with size equal to the number of triangles or indices
    into the opacity micromap array.
    If `opacityMicromapIndexBuffer` is `0` then the index used is the
    index of the triangle in the geometry.

## Description

The C language specification does not define the ordering of bit-fields, but
in practice, this structure produces the correct layout with existing
compilers.
The intended bit pattern is the following:

  * `triangleCount`, `vertexCount`, `positionTruncateBitCount`,
    `indexType` and `opacityMicromapIndexType` occupy the same
    memory as if a single `uint32_t` was specified in their place
    * `triangleCount` occupies the 9 least significant bits of that
     memory
    * `vertexCount` occupies the next 9 least significant bits of that
     memory
    * `positionTruncateBitCount` occupies the next 6 least significant
     bits of that memory
    * `indexType` occupies the next 4 least significant bits of that
     memory
    * `opacityMicromapIndexType` occupies the 4 most significant bits of
     that memory

If a compiler produces code that diverges from that pattern, applications
must employ another method to set values according to the correct bit
pattern.

### Valid Usage
  * 
    `clusterID` must not be 0xFFFFFFFF
  * 
    `triangleCount` must be less than or equal to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`maxTrianglesPerCluster`
  * 
    `vertexCount` must be less than or equal to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`maxVerticesPerCluster`
  * 
    `indexType` must only have a single bit set
  * 
    `opacityMicromapIndexType` must only have a single bit set
  * 
    `positionTruncateBitCount` must be greater than or equal to
    [VkClusterAccelerationStructureTriangleClusterInputNV](VkClusterAccelerationStructureTriangleClusterInputNV.md)::`minPositionTruncateBitCount`
    and less than or equal to `32`
  * 
    `indexBufferStride` must be `0` or a multiple of `indexType`
  * 
    `vertexBufferStride` must be `0` or a multiple of value specified
    in
    [VkClusterAccelerationStructureTriangleClusterInputNV](VkClusterAccelerationStructureTriangleClusterInputNV.md)::`vertexFormat`
  * 
    The maximum geometry index after using the values in
    `baseGeometryIndex` and `geometryIndexBuffer` must be less than
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`maxClusterGeometryIndex`
  * 
    If `opacityMicromapArray` is not `0`, then the cluster acceleration
    structure must have been built with
    `VK_BUILD_ACCELERATION_STRUCTURE_ALLOW_CLUSTER_OPACITY_MICROMAPS_BIT_NV`
    flag set in [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md)::`flags`

### Valid Usage (Implicit)
*  If `clusterFlags` is not `0`, `clusterFlags` must be a valid combination of `VkClusterAccelerationStructureClusterFlagBitsNV` values
*  `indexBuffer` must be a valid `VkDeviceAddress` value
*  `vertexBuffer` must be a valid `VkDeviceAddress` value
*  If `geometryIndexAndFlagsBuffer` is not `0`, `geometryIndexAndFlagsBuffer` must be a valid `VkDeviceAddress` value
*  If `opacityMicromapArray` is not `0`, `opacityMicromapArray` must be a valid `VkDeviceAddress` value
*  If `opacityMicromapIndexBuffer` is not `0`, `opacityMicromapIndexBuffer` must be a valid `VkDeviceAddress` value

## See Also

reflink:VK_NV_cluster_acceleration_structure, tlink:VkClusterAccelerationStructureClusterFlagsNV, [VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV](VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV.md), `VkDeviceAddress`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkClusterAccelerationStructureBuildTriangleClusterInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV](VkClusterAccelerationStructureGeometryIndexAndGeometryFlagsNV.md), [VkClusterAccelerationStructureInputInfoNV](VkClusterAccelerationStructureInputInfoNV.md), [VkClusterAccelerationStructureTriangleClusterInputNV](VkClusterAccelerationStructureTriangleClusterInputNV.md), [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md).

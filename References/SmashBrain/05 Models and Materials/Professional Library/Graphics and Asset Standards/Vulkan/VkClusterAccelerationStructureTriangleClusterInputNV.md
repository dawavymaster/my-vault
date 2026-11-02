---
title: "VkClusterAccelerationStructureTriangleClusterInputNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkClusterAccelerationStructureTriangleClusterInputNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkClusterAccelerationStructureTriangleClusterInputNV - Parameters describing a cluster acceleration structure

## C Specification

The `VkClusterAccelerationStructureTriangleClusterInputNV` structure is
defined as:

```c
typedef struct VkClusterAccelerationStructureTriangleClusterInputNV {
    VkStructureType    sType;
    void*              pNext;
    VkFormat           vertexFormat;
    uint32_t           maxGeometryIndexValue;
    uint32_t           maxClusterUniqueGeometryCount;
    uint32_t           maxClusterTriangleCount;
    uint32_t           maxClusterVertexCount;
    uint32_t           maxTotalTriangleCount;
    uint32_t           maxTotalVertexCount;
    uint32_t           minPositionTruncateBitCount;
} VkClusterAccelerationStructureTriangleClusterInputNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vertexFormat` is the [VkFormat](VkFormat.md) of each vertex element.
  * `maxGeometryIndexValue` is the maximum geometry index value for any
    constructed geometry.
  * `maxClusterUniqueGeometryCount` is the maximum number of unique
    values of the geometry index for each cluster or cluster template.
  *  `maxClusterTriangleCount` is the maximum
    number of triangles in a cluster or cluster template.
  * `maxClusterVertexCount` is the maximum number of unique vertices in
    the cluster's index buffer.
  * `maxTotalTriangleCount` is the sum of all triangles across all
    clusters or cluster templates.
  * `maxTotalVertexCount` is the maximum number of vertices across all
    clusters or cluster templates.
  *  `minPositionTruncateBitCount`
    is the least value specified in cluster build in
    [VkClusterAccelerationStructureBuildTriangleClusterInfoNV](VkClusterAccelerationStructureBuildTriangleClusterInfoNV.md)::`positionTruncateBitCount`
    or cluster template build in
    [VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV](VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV.md)::`positionTruncateBitCount`.

## Description

### Valid Usage
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-view-format-features) of
    `vertexFormat` must contain
    `VK_FORMAT_FEATURE_ACCELERATION_STRUCTURE_VERTEX_BUFFER_BIT_KHR`
  * 
    `maxClusterTriangleCount` must be less than or equal to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`maxTrianglesPerCluster`
  * 
    `maxClusterVertexCount` must be less than or equal to
    [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md)::`maxVerticesPerCluster`
  * 
    `minPositionTruncateBitCount` must be less than or equal to `32`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CLUSTER_ACCELERATION_STRUCTURE_TRIANGLE_CLUSTER_INPUT_NV`
*  `pNext` must be `NULL`
*  `vertexFormat` must be a valid [VkFormat](VkFormat.md) value

## See Also

reflink:VK_NV_cluster_acceleration_structure, `VkClusterAccelerationStructureOpInputNV`, [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkClusterAccelerationStructureTriangleClusterInputNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkClusterAccelerationStructureBuildTriangleClusterInfoNV](VkClusterAccelerationStructureBuildTriangleClusterInfoNV.md), [VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV](VkClusterAccelerationStructureBuildTriangleClusterTemplateInfoNV.md), [VkFormat](VkFormat.md), [VkPhysicalDeviceClusterAccelerationStructurePropertiesNV](VkPhysicalDeviceClusterAccelerationStructurePropertiesNV.md), [VkStructureType](VkStructureType.md).

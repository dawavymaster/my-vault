---
title: "VkAccelerationStructureGeometryTrianglesDataKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureGeometryTrianglesDataKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureGeometryTrianglesDataKHR - Structure specifying a triangle geometry in a bottom-level acceleration structure

## C Specification

The `VkAccelerationStructureGeometryTrianglesDataKHR` structure is
defined as:

```c
typedef struct VkAccelerationStructureGeometryTrianglesDataKHR {
    VkStructureType                  sType;
    const void*                      pNext;
    VkFormat                         vertexFormat;
    VkDeviceOrHostAddressConstKHR    vertexData;
    VkDeviceSize                     vertexStride;
    uint32_t                         maxVertex;
    VkIndexType                      indexType;
    VkDeviceOrHostAddressConstKHR    indexData;
    VkDeviceOrHostAddressConstKHR    transformData;
} VkAccelerationStructureGeometryTrianglesDataKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vertexFormat` is the [VkFormat](VkFormat.md) of each vertex element.
  * `vertexData` is a device or host address of memory containing vertex
    data for this geometry.
  * `vertexStride` is the stride in bytes between each vertex.
  * `maxVertex` is the number of vertices in `vertexData` minus one.
  * `indexType` is the `VkIndexType` of each index element.
  * `indexData` is a device or host address of memory containing index
    data for this geometry.
    When `indexType` is `VK_INDEX_TYPE_NONE_KHR` it must be `NULL`.
  * `transformData` is a device or host address to memory containing an
    optional reference to a `VkTransformMatrixKHR` structure describing
    a transformation from the space in which the vertices in this geometry
    are described to the space in which the acceleration structure is
    defined.

## Description

**NOTE**
Unlike the stride for vertex buffers in
`VkVertexInputBindingDescription` for graphics pipelines which must not
exceed `maxVertexInputBindingStride`, `vertexStride` for
acceleration structure geometry is instead restricted to being a 32-bit
value.

### Valid Usage
  * 
    `vertexStride` must be a multiple of the size in bytes of the
    smallest component of `vertexFormat`
  * 
    `vertexStride` must be less than or equal to $2^32^-1$
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-view-format-features) of
    `vertexFormat` must contain
    `VK_FORMAT_FEATURE_ACCELERATION_STRUCTURE_VERTEX_BUFFER_BIT_KHR`
  * 
    `indexType` must be `VK_INDEX_TYPE_UINT16`,
    `VK_INDEX_TYPE_UINT32`, or `VK_INDEX_TYPE_NONE_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_GEOMETRY_TRIANGLES_DATA_KHR`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md), [VkAccelerationStructureTrianglesDisplacementMicromapNV](VkAccelerationStructureTrianglesDisplacementMicromapNV.md), [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md), or [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `vertexFormat` must be a valid [VkFormat](VkFormat.md) value
*  `indexType` must be a valid `VkIndexType` value

## See Also

reflink:VK_KHR_acceleration_structure, `VkAccelerationStructureGeometryDataKHR`, `VkDeviceOrHostAddressConstKHR`, `VkDeviceSize`, [VkFormat](VkFormat.md), `VkIndexType`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureGeometryTrianglesDataKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryMotionTrianglesDataNV](VkAccelerationStructureGeometryMotionTrianglesDataNV.md), [VkAccelerationStructureTrianglesDisplacementMicromapNV](VkAccelerationStructureTrianglesDisplacementMicromapNV.md), [VkAccelerationStructureTrianglesOpacityMicromapEXT](VkAccelerationStructureTrianglesOpacityMicromapEXT.md), [VkAccelerationStructureTrianglesOpacityMicromapKHR](VkAccelerationStructureTrianglesOpacityMicromapKHR.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).

---
title: "VkAccelerationStructureBuildRangeInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureBuildRangeInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureBuildRangeInfoKHR - Structure specifying build offsets and counts for acceleration structure builds

## C Specification

`VkAccelerationStructureBuildRangeInfoKHR` is defined as:

```c
typedef struct VkAccelerationStructureBuildRangeInfoKHR {
    uint32_t    primitiveCount;
    uint32_t    primitiveOffset;
    uint32_t    firstVertex;
    uint32_t    transformOffset;
} VkAccelerationStructureBuildRangeInfoKHR;
```

## Members

  * `primitiveCount` defines the number of primitives for a
    corresponding acceleration structure geometry.
  * `primitiveOffset` defines an offset in bytes into the memory where
    primitive data is defined.
  * `firstVertex` is the index of the first vertex to build from for
    triangle geometry.
  * `transformOffset` defines an offset in bytes into the memory where a
    transform matrix is defined.

## Description

The primitive count and primitive offset are interpreted differently
depending on the `VkGeometryTypeKHR` used:

  * For geometries of type `VK_GEOMETRY_TYPE_TRIANGLES_KHR`,
    `primitiveCount` is the number of triangles to be built, where each
    triangle is treated as 3 vertices.
    * If the geometry uses indices, $`primitiveCount` {times} 3$
     indices are consumed from
     [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`indexData`,
     starting at an offset of `primitiveOffset`.
     The value of `firstVertex` is added to the index values before
     fetching vertices.
    * If the geometry does not use indices, $`primitiveCount` {times}
     3$ vertices are consumed from
     [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexData`,
     starting at an offset of $`primitiveOffset` {plus}
     [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexStride`
     {times} `firstVertex`$.
    * If
     [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`transformData`
     is not `NULL`, a single `VkTransformMatrixKHR` structure is
     consumed from
     [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`transformData`,
     at an offset of `transformOffset`.
     This matrix describes a transformation from the space in which the
     vertices for all triangles in this geometry are described to the space
     in which the acceleration structure is defined.
  * For geometries of type `VK_GEOMETRY_TYPE_AABBS_KHR`,
    `primitiveCount` is the number of axis-aligned bounding boxes.
    `primitiveCount` [VkAabbPositionsKHR](VkAabbPositionsKHR.md) structures are consumed
    from [VkAccelerationStructureGeometryAabbsDataKHR](VkAccelerationStructureGeometryAabbsDataKHR.md)::`data`,
    starting at an offset of `primitiveOffset`.
  * For geometries of type `VK_GEOMETRY_TYPE_SPHERES_NV`,
    `primitiveCount` is the number of spheres to be built, where each
    sphere is treated as 1 vertex.
    * If the geometry uses indices, `primitiveCount` indices are consumed
     from
     [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`indexData`,
     starting at an offset of `primitiveOffset`.
     The value of `firstVertex` is added to the index values before
     fetching vertices and radii.
    * If the geometry does not use indices, `primitiveCount` vertices and
     radii are consumed from
     [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`vertexData`,
     starting at an offset of $`primitiveOffset` {plus}
     [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`vertexStride`
     {times} `firstVertex`$ and
     [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`radiusData`,
     starting at an offset of $`primitiveOffset` {plus}
     [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md)::`radiusStride`
     {times} `firstVertex`$ respectively.
  * For geometries of type `VK_GEOMETRY_TYPE_LINEAR_SWEPT_SPHERES_NV`,
    `primitiveCount` is the number of LSS primitives to be built, where
    each LSS primitive is treated as 2 vertices.
    * If the geometry uses indices, $`primitiveCount` {times} 2$
     indices are consumed from
     [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`indexData`,
     starting at an offset of `primitiveOffset`.
     The value of `firstVertex` is added to the index values before
     fetching vertices and radii.
    * If the geometry does not use indices, $`primitiveCount` {times}
     2$ vertices and radii are consumed from
     [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`vertexData`,
     starting at an offset of $`primitiveOffset` {plus}
     [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`vertexStride`
     {times} `firstVertex`$ and
     [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`radiusData`,
     starting at an offset of $`primitiveOffset` {plus}
     [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md)::`radiusStride`
     {times} `firstVertex`$ respectively.
  * For geometries of type `VK_GEOMETRY_TYPE_INSTANCES_KHR`,
    `primitiveCount` is the number of acceleration structures.
    `primitiveCount` [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md)
    or [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md)
    structures are consumed from
    [VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md)::`data`,
    starting at an offset of `primitiveOffset`.

### Valid Usage
  * 
    The number of vertices consumed from
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexData`
    must be less than or equal to
    $[VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`maxVertex`
    + 1$
  * 
    For geometries of type `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the
    geometry uses indices, the offset `primitiveOffset` from
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`indexData`
    must be a multiple of the element size of
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`indexType`
  * 
    For geometries of type `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the
    geometry does not use indices, the offset `primitiveOffset` from
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexData`
    must be a multiple of:
    * the [size of the format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats) specified in
     [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexFormat`,
     if that format is a [packed format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-packed)
    * the [component size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats) of the
     [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`vertexFormat`,
     if that format is not a [packed format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-packed)
  * 
    For geometries of type `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the
    geometry uses indices, then
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`maxVertex`
    must be greater than or equal to `firstVertex` plus the maximum
    index value found in the
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`indexData`
    in the range $[`primitiveOffset`, `primitiveOffset` +
    `primitiveCount` x 3]$
  * 
    For geometries of type `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, if the
    geometry does not use indices, then
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`maxVertex`
    must be greater than or equal to $firstVertex + primitiveCount x 3 -
    1$
  * 
    For geometries of type `VK_GEOMETRY_TYPE_TRIANGLES_KHR`, the offset
    `transformOffset` from
    [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)::`transformData`
    must be a multiple of 16
  * 
    For geometries of type `VK_GEOMETRY_TYPE_AABBS_KHR`, the offset
    `primitiveOffset` from
    [VkAccelerationStructureGeometryAabbsDataKHR](VkAccelerationStructureGeometryAabbsDataKHR.md)::`data` must be a
    multiple of 8
  * 
    For geometries of type `VK_GEOMETRY_TYPE_INSTANCES_KHR`, the offset
    `primitiveOffset` from
    [VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md)::`data` must
    be a multiple of 16

## See Also

reflink:VK_KHR_acceleration_structure, [vkBuildAccelerationStructuresKHR](vkBuildAccelerationStructuresKHR.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureBuildRangeInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAabbPositionsKHR](VkAabbPositionsKHR.md), [VkAccelerationStructureGeometryAabbsDataKHR](VkAccelerationStructureGeometryAabbsDataKHR.md), [VkAccelerationStructureGeometryInstancesDataKHR](VkAccelerationStructureGeometryInstancesDataKHR.md), [VkAccelerationStructureGeometryLinearSweptSpheresDataNV](VkAccelerationStructureGeometryLinearSweptSpheresDataNV.md), [VkAccelerationStructureGeometrySpheresDataNV](VkAccelerationStructureGeometrySpheresDataNV.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkAccelerationStructureInstanceKHR](VkAccelerationStructureInstanceKHR.md), [VkAccelerationStructureMotionInstanceNV](VkAccelerationStructureMotionInstanceNV.md), [vkBuildAccelerationStructuresKHR](vkBuildAccelerationStructuresKHR.md), [vkCmdBuildAccelerationStructuresKHR](vkCmdBuildAccelerationStructuresKHR.md).

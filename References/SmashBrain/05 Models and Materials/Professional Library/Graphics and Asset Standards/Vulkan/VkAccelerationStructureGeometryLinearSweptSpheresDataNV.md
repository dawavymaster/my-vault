---
title: "VkAccelerationStructureGeometryLinearSweptSpheresDataNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureGeometryLinearSweptSpheresDataNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureGeometryLinearSweptSpheresDataNV - Structure specifying a LSS geometry in a bottom-level acceleration structure

## C Specification

If `VkAccelerationStructureGeometryLinearSweptSpheresDataNV` is included
in the `pNext` chain of a [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md)
structure, then that structure defines the linear swept sphere's (LSS)
geometry data.

The `VkAccelerationStructureGeometryLinearSweptSpheresDataNV` structure
is defined as:

```c
typedef struct VkAccelerationStructureGeometryLinearSweptSpheresDataNV {
    VkStructureType                          sType;
    const void*                              pNext;
    VkFormat                                 vertexFormat;
    VkDeviceOrHostAddressConstKHR            vertexData;
    VkDeviceSize                             vertexStride;
    VkFormat                                 radiusFormat;
    VkDeviceOrHostAddressConstKHR            radiusData;
    VkDeviceSize                             radiusStride;
    VkIndexType                              indexType;
    VkDeviceOrHostAddressConstKHR            indexData;
    VkDeviceSize                             indexStride;
    VkRayTracingLssIndexingModeNV            indexingMode;
    VkRayTracingLssPrimitiveEndCapsModeNV    endCapsMode;
} VkAccelerationStructureGeometryLinearSweptSpheresDataNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vertexFormat` is the [VkFormat](VkFormat.md) of each LSS vertex element.
  * `vertexData` is a device or host address of memory containing vertex
    data for this geometry.
  * `vertexStride` is the stride in bytes between each vertex element.
  * `radiusFormat` is the [VkFormat](VkFormat.md) of each LSS radius.
  * `radiusData` is a device or host address of memory containing LSS
    radius data value.
  * `radiusStride` is the stride in bytes between each radius value.
  * `indexType` is the `VkIndexType` of each index element.
  * `indexData` is a device or host address of memory containing index
    data for vertex and radius buffers for this geometry.
    When `indexType` is `VK_INDEX_TYPE_NONE_KHR` it must be `NULL`.
  * `indexStride` is the stride in bytes between each index element.
  * `indexingMode` is a `VkRayTracingLssIndexingModeNV` value
    specifying the mode of indexing.
  * `endCapsMode` is a `VkRayTracingLssPrimitiveEndCapsModeNV` value
    specifying the endcaps mode for LSS primitives.

## Description

If an index buffer is not specified in `indexData`, LSS primitives are
rendered individually using subsequent pairs of vertices similar to
`VK_PRIMITIVE_TOPOLOGY_LINE_LIST`.

### Valid Usage
  * 
    The [linearSweptSpheres](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-linearSweptSpheres) feature must be
    enabled
  * 
    `vertexStride` must be a multiple of:
    * the [size of the format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats) specified in `vertexFormat` if
     that format is a [packed format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-packed)
    * the [component size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats) specified in `vertexFormat` if that
     format is not a [packed format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-packed)
  * 
    `vertexStride` and `radiusStride` must be less than or equal to
    $2^32^-1$
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-view-format-features) of
    `vertexFormat` must contain
    `VK_FORMAT_FEATURE_ACCELERATION_STRUCTURE_VERTEX_BUFFER_BIT_KHR`
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-buffer-view-format-features) of
    `radiusFormat` must contain
    `VK_FORMAT_FEATURE_2_ACCELERATION_STRUCTURE_RADIUS_BUFFER_BIT_NV`
  * 
    All values referenced in `radiusData` must be greater than or equal
    to `0`
  * 
    If `indexingMode` is
    `VK_RAY_TRACING_LSS_INDEXING_MODE_SUCCESSIVE_NV`, `indexData`
    must not be `NULL`
  * 
    `indexType` must be `VK_INDEX_TYPE_UINT16`,
    `VK_INDEX_TYPE_UINT32`, or `VK_INDEX_TYPE_NONE_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_GEOMETRY_LINEAR_SWEPT_SPHERES_DATA_NV`
*  `vertexFormat` must be a valid [VkFormat](VkFormat.md) value
*  `vertexData` must be a valid `VkDeviceOrHostAddressConstKHR` union
*  `radiusFormat` must be a valid [VkFormat](VkFormat.md) value
*  `radiusData` must be a valid `VkDeviceOrHostAddressConstKHR` union
*  `indexType` must be a valid `VkIndexType` value
*  `indexData` must be a valid `VkDeviceOrHostAddressConstKHR` union
*  `indexingMode` must be a valid `VkRayTracingLssIndexingModeNV` value
*  `endCapsMode` must be a valid `VkRayTracingLssPrimitiveEndCapsModeNV` value

### Structure Chaining
Extends the structure::
  * [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md)

## See Also

reflink:VK_NV_ray_tracing_linear_swept_spheres, `VkDeviceOrHostAddressConstKHR`, `VkDeviceSize`, [VkFormat](VkFormat.md), `VkIndexType`, `VkRayTracingLssIndexingModeNV`, `VkRayTracingLssPrimitiveEndCapsModeNV`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureGeometryLinearSweptSpheresDataNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).

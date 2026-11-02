---
title: "VkAccelerationStructureGeometrySpheresDataNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureGeometrySpheresDataNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureGeometrySpheresDataNV - Structure specifying a sphere geometry in a bottom-level acceleration structure

## C Specification

If `VkAccelerationStructureGeometrySpheresDataNV` is included in the
`pNext` chain of a [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure,
then that structure defines the sphere's geometry data.

The `VkAccelerationStructureGeometrySpheresDataNV` structure is defined
as:

```c
typedef struct VkAccelerationStructureGeometrySpheresDataNV {
    VkStructureType                  sType;
    const void*                      pNext;
    VkFormat                         vertexFormat;
    VkDeviceOrHostAddressConstKHR    vertexData;
    VkDeviceSize                     vertexStride;
    VkFormat                         radiusFormat;
    VkDeviceOrHostAddressConstKHR    radiusData;
    VkDeviceSize                     radiusStride;
    VkIndexType                      indexType;
    VkDeviceOrHostAddressConstKHR    indexData;
    VkDeviceSize                     indexStride;
} VkAccelerationStructureGeometrySpheresDataNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vertexFormat` is the [VkFormat](VkFormat.md) of each sphere's vertex
    element.
  * `vertexData` is a device or host address of memory containing vertex
    data in form of pairs of centers of spheres that define all sphere
    geometry.
  * `vertexStride` is the stride in bytes between each vertex element.
  * `radiusFormat` is the [VkFormat](VkFormat.md) of each sphere's radius.
  * `radiusData` is a device or host address of memory containing
    sphere's radius data value.
  * `radiusStride` is the stride in bytes between each radius value.
  * `indexType` is the `VkIndexType` of each index element.
  * `indexData` is a device or host address of memory containing index
    data for vertex and radius buffers for this geometry.
    When `indexType` is `VK_INDEX_TYPE_NONE_KHR` it must be `NULL`.
  * `indexStride` is the stride in bytes between each index element.

## Description

### Valid Usage
  * 
    The [spheres](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-spheres) feature must be enabled
  * 
    `vertexStride` must be a multiple of:
    * the [size of the format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats) specified in `vertexFormat` if
     that format is a [packed format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-packed)
    * the smallest [component size](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats) specified in
     `vertexFormat` if that format is not a [packed
     format](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-packed)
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
    `indexType` must be `VK_INDEX_TYPE_UINT16`,
    `VK_INDEX_TYPE_UINT32`, or `VK_INDEX_TYPE_NONE_KHR`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_GEOMETRY_SPHERES_DATA_NV`
*  `vertexFormat` must be a valid [VkFormat](VkFormat.md) value
*  `vertexData` must be a valid `VkDeviceOrHostAddressConstKHR` union
*  `radiusFormat` must be a valid [VkFormat](VkFormat.md) value
*  `radiusData` must be a valid `VkDeviceOrHostAddressConstKHR` union
*  `indexType` must be a valid `VkIndexType` value
*  `indexData` must be a valid `VkDeviceOrHostAddressConstKHR` union

### Structure Chaining
Extends the structure::
  * [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md)

## See Also

reflink:VK_NV_ray_tracing_linear_swept_spheres, `VkDeviceOrHostAddressConstKHR`, `VkDeviceSize`, [VkFormat](VkFormat.md), `VkIndexType`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureGeometrySpheresDataNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).

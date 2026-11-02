---
title: "VkAccelerationStructureTrianglesOpacityMicromapKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureTrianglesOpacityMicromapKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureTrianglesOpacityMicromapKHR - Structure specifying an opacity micromap in a bottom-level acceleration structure

## C Specification

The `VkAccelerationStructureTrianglesOpacityMicromapKHR` structure is
defined as:

```c
typedef struct VkAccelerationStructureTrianglesOpacityMicromapKHR {
    VkStructureType               sType;
    void*                         pNext;
    VkIndexType                   indexType;
    VkDeviceAddress               indexBuffer;
    VkDeviceSize                  indexStride;
    uint32_t                      baseTriangle;
    VkAccelerationStructureKHR    micromap;
} VkAccelerationStructureTrianglesOpacityMicromapKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `indexType` is the type of triangle indices used when indexing this
    micromap.
  * `indexBuffer` is the address containing the triangle indices.
  * `indexStride` is the byte stride between triangle indices.
  * `baseTriangle` is the base value added to the non-negative triangle
    indices.
  * `micromap` is the handle to the micromap object to include in this
    geometry.

## Description

If `VkAccelerationStructureTrianglesOpacityMicromapKHR` is included in
the `pNext` chain of a
[VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md) or
[VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md) structure, that
geometry will reference that micromap.

For each triangle in the geometry, the acceleration structure build fetches
an index from `indexBuffer` using `indexType` and `indexStride`
if present.
If `indexType` is `VK_INDEX_TYPE_NONE_KHR`, then the index used is
the index of the triangle in the geometry.

If that value is the unsigned cast of one of the values from
`VkOpacityMicromapSpecialIndexKHR` then that triangle behaves as
described for that special value in [Ray Opacity
Micromap](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-opacity-micromap).

Otherwise that triangle uses the opacity micromap information from
`micromap` at that index plus `baseTriangle`.

### Valid Usage
  * 
    `indexType` must be
    `VK_INDEX_TYPE_UINT8`,
    `VK_INDEX_TYPE_UINT16`, `VK_INDEX_TYPE_UINT32`, or
    `VK_INDEX_TYPE_NONE_KHR`
  * 
    If `indexType` is `VK_INDEX_TYPE_NONE_KHR`, `indexBuffer`
    must be 0
  * 
    If `indexType` is not `VK_INDEX_TYPE_NONE_KHR`,
    `indexBuffer` must be a valid `VkDeviceAddress`
  * 
    If `indexType` is not `VK_INDEX_TYPE_NONE_KHR`,
    `indexStride` must be a multiple of the size in bytes of
    `indexType`
  * 
    If `indexType` is not `VK_INDEX_TYPE_NONE_KHR`,
    `indexStride` must be less than or equal to $2^32^-1$
  * 
    If `indexType` is `VK_INDEX_TYPE_NONE_KHR`, for each triangle
    index in the geometry, index plus `baseTriangle` must be less than
    _numTriangles_, where _numTriangles_ is given by the sum of all
    `count` parameters in the `pUsageCounts` or `ppUsageCounts`
    provided to the micromap's build command
  * 
    If `indexType` is `VK_INDEX_TYPE_NONE_KHR`, `micromap` must
    not be dlink:VK_NULL_HANDLE

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_TRIANGLES_OPACITY_MICROMAP_KHR`
*  `indexType` must be a valid `VkIndexType` value
*  If `micromap` is not dlink:VK_NULL_HANDLE, `micromap` must be a valid `VkAccelerationStructureKHR` handle

### Structure Chaining
Extends the structures::
  * [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
  * [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)

## See Also

reflink:VK_KHR_opacity_micromap, `VkAccelerationStructureKHR`, `VkDeviceAddress`, `VkDeviceSize`, `VkIndexType`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureTrianglesOpacityMicromapKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkStructureType](VkStructureType.md).

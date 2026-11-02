---
title: "VkAccelerationStructureTrianglesOpacityMicromapEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureTrianglesOpacityMicromapEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureTrianglesOpacityMicromapEXT - Structure specifying an opacity micromap in a bottom-level acceleration structure

## C Specification

The `VkAccelerationStructureTrianglesOpacityMicromapEXT` structure is
defined as:

```c
typedef struct VkAccelerationStructureTrianglesOpacityMicromapEXT {
    VkStructureType                     sType;
    void*                               pNext;
    VkIndexType                         indexType;
    VkDeviceOrHostAddressConstKHR       indexBuffer;
    VkDeviceSize                        indexStride;
    uint32_t                            baseTriangle;
    uint32_t                            usageCountsCount;
    const VkMicromapUsageEXT*           pUsageCounts;
    const VkMicromapUsageEXT* const*    ppUsageCounts;
    VkMicromapEXT                       micromap;
} VkAccelerationStructureTrianglesOpacityMicromapEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `indexType` is the type of triangle indices used when indexing this
    micromap.
  * `indexBuffer` is a device or host address of memory containing the
    triangle indices.
    When `indexType` is `VK_INDEX_TYPE_NONE_KHR` it must be `NULL`.
  * `indexStride` is the byte stride between triangle indices.
  * `baseTriangle` is the base value added to the non-negative triangle
    indices.
  * `usageCountsCount` specifies the number of usage counts structures
    that will be used to determine the size of this micromap.
  * `pUsageCounts` is a pointer to an array of `VkMicromapUsageEXT`
    structures.
  * `ppUsageCounts` is a pointer to an array of pointers to
    `VkMicromapUsageEXT` structures.
  * `micromap` is the handle to the micromap object to include in this
    geometry.

## Description

If `VkAccelerationStructureTrianglesOpacityMicromapEXT` is included in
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
`VkOpacityMicromapSpecialIndexEXT` then that triangle behaves as
described for that special value in [Ray Opacity
Micromap](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-opacity-micromap).

Otherwise that triangle uses the opacity micromap information from micromap
at that index plus `baseTriangle`.

Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
pointer, the other must be `NULL`.
The elements of the non-`NULL` array describe the total count used to build
this geometry.
For a given `format` and `subdivisionLevel` the number of triangles
in this geometry matching those values after indirection and special index
handling must be equal to the sum of matching `count` provided.

If `micromap` is dlink:VK_NULL_HANDLE, then every value read from
`indexBuffer` must be one of the values in
`VkOpacityMicromapSpecialIndexEXT`.

### Valid Usage
  * 
    Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
    pointer, the other must be `NULL`
  * 
    `indexType` must be `VK_INDEX_TYPE_UINT16`,
    `VK_INDEX_TYPE_UINT32`, or `VK_INDEX_TYPE_NONE_KHR`
  * 
    If `indexType` is not `VK_INDEX_TYPE_NONE_KHR`, then
    `indexStride` must be a multiple of the size in bytes of
    `indexType`
  * 
    If `indexType` is not `VK_INDEX_TYPE_NONE_KHR`, then
    `indexStride` must be less than or equal to $2^32^-1$
  * 
    If `micromap` is not dlink:VK_NULL_HANDLE, the `type` used to
    construct `micromap` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`,
    the `format` member of each element of `pUsageCounts` or
    `ppUsageCounts` must be a valid value from
    `VkOpacityMicromapFormatEXT`
  * 
    If `micromap` is not dlink:VK_NULL_HANDLE, the `type` used to
    build `micromap` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for
    each member of `pUsageCounts` or `ppUsageCounts` with
    `format` equal to `VK_OPACITY_MICROMAP_FORMAT_2_STATE_EXT`,
    `subdivisionLevel` must be less than or equal to
    [`VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity2StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity2StateSubdivisionLevelEXT)
  * 
    If `micromap` is not dlink:VK_NULL_HANDLE, the `type` used to
    build `micromap` is `VK_MICROMAP_TYPE_OPACITY_MICROMAP_EXT`, for
    each member of `pUsageCounts` or `ppUsageCounts` with
    `format` equal to `VK_OPACITY_MICROMAP_FORMAT_4_STATE_EXT`,
    `subdivisionLevel` must be less than or equal to
    [`VkPhysicalDeviceOpacityMicromapPropertiesEXT`::`maxOpacity4StateSubdivisionLevel`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxOpacity4StateSubdivisionLevelEXT)
  * 
    If `micromap` is not dlink:VK_NULL_HANDLE, the `type` used to
    construct `micromap` is
    `VK_MICROMAP_TYPE_DISPLACEMENT_MICROMAP_NV`, the `format` member
    of each element of `pUsageCounts` or `ppUsageCounts` must be a
    valid value from `VkDisplacementMicromapFormatNV`
  * 
    If `micromap` is not dlink:VK_NULL_HANDLE, the `type` used to
    construct `micromap` is
    `VK_MICROMAP_TYPE_DISPLACEMENT_MICROMAP_NV`, for each member of
    `pUsageCounts` or `ppUsageCounts` `subdivisionLevel` must
    be less than or equal to
    `VkPhysicalDeviceDisplacementMicromapPropertiesNV`::`maxDisplacementMicromapSubdivisionLevel`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_TRIANGLES_OPACITY_MICROMAP_EXT`
*  `indexType` must be a valid `VkIndexType` value
*  If `usageCountsCount` is not `0`, and `pUsageCounts` is not `NULL`, `pUsageCounts` must be a valid pointer to an array of `usageCountsCount` `VkMicromapUsageEXT` structures
*  If `usageCountsCount` is not `0`, and `ppUsageCounts` is not `NULL`, `ppUsageCounts` must be a valid pointer to an array of `usageCountsCount` valid pointers to `VkMicromapUsageEXT` structures
*  If `micromap` is not dlink:VK_NULL_HANDLE, `micromap` must be a valid `VkMicromapEXT` handle

### Structure Chaining
Extends the structures::
  * [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md)
  * [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)

## See Also

reflink:VK_EXT_opacity_micromap, `VkDeviceOrHostAddressConstKHR`, `VkDeviceSize`, `VkIndexType`, `VkMicromapEXT`, `VkMicromapUsageEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureTrianglesOpacityMicromapEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX](VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkStructureType](VkStructureType.md).

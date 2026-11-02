---
title: "VkAccelerationStructureTrianglesDisplacementMicromapNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureTrianglesDisplacementMicromapNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureTrianglesDisplacementMicromapNV - Structure specifying a displacement micromap in a bottom-level acceleration structure

## C Specification

The `VkAccelerationStructureTrianglesDisplacementMicromapNV` structure
is defined as:

```c
typedef struct VkAccelerationStructureTrianglesDisplacementMicromapNV {
    VkStructureType                     sType;
    void*                               pNext;
    VkFormat                            displacementBiasAndScaleFormat;
    VkFormat                            displacementVectorFormat;
    VkDeviceOrHostAddressConstKHR       displacementBiasAndScaleBuffer;
    VkDeviceSize                        displacementBiasAndScaleStride;
    VkDeviceOrHostAddressConstKHR       displacementVectorBuffer;
    VkDeviceSize                        displacementVectorStride;
    VkDeviceOrHostAddressConstKHR       displacedMicromapPrimitiveFlags;
    VkDeviceSize                        displacedMicromapPrimitiveFlagsStride;
    VkIndexType                         indexType;
    VkDeviceOrHostAddressConstKHR       indexBuffer;
    VkDeviceSize                        indexStride;
    uint32_t                            baseTriangle;
    uint32_t                            usageCountsCount;
    const VkMicromapUsageEXT*           pUsageCounts;
    const VkMicromapUsageEXT* const*    ppUsageCounts;
    VkMicromapEXT                       micromap;
} VkAccelerationStructureTrianglesDisplacementMicromapNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `displacementBiasAndScaleFormat` is the format of displacement bias
    and scale used in this displacement micromap reference.
  * `displacementVectorFormat` is the format of displacement vector used
    in this displacement micromap reference.
  * `displacementBiasAndScaleBuffer` is the address containing the bias
    and scale.
  * `displacementBiasAndScaleStride` is the byte stride between bias and
    scale values.
  * `displacementVectorBuffer` is the address containing the
    displacement vector values.
  * `displacementVectorStride` is the byte stride between displacement
    vector values.
  * `displacedMicromapPrimitiveFlags` is the address containing the
    primitive flags.
  * `displacedMicromapPrimitiveFlagsStride` is the byte stride between
    primitive flag values.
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

If `VkAccelerationStructureTrianglesDisplacementMicromapNV` is included
in the `pNext` chain of a
[VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md) structure, that
geometry will reference that micromap.

For each triangle in the geometry, the acceleration structure build fetches
an index from `indexBuffer` using `indexType` and `indexStride`.
That triangle uses the displacement micromap information from `micromap`
at that index plus `baseTriangle`.

Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
pointer, the other must be `NULL`.
The elements of the non-`NULL` array describe the total count used to build
this geometry.
For a given `format` and `subdivisionLevel` the number of triangles
in this geometry matching those values after indirection must be equal to
the sum of matching `count` provided.

### Valid Usage
  * 
    `displacementBiasAndScaleFormat` must not be
    `VK_FORMAT_UNDEFINED`
  * 
    `displacementVectorFormat` must not be `VK_FORMAT_UNDEFINED`
  * 
    Only one of `pUsageCounts` or `ppUsageCounts` can be a valid
    pointer, the other must be `NULL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_TRIANGLES_DISPLACEMENT_MICROMAP_NV`
*  `displacementBiasAndScaleFormat` must be a valid [VkFormat](VkFormat.md) value
*  `displacementVectorFormat` must be a valid [VkFormat](VkFormat.md) value
*  `indexType` must be a valid `VkIndexType` value
*  If `usageCountsCount` is not `0`, and `pUsageCounts` is not `NULL`, `pUsageCounts` must be a valid pointer to an array of `usageCountsCount` `VkMicromapUsageEXT` structures
*  If `usageCountsCount` is not `0`, and `ppUsageCounts` is not `NULL`, `ppUsageCounts` must be a valid pointer to an array of `usageCountsCount` valid pointers to `VkMicromapUsageEXT` structures
*  If `micromap` is not dlink:VK_NULL_HANDLE, `micromap` must be a valid `VkMicromapEXT` handle

### Structure Chaining
Extends the structure::
  * [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md)

## See Also

reflink:VK_NV_displacement_micromap, `VkDeviceOrHostAddressConstKHR`, `VkDeviceSize`, [VkFormat](VkFormat.md), `VkIndexType`, `VkMicromapEXT`, `VkMicromapUsageEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureTrianglesDisplacementMicromapNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryTrianglesDataKHR](VkAccelerationStructureGeometryTrianglesDataKHR.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).

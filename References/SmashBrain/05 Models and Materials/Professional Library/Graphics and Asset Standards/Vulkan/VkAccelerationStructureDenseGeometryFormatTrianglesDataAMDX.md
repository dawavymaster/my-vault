---
title: "VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc"
license: "CC-BY-4.0"
---

# VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/accelstructures.adoc). Copyright 2020-2026 The Khronos Group Inc. Copyright (c) 2019-2025 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX - Structure specifying acceleration structure DGF compressed triangle data

## C Specification

If a `VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX`
structure is included in the `pNext` chain of a
[VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md) structure whose `geometryType`
member is `VK_GEOMETRY_TYPE_DENSE_GEOMETRY_FORMAT_TRIANGLES_AMDX`, then
that structure defines triangle geometry using compressed data.

The `VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX`
structure is defined as:

```c
typedef struct VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX {
    VkStructureType                   sType;
    const void*                       pNext;
    VkDeviceOrHostAddressConstKHR     compressedData;
    VkDeviceSize                      dataSize;
    uint32_t                          numTriangles;
    uint32_t                          numVertices;
    uint32_t                          maxPrimitiveIndex;
    uint32_t                          maxGeometryIndex;
    VkCompressedTriangleFormatAMDX    format;
} VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `compressedData` specifies the base address of the compressed data.
  * `dataSize` specifies the size of the compressed data.
  * `numTriangles` specifies the total number of triangles encoded in
    the compressed data.
  * `numVertices` specifies the number of vertices in the compressed
    data.
  * `maxPrimitiveIndex` specifies the maximum primitive index encoded in
    the compressed data.
  * `maxGeometryIndex` specifies the maximum geometry index encoded in
    the compressed data.
  * `format` specifies the `VkCompressedTriangleFormatAMDX` format
    of the compressed data.

## Description

If `format` is `VK_COMPRESSED_TRIANGLE_FORMAT_DGF1_AMDX`,
`numVertices` specifies the sum of vertex counts across all blocks.

### Valid Usage
  * 
    The buffer from which `compressedData`.deviceAddress is queried
    must have been created with the
    `VK_BUFFER_USAGE_2_COMPRESSED_DATA_DGF1_BIT_AMDX` usage flag set
  * 
    The [`VkPhysicalDeviceDenseGeometryFormatFeaturesAMDX`::`denseGeometryFormat`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-denseGeometryFormat)
    feature must be enabled
  * 
    If `format` is VK_COMPRESSED_TRIANGLE_FORMAT_DGF1_AMDX, then
    `compressedData` must be aligned to
    `VK_COMPRESSED_TRIANGLE_FORMAT_DGF1_BYTE_ALIGNMENT_AMDX` (128) bytes
  * 
    If `format` is VK_COMPRESSED_TRIANGLE_FORMAT_DGF1_AMDX, then
    `dataSize` must be a multiple of
    `VK_COMPRESSED_TRIANGLE_FORMAT_DGF1_BYTE_STRIDE_AMDX` (128) bytes

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_ACCELERATION_STRUCTURE_DENSE_GEOMETRY_FORMAT_TRIANGLES_DATA_AMDX`
*  `compressedData` must be a valid `VkDeviceOrHostAddressConstKHR` union
*  `format` must be a valid `VkCompressedTriangleFormatAMDX` value

### Structure Chaining
Extends the structure::
  * [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md)

## See Also

reflink:VK_AMDX_dense_geometry_format, `VkCompressedTriangleFormatAMDX`, `VkDeviceOrHostAddressConstKHR`, `VkDeviceSize`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkAccelerationStructureDenseGeometryFormatTrianglesDataAMDX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureGeometryKHR](VkAccelerationStructureGeometryKHR.md), [VkStructureType](VkStructureType.md).

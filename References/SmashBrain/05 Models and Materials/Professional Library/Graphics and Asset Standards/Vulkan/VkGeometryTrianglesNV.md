---
title: "VkGeometryTrianglesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkGeometryTrianglesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGeometryTrianglesNV - Structure specifying a triangle geometry in a bottom-level acceleration structure

## C Specification

The `VkGeometryTrianglesNV` structure specifies triangle geometry in a
bottom-level acceleration structure and is defined as:

```c
typedef struct VkGeometryTrianglesNV {
    VkStructureType    sType;
    const void*        pNext;
    VkBuffer           vertexData;
    VkDeviceSize       vertexOffset;
    uint32_t           vertexCount;
    VkDeviceSize       vertexStride;
    VkFormat           vertexFormat;
    VkBuffer           indexData;
    VkDeviceSize       indexOffset;
    uint32_t           indexCount;
    VkIndexType        indexType;
    VkBuffer           transformData;
    VkDeviceSize       transformOffset;
} VkGeometryTrianglesNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `vertexData` is the buffer containing vertex data for this geometry.
  * `vertexOffset` is the offset in bytes within `vertexData`
    containing vertex data for this geometry.
  * `vertexCount` is the number of valid vertices.
  * `vertexStride` is the stride in bytes between each vertex.
  * `vertexFormat` is a [VkFormat](VkFormat.md) describing the format of each
    vertex element.
  * `indexData` is the buffer containing index data for this geometry.
  * `indexOffset` is the offset in bytes within `indexData`
    containing index data for this geometry.
  * `indexCount` is the number of indices to include in this geometry.
  * `indexType` is a `VkIndexType` describing the format of each
    index.
  * `transformData` is an optional buffer containing a
    `VkTransformMatrixNV` structure defining a transformation to be
    applied to this geometry.
  * `transformOffset` is the offset in bytes in `transformData` of
    the transform information described above.

## Description

If `indexType` is `VK_INDEX_TYPE_NONE_NV`, then this structure
describes a set of triangles determined by `vertexCount`.
Otherwise, this structure describes a set of indexed triangles determined by
`indexCount`.

### Valid Usage
  * 
    `vertexOffset` must be less than the size of `vertexData`
  * 
    `vertexOffset` must be a multiple of the component size of
    `vertexFormat`
  * 
    `vertexFormat` must be one of `VK_FORMAT_R32G32B32_SFLOAT`,
    `VK_FORMAT_R32G32_SFLOAT`, `VK_FORMAT_R16G16B16_SFLOAT`,
    `VK_FORMAT_R16G16_SFLOAT`, `VK_FORMAT_R16G16_SNORM`, or
    `VK_FORMAT_R16G16B16_SNORM`
  * 
    `vertexStride` must be less than or equal to $2^32^-1$
  * 
    `indexOffset` must be less than the size of `indexData`
  * 
    `indexOffset` must be a multiple of the element size of
    `indexType`
  * 
    `indexType` must be `VK_INDEX_TYPE_UINT16`,
    `VK_INDEX_TYPE_UINT32`, or `VK_INDEX_TYPE_NONE_NV`
  * 
    `indexData` must be dlink:VK_NULL_HANDLE if `indexType` is
    `VK_INDEX_TYPE_NONE_NV`
  * 
    `indexData` must be a valid `VkBuffer` handle if
    `indexType` is not `VK_INDEX_TYPE_NONE_NV`
  * 
    `indexCount` must be `0` if `indexType` is
    `VK_INDEX_TYPE_NONE_NV`
  * 
    `transformOffset` must be less than the size of `transformData`
  * 
    `transformOffset` must be a multiple of `16`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GEOMETRY_TRIANGLES_NV`
*  `pNext` must be `NULL`
*  If `vertexData` is not dlink:VK_NULL_HANDLE, `vertexData` must be a valid `VkBuffer` handle
*  `vertexFormat` must be a valid [VkFormat](VkFormat.md) value
*  If `indexData` is not dlink:VK_NULL_HANDLE, `indexData` must be a valid `VkBuffer` handle
*  `indexType` must be a valid `VkIndexType` value
*  If `transformData` is not dlink:VK_NULL_HANDLE, `transformData` must be a valid `VkBuffer` handle
*  Each of `indexData`, `transformData`, and `vertexData` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_NV_ray_tracing, `VkBuffer`, `VkDeviceSize`, [VkFormat](VkFormat.md), `VkGeometryDataNV`, `VkIndexType`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGeometryTrianglesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFormat](VkFormat.md), [VkStructureType](VkStructureType.md).

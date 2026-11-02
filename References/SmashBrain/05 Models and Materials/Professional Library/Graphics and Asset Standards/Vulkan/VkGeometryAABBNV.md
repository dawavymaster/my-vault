---
title: "VkGeometryAABBNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkGeometryAABBNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGeometryAABBNV - Structure specifying axis-aligned bounding box geometry in a bottom-level acceleration structure

## C Specification

The `VkGeometryAABBNV` structure specifies axis-aligned bounding box
geometry in a bottom-level acceleration structure, and is defined as:

```c
typedef struct VkGeometryAABBNV {
    VkStructureType    sType;
    const void*        pNext;
    VkBuffer           aabbData;
    uint32_t           numAABBs;
    uint32_t           stride;
    VkDeviceSize       offset;
} VkGeometryAABBNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `aabbData` is the buffer containing axis-aligned bounding box data.
  * `numAABBs` is the number of AABBs in this geometry.
  * `stride` is the stride in bytes between AABBs in `aabbData`.
  * `offset` is the offset in bytes of the first AABB in `aabbData`.

## Description

The AABB data in memory is six 32-bit floats consisting of the minimum x, y,
and z values followed by the maximum x, y, and z values.

### Valid Usage
  * 
    `offset` must be less than the size of `aabbData`
  * 
    `offset` must be a multiple of `8`
  * 
    `stride` must be a multiple of `8`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GEOMETRY_AABB_NV`
*  `pNext` must be `NULL`
*  If `aabbData` is not dlink:VK_NULL_HANDLE, `aabbData` must be a valid `VkBuffer` handle

## See Also

reflink:VK_NV_ray_tracing, `VkBuffer`, `VkDeviceSize`, `VkGeometryDataNV`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGeometryAABBNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).

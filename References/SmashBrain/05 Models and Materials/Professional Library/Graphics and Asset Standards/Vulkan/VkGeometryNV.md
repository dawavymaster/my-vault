---
title: "VkGeometryNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkGeometryNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGeometryNV - Structure specifying a geometry in a bottom-level acceleration structure

## C Specification

The `VkGeometryNV` structure describes geometry in a bottom-level
acceleration structure and is defined as:

```c
typedef struct VkGeometryNV {
    VkStructureType       sType;
    const void*           pNext;
    VkGeometryTypeKHR     geometryType;
    VkGeometryDataNV      geometry;
    VkGeometryFlagsKHR    flags;
} VkGeometryNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `geometryType` specifies the `VkGeometryTypeKHR` which this
    geometry refers to.
  * `geometry` contains the geometry data as described in
    `VkGeometryDataNV`.
  * `flags` has `VkGeometryFlagBitsKHR` describing options for this
    geometry.

## Description

### Valid Usage
  * 
    `geometryType` must be `VK_GEOMETRY_TYPE_TRIANGLES_NV` or
    `VK_GEOMETRY_TYPE_AABBS_NV`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GEOMETRY_NV`
*  `pNext` must be `NULL`
*  `geometryType` must be a valid `VkGeometryTypeKHR` value
*  `geometry` must be a valid `VkGeometryDataNV` structure
*  If `flags` is not `0`, `flags` must be a valid combination of `VkGeometryFlagBitsKHR` values

## See Also

reflink:VK_NV_ray_tracing, [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md), `VkGeometryDataNV`, tlink:VkGeometryFlagsKHR, `VkGeometryTypeKHR`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGeometryNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAccelerationStructureInfoNV](VkAccelerationStructureInfoNV.md), [VkStructureType](VkStructureType.md).

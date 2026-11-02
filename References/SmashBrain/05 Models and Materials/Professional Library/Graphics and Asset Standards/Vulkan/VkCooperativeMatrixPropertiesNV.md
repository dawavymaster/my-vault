---
title: "VkCooperativeMatrixPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkCooperativeMatrixPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCooperativeMatrixPropertiesNV - Structure specifying cooperative matrix properties

## C Specification

The `VkCooperativeMatrixPropertiesNV` structure is defined as:

```c
typedef struct VkCooperativeMatrixPropertiesNV {
    VkStructureType      sType;
    void*                pNext;
    uint32_t             MSize;
    uint32_t             NSize;
    uint32_t             KSize;
    VkComponentTypeNV    AType;
    VkComponentTypeNV    BType;
    VkComponentTypeNV    CType;
    VkComponentTypeNV    DType;
    VkScopeNV            scope;
} VkCooperativeMatrixPropertiesNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `MSize` is the number of rows in matrices A, C, and D.
  * `KSize` is the number of columns in matrix A and rows in matrix B.
  * `NSize` is the number of columns in matrices B, C, D.
  * `AType` is the component type of matrix A, of type
    `VkComponentTypeNV`.
  * `BType` is the component type of matrix B, of type
    `VkComponentTypeNV`.
  * `CType` is the component type of matrix C, of type
    `VkComponentTypeNV`.
  * `DType` is the component type of matrix D, of type
    `VkComponentTypeNV`.
  * `scope` is the scope of all the matrix types, of type
    `VkScopeNV`.

## Description

If some types are preferred over other types (e.g. for performance), they
should appear earlier in the list enumerated by
[vkGetPhysicalDeviceCooperativeMatrixPropertiesNV](vkGetPhysicalDeviceCooperativeMatrixPropertiesNV.md).

At least one entry in the list must have power of two values for all of
`MSize`, `KSize`, and `NSize`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_PROPERTIES_NV`
*  `pNext` must be `NULL`

## See Also

reflink:VK_NV_cooperative_matrix, [VkComponentTypeKHR](VkComponentTypeKHR.md), `VkScopeKHR`, [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixPropertiesNV](vkGetPhysicalDeviceCooperativeMatrixPropertiesNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCooperativeMatrixPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixPropertiesNV](vkGetPhysicalDeviceCooperativeMatrixPropertiesNV.md).

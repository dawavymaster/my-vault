---
title: "VkCooperativeMatrixPropertiesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkCooperativeMatrixPropertiesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCooperativeMatrixPropertiesKHR - Structure specifying cooperative matrix properties

## C Specification

The `VkCooperativeMatrixPropertiesKHR` structure is defined as:

```c
typedef struct VkCooperativeMatrixPropertiesKHR {
    VkStructureType       sType;
    void*                 pNext;
    uint32_t              MSize;
    uint32_t              NSize;
    uint32_t              KSize;
    VkComponentTypeKHR    AType;
    VkComponentTypeKHR    BType;
    VkComponentTypeKHR    CType;
    VkComponentTypeKHR    ResultType;
    VkBool32              saturatingAccumulation;
    VkScopeKHR            scope;
} VkCooperativeMatrixPropertiesKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `MSize` is the number of rows in matrices `A`, `C`, and
    `Result`.
  * `KSize` is the number of columns in matrix `A` and rows in matrix
    `B`.
  * `NSize` is the number of columns in matrices `B`, `C`,
    `Result`.
  * `AType` is the component type of matrix `A`, of type
    [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `BType` is the component type of matrix `B`, of type
    [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `CType` is the component type of matrix `C`, of type
    [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `ResultType` is the component type of matrix `Result`, of type
    [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `saturatingAccumulation` indicates whether the
    `SaturatingAccumulation` operand to `OpCooperativeMatrixMulAddKHR`
    must be present or not.
    If it is `VK_TRUE`, the `SaturatingAccumulation` operand must be
    present.
    If it is `VK_FALSE`, the `SaturatingAccumulation` operand must
    not be present.
  * `scope` is the scope of all the matrix types, of type
    `VkScopeKHR`.

## Description

If some types are preferred over other types (e.g. for performance), they
should appear earlier in the list enumerated by
[vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR](vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR.md).

At least one entry in the list must have power of two values for all of
`MSize`, `KSize`, and `NSize`.

If the
[`cooperativeMatrixWorkgroupScope`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-cooperativeMatrixWorkgroupScope)
feature is not supported,
`scope` must be `VK_SCOPE_SUBGROUP_KHR`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_PROPERTIES_KHR`
*  `pNext` must be `NULL`

## See Also

reflink:VK_KHR_cooperative_matrix, `VkBool32`, [VkComponentTypeKHR](VkComponentTypeKHR.md), `VkScopeKHR`, [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR](vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCooperativeMatrixPropertiesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR](vkGetPhysicalDeviceCooperativeMatrixPropertiesKHR.md).

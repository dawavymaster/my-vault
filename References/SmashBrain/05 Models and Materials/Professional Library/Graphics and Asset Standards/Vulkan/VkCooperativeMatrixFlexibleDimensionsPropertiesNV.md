---
title: "VkCooperativeMatrixFlexibleDimensionsPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkCooperativeMatrixFlexibleDimensionsPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCooperativeMatrixFlexibleDimensionsPropertiesNV - Structure specifying cooperative matrix properties

## C Specification

The `VkCooperativeMatrixFlexibleDimensionsPropertiesNV` structure is
defined as:

```c
typedef struct VkCooperativeMatrixFlexibleDimensionsPropertiesNV {
    VkStructureType       sType;
    void*                 pNext;
    uint32_t              MGranularity;
    uint32_t              NGranularity;
    uint32_t              KGranularity;
    VkComponentTypeKHR    AType;
    VkComponentTypeKHR    BType;
    VkComponentTypeKHR    CType;
    VkComponentTypeKHR    ResultType;
    VkBool32              saturatingAccumulation;
    VkScopeKHR            scope;
    uint32_t              workgroupInvocations;
} VkCooperativeMatrixFlexibleDimensionsPropertiesNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `MGranularity` is the granularity of the number of rows in matrices
    `A`, `C`, and `Result`.
    The rows must be an integer multiple of this value.
  * `KGranularity` is the granularity of columns in matrix `A` and
    rows in matrix `B`.
    The columns/rows must be an integer multiple of this value.
  * `NGranularity` is the granularity of columns in matrices `B`,
    `C`, `Result`.
    The columns must be an integer multiple of this value.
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
  * `workgroupInvocations` is the number of invocations in the local
    workgroup when this combination of values is supported.

## Description

Rather than explicitly enumerating a list of supported sizes,
`VkCooperativeMatrixFlexibleDimensionsPropertiesNV` advertises size
granularities, where the matrix must be a multiple of the advertised size.
The M and K granularities apply to rows and columns of matrices with
`Use` of `MatrixA`, K, and N apply to rows and columns of matrices
with `Use` of `MatrixB`, M, and N apply to rows and columns of
matrices with `Use` of `MatrixAccumulator`.

For a given type combination, if multiple workgroup sizes are supported
there may be multiple
`VkCooperativeMatrixFlexibleDimensionsPropertiesNV` structures with
different granularities.

All granularity values must be powers of two.

**NOTE**
Different A/B types may require different granularities but share the same
accumulator type.
In such a case, the supported granularity for a matrix with the accumulator
type would be the smallest advertised granularity.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_FLEXIBLE_DIMENSIONS_PROPERTIES_NV`
*  `pNext` must be `NULL`

## See Also

reflink:VK_NV_cooperative_matrix2, `VkBool32`, [VkComponentTypeKHR](VkComponentTypeKHR.md), `VkScopeKHR`, [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixFlexibleDimensionsPropertiesNV](vkGetPhysicalDeviceCooperativeMatrixFlexibleDimensionsPropertiesNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCooperativeMatrixFlexibleDimensionsPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixFlexibleDimensionsPropertiesNV](vkGetPhysicalDeviceCooperativeMatrixFlexibleDimensionsPropertiesNV.md).

---
title: "VkCooperativeMatrixProperties2EXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkCooperativeMatrixProperties2EXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCooperativeMatrixProperties2EXT - Structure specifying cooperative matrix properties

## C Specification

The `VkCooperativeMatrixProperties2EXT` structure is defined as:

```c
typedef struct VkCooperativeMatrixProperties2EXT {
    VkStructureType       sType;
    void*                 pNext;
    uint32_t              MGranularity;
    uint32_t              NGranularity;
    uint32_t              KGranularity;
    VkComponentTypeKHR    AType;
    VkComponentTypeKHR    BType;
    VkComponentTypeKHR    CType;
    VkComponentTypeKHR    ResultType;
} VkCooperativeMatrixProperties2EXT;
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

## Description

If some types are preferred over other types (e.g. for performance), they
should appear earlier in the list enumerated by
[vkGetPhysicalDeviceCooperativeMatrixProperties2EXT](vkGetPhysicalDeviceCooperativeMatrixProperties2EXT.md).

At least one entry in the list must have power of two values for all of
`MGranularity`, `KGranularity`, and `NGranularity`.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COOPERATIVE_MATRIX_PROPERTIES_2_EXT`
*  `pNext` must be `NULL`

## See Also

reflink:VK_EXT_cooperative_matrix_maintenance1, [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixProperties2EXT](vkGetPhysicalDeviceCooperativeMatrixProperties2EXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCooperativeMatrixProperties2EXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeMatrixProperties2EXT](vkGetPhysicalDeviceCooperativeMatrixProperties2EXT.md).

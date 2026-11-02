---
title: "VkConvertCooperativeVectorMatrixInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkConvertCooperativeVectorMatrixInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkConvertCooperativeVectorMatrixInfoNV - Structure specifying a request to convert the layout and type of a cooperative vector matrix

## C Specification

Each `VkConvertCooperativeVectorMatrixInfoNV` structure describes a
request to convert the layout and type of a cooperative vector matrix.

The `VkConvertCooperativeVectorMatrixInfoNV` structure is defined as:

```c
typedef struct VkConvertCooperativeVectorMatrixInfoNV {
    VkStructureType                      sType;
    const void*                          pNext;
    size_t                               srcSize;
    VkDeviceOrHostAddressConstKHR        srcData;
    size_t*                              pDstSize;
    VkDeviceOrHostAddressKHR             dstData;
    VkComponentTypeKHR                   srcComponentType;
    VkComponentTypeKHR                   dstComponentType;
    uint32_t                             numRows;
    uint32_t                             numColumns;
    VkCooperativeVectorMatrixLayoutNV    srcLayout;
    size_t                               srcStride;
    VkCooperativeVectorMatrixLayoutNV    dstLayout;
    size_t                               dstStride;
} VkConvertCooperativeVectorMatrixInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcSize` is the length in bytes of `srcData`.
  * `srcData` is either `NULL` or a pointer to the source data in the
    source layout.
  * `pDstSize` is a pointer to an integer related to the number of bytes
    required or requested to convert.
  * `dstData` is either `NULL` or a pointer to the destination data in
    the destination layout.
  * `srcComponentType` is the type of a source matrix element.
  * `dstComponentType` is the type of a destination matrix element.
  * `numRows` is the number of rows in the matrix.
  * `numColumns` is the number of columns in the matrix.
  * `srcLayout` is the layout of the source matrix.
  * `srcStride` is the number of bytes between a consecutive row or
    column (depending on `srcLayout`) of the source matrix, if it is
    row-major or column-major.
  * `dstLayout` is the layout the matrix is converted to.
  * `dstStride` is the number of bytes between a consecutive row or
    column (depending on `dstLayout`) of the destination matrix, if it
    is row-major or column-major.

## Description

When called from [vkCmdConvertCooperativeVectorMatrixNV](vkCmdConvertCooperativeVectorMatrixNV.md), the
`deviceAddress` members of `srcData` and `dstData` are used.
When called from [vkConvertCooperativeVectorMatrixNV](vkConvertCooperativeVectorMatrixNV.md), the
`hostAddress` members of `srcData` and `dstData` are used.

For each of the source and destination matrix, if the layout is not either
`VK_COOPERATIVE_VECTOR_MATRIX_LAYOUT_ROW_MAJOR_NV` or
`VK_COOPERATIVE_VECTOR_MATRIX_LAYOUT_COLUMN_MAJOR_NV`, then the
corresponding stride parameter is ignored.

The size of the destination is only a function of the destination layout
information, and does not depend on the source layout information.

Conversion can be used to convert between
`VK_COMPONENT_TYPE_FLOAT32_KHR` or `VK_COMPONENT_TYPE_FLOAT16_KHR`
and any supported lower-precision floating-point type.
In this case, the conversion uses round-to-nearest-even rounding.

### Valid Usage
  * 
    If `srcLayout` is row-major or column-major, then `srcStride`
    must be greater than the length of a row/column, and a multiple of the
    element size
  * 
    If `dstLayout` is row-major or column-major, then `dstStride`
    must be greater than the length of a row/column, and a multiple of the
    element size
  * 
    If `srcComponentType` is not a supported
    [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md)::`matrixInterpretation` value
    as reported by [vkGetPhysicalDeviceCooperativeVectorPropertiesNV](vkGetPhysicalDeviceCooperativeVectorPropertiesNV.md),
    then `srcComponentType` must be `VK_COMPONENT_TYPE_FLOAT32_KHR`
  * 
    If `dstComponentType` is not a supported
    [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md)::`matrixInterpretation` value
    as reported by [vkGetPhysicalDeviceCooperativeVectorPropertiesNV](vkGetPhysicalDeviceCooperativeVectorPropertiesNV.md),
    then `dstComponentType` must be `VK_COMPONENT_TYPE_FLOAT32_KHR`
  * 
    If `srcComponentType` and `dstComponentType` are not equal, then
    one must be `VK_COMPONENT_TYPE_FLOAT32_KHR` or
    `VK_COMPONENT_TYPE_FLOAT16_KHR` and the other must be a
    lower-precision floating-point type
  * 
    If `dstComponentType` is `VK_COMPONENT_TYPE_FLOAT_E4M3_NV` or
    `VK_COMPONENT_TYPE_FLOAT_E5M2_NV`, then `dstLayout` must be
    `VK_COOPERATIVE_VECTOR_MATRIX_LAYOUT_INFERENCING_OPTIMAL_NV` or
    `VK_COOPERATIVE_VECTOR_MATRIX_LAYOUT_TRAINING_OPTIMAL_NV`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_CONVERT_COOPERATIVE_VECTOR_MATRIX_INFO_NV`
*  `pNext` must be `NULL`
*  `srcData` must be a valid `VkDeviceOrHostAddressConstKHR` union
*  `pDstSize` must be a valid pointer to a `size_t` value
*  `dstData` must be a valid `VkDeviceOrHostAddressKHR` union
*  `srcComponentType` must be a valid [VkComponentTypeKHR](VkComponentTypeKHR.md) value
*  `dstComponentType` must be a valid [VkComponentTypeKHR](VkComponentTypeKHR.md) value
*  `srcLayout` must be a valid [VkCooperativeVectorMatrixLayoutNV](VkCooperativeVectorMatrixLayoutNV.md) value
*  `dstLayout` must be a valid [VkCooperativeVectorMatrixLayoutNV](VkCooperativeVectorMatrixLayoutNV.md) value

## See Also

reflink:VK_NV_cooperative_vector, [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkCooperativeVectorMatrixLayoutNV](VkCooperativeVectorMatrixLayoutNV.md), `VkDeviceOrHostAddressConstKHR`, `VkDeviceOrHostAddressKHR`, [VkStructureType](VkStructureType.md), [vkCmdConvertCooperativeVectorMatrixNV](vkCmdConvertCooperativeVectorMatrixNV.md), [vkConvertCooperativeVectorMatrixNV](vkConvertCooperativeVectorMatrixNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkConvertCooperativeVectorMatrixInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkCooperativeVectorMatrixLayoutNV](VkCooperativeVectorMatrixLayoutNV.md), [VkCooperativeVectorPropertiesNV](VkCooperativeVectorPropertiesNV.md), [VkStructureType](VkStructureType.md), [vkCmdConvertCooperativeVectorMatrixNV](vkCmdConvertCooperativeVectorMatrixNV.md), [vkConvertCooperativeVectorMatrixNV](vkConvertCooperativeVectorMatrixNV.md), [vkGetPhysicalDeviceCooperativeVectorPropertiesNV](vkGetPhysicalDeviceCooperativeVectorPropertiesNV.md).

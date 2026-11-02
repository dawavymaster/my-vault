---
title: "VkCooperativeVectorPropertiesNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc"
license: "CC-BY-4.0"
---

# VkCooperativeVectorPropertiesNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/shaders.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2021 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCooperativeVectorPropertiesNV - Structure specifying cooperative vector properties

## C Specification

Each `VkCooperativeVectorPropertiesNV` structure describes a single
supported combination of types for a matrix-vector multiply (or
multiply-add) operation (`OpCooperativeVectorMatrixMulNV` or
`OpCooperativeVectorMatrixMulAddNV`).

The `VkCooperativeVectorPropertiesNV` structure is defined as:

```c
typedef struct VkCooperativeVectorPropertiesNV {
    VkStructureType       sType;
    void*                 pNext;
    VkComponentTypeKHR    inputType;
    VkComponentTypeKHR    inputInterpretation;
    VkComponentTypeKHR    matrixInterpretation;
    VkComponentTypeKHR    biasInterpretation;
    VkComponentTypeKHR    resultType;
    VkBool32              transpose;
} VkCooperativeVectorPropertiesNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `inputType` is the component type of vector `Input`, of type
    [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `inputInterpretation` is the value of `InputInterpretation`, of
    type [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `matrixInterpretation` is the value of `MatrixInterpretation`, of
    type [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `biasInterpretation` is the value of `BiasInterpretation`, of
    type [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `resultType` is the component type of `Result` `Type`, of type
    [VkComponentTypeKHR](VkComponentTypeKHR.md).
  * `transpose` is a boolean indicating whether opaque layout matrices
    with this combination of input and output types support transposition.

## Description

`VK_COMPONENT_TYPE_SINT8_PACKED_NV` and
`VK_COMPONENT_TYPE_UINT8_PACKED_NV` must not be used for members other
than `inputInterpretation`.

The following combinations must be supported (each row is a required
combination):

```text
|inputType |inputInterpretation |matrixInterpretation |biasInterpretation |resultType

|FLOAT16
|FLOAT16
|FLOAT16
|FLOAT16
|FLOAT16

|UINT32
|SINT8_PACKED
|SINT8
|SINT32
|SINT32

|SINT8
|SINT8
|SINT8
|SINT32
|SINT32

|FLOAT32
|SINT8
|SINT8
|SINT32
|SINT32

|FLOAT16
|FLOAT_E4M3
|FLOAT_E4M3
|FLOAT16
|FLOAT16

|FLOAT16
|FLOAT_E5M2
|FLOAT_E5M2
|FLOAT16
|FLOAT16
```

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COOPERATIVE_VECTOR_PROPERTIES_NV`
*  `pNext` must be `NULL`
*  `inputType` must be a valid [VkComponentTypeKHR](VkComponentTypeKHR.md) value
*  `inputInterpretation` must be a valid [VkComponentTypeKHR](VkComponentTypeKHR.md) value
*  `matrixInterpretation` must be a valid [VkComponentTypeKHR](VkComponentTypeKHR.md) value
*  `biasInterpretation` must be a valid [VkComponentTypeKHR](VkComponentTypeKHR.md) value
*  `resultType` must be a valid [VkComponentTypeKHR](VkComponentTypeKHR.md) value

## See Also

reflink:VK_NV_cooperative_vector, `VkBool32`, [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeVectorPropertiesNV](vkGetPhysicalDeviceCooperativeVectorPropertiesNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCooperativeVectorPropertiesNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComponentTypeKHR](VkComponentTypeKHR.md), [VkStructureType](VkStructureType.md), [vkGetPhysicalDeviceCooperativeVectorPropertiesNV](vkGetPhysicalDeviceCooperativeVectorPropertiesNV.md).

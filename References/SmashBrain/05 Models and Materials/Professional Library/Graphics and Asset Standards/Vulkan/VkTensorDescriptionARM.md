---
title: "VkTensorDescriptionARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkTensorDescriptionARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorDescriptionARM - Structure describing a tensor

## C Specification

The `VkTensorDescriptionARM` structure is defined as:

```c
typedef struct VkTensorDescriptionARM {
    VkStructureType          sType;
    const void*              pNext;
    VkTensorTilingARM        tiling;
    VkFormat                 format;
    uint32_t                 dimensionCount;
    const int64_t*           pDimensions;
    const int64_t*           pStrides;
    VkTensorUsageFlagsARM    usage;
} VkTensorDescriptionARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `tiling` is a [VkTensorTilingARM](VkTensorTilingARM.md) value specifying the tiling of
    the tensor.
  * `format` is a one component [VkFormat](VkFormat.md) describing the format and
    type of the data elements that will be contained in the tensor.
  * `dimensionCount` is the number of dimensions for the tensor.
  * `pDimensions` is a pointer to an array of integers of size
    `dimensionCount` providing the number of data elements in each
    dimension.
  * `pStrides` is either `NULL` or is an array of size
    `dimensionCount` providing the strides in bytes for the tensor in
    each dimension.
  * `usage` is a bitmask of [VkTensorUsageFlagBitsARM](VkTensorUsageFlagBitsARM.md) specifying
    the usage of the tensor.

## Description

When describing a tensor created with `VK_TENSOR_TILING_OPTIMAL_ARM`,
`pStrides` must be equal to `NULL`.
When describing a tensor created with `VK_TENSOR_TILING_LINEAR_ARM`,
`pStrides` is either an array of size `dimensionCount` or `NULL`.

The formats that must be supported for `format` are documented in
[https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-formats-mandatory-features-tensor](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-formats-mandatory-features-tensor).

Each element in the `pStrides` array describes the offset in bytes
between increments of the given dimension.
For example, `pStrides`[0] describes the offset between element
[x0,x1,x2,x3] and element [x0+1,x1,x2,x3].
The `pStrides` array can be used to determine whether a tensor is
_packed_ or not.
If `pStrides`[`dimensionCount`-1] is equal to the size of a tensor
element and for each dimension `n` greater than 0 and less than
`dimensionCount`, `pStrides`[n-1] is equal to $`pStrides`[n] *
`pDimensions`[n]$, then the tensor is a packed tensor.
If the [tensorNonPacked](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tensorNonPacked) feature is not enabled,
the tensor must be a packed tensor.

When a tensor is created with `VK_TENSOR_TILING_LINEAR_ARM` and
`pStrides` equal to `NULL` the tensor strides are calculated by the
Vulkan implementation such that the resulting tensor is a packed tensor.

Expressed as an addressing formula, the starting byte of an element in a
4-dimensional, for example, linear tensor has address:
---------------------------------------------------

address(x0,x1,x2,x3) = x0*pStrides[0] + x1*pStrides[1] + x2*pStrides[2] + x3*pStrides[3]
---------------------------------------------------

### Valid Usage
  * 
    `dimensionCount` must be less than or equal to
    [VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxTensorDimensionCount`
  * 
    For each $i$ where $i {leq} dimensionCount-1$,
    $`pDimensions`[i]$ must be greater than `0`
  * 
    For each $i$ where $i {leq} dimensionCount-1$,
    $`pDimensions`[i]$ must be less than or equal to
    [[VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxPerDimensionTensorElements`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPerDimensionTensorElements)
  * 
    `format` must not be `VK_FORMAT_UNDEFINED` and must be a
    one-component [VkFormat](VkFormat.md)
  * 
    $`pStrides`[`dimensionCount`-1]$ must equal the size in
    bytes of a tensor element
  * 
    For each $i$, $`pStrides`[i]$ must be a multiple of the
    element size
  * 
    For each $i$, $`pStrides`[i]$ must be greater than `0` and
    less than or equal to
    [VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxTensorStride`
  * 
    $`pStrides`[0] {times} `pDimensions`[0]$ must be less than
    or equal to [[VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md)::`maxTensorSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxTensorSize)
  * 
    For each $i$ greater than 0, $`pStrides`[i-1]$ must be
    greater than or equal to $`pStrides`[i] {times}
    `pDimensions`[i]$ so that no two elements of the tensor reference
    the same memory address
  * 
    If the [tensorNonPacked](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tensorNonPacked) feature is not
    enabled, then the members of `VkTensorDescriptionARM` must describe
    a packed tensor
  * 
    If `tiling` is `VK_TENSOR_TILING_OPTIMAL_ARM` and `usage` is
    `VK_TENSOR_USAGE_IMAGE_ALIASING_BIT_ARM` then the size of the tensor
    along its innermost dimension, i.e.
    $`pDimensions`[`dimensionCount` - 1]$, must be less than or
    equal to `4`
  * 
    If `tiling` is `VK_TENSOR_TILING_LINEAR_ARM` then
    `VK_TENSOR_USAGE_IMAGE_ALIASING_BIT_ARM` must not be set in
    `usage`
  * 
    If `tiling` is `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_ARM` or
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM` then
    `pDimensions`[`dimensionCount`-1] must be less than or equal to
    `4`
  * 
    If `tiling` is `VK_TENSOR_TILING_BRICK_16_WIDE_ARM`,
    `VK_TENSOR_TILING_BRICK_8_WIDE_ARM`,
    `VK_TENSOR_TILING_BRICK_4_WIDE_ARM`,
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_ARM`, or
    `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM`, then `pStrides`
    must be `NULL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_DESCRIPTION_ARM`
*  `tiling` must be a valid [VkTensorTilingARM](VkTensorTilingARM.md) value
*  `format` must be a valid [VkFormat](VkFormat.md) value
*  `pDimensions` must be a valid pointer to an array of `dimensionCount` `int64_t` values
*  If `pStrides` is not `NULL`, `pStrides` must be a valid pointer to an array of `dimensionCount` `int64_t` values
*  `usage` must be a valid combination of [VkTensorUsageFlagBitsARM](VkTensorUsageFlagBitsARM.md) values
*  `dimensionCount` must be greater than `0`

### Structure Chaining
Extends the structures::
  * [VkDataGraphPipelineConstantARM](VkDataGraphPipelineConstantARM.md)
  * [VkDataGraphPipelineResourceInfoARM](VkDataGraphPipelineResourceInfoARM.md)

## See Also

reflink:VK_ARM_tensors, [VkFormat](VkFormat.md), [VkPhysicalDeviceExternalTensorInfoARM](VkPhysicalDeviceExternalTensorInfoARM.md), [VkStructureType](VkStructureType.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorTilingARM](VkTensorTilingARM.md), tlink:VkTensorUsageFlagsARM

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorDescriptionARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineConstantARM](VkDataGraphPipelineConstantARM.md), [VkDataGraphPipelineResourceInfoARM](VkDataGraphPipelineResourceInfoARM.md), [VkFormat](VkFormat.md), [VkPhysicalDeviceExternalTensorInfoARM](VkPhysicalDeviceExternalTensorInfoARM.md), [VkPhysicalDeviceTensorPropertiesARM](VkPhysicalDeviceTensorPropertiesARM.md), [VkStructureType](VkStructureType.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorTilingARM](VkTensorTilingARM.md), [VkTensorUsageFlagBitsARM](VkTensorUsageFlagBitsARM.md).

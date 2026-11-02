---
title: "VkTensorRollingBackingCreateInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkTensorRollingBackingCreateInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorRollingBackingCreateInfoARM - Structure specifying the parameters of a newly created tensor object with rolling backing

## C Specification

To create a tensor for which only a rolling window is backed by memory, add
a `VkTensorRollingBackingCreateInfoARM` structure to the `pNext`
chain of the [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md) structure.

The `VkTensorRollingBackingCreateInfoARM` structure is defined as:

```c
typedef struct VkTensorRollingBackingCreateInfoARM {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           wraps[VK_MAX_TENSOR_CREATE_INFO_ROLLING_BACKING_WRAP_COUNT_ARM];
} VkTensorRollingBackingCreateInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `wraps` is an array of
    `VK_MAX_TENSOR_CREATE_INFO_ROLLING_BACKING_WRAP_COUNT_ARM` 32-bit
    integers specifying the size of the rolling window for the tensor along
    each of its dimensions.

## Description

### Rolling backing common parameters
Valid values for some rolling backing creation parameters are calculated
from others that are a function of tensor creation parameters.
To improve the readability of Valid Usage rules for
`VkTensorRollingBackingCreateInfoARM`, these latter values are defined
once in this inset.

  * Let $uint32_t `brickOuterSize`$ define the size of a brick along
    its outermost dimension.
    * If [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`tiling` is
     `VK_TENSOR_TILING_BRICK_16_WIDE_ARM`, then
     $`brickOuterSize` = 16$.
    * If [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`tiling` is
     `VK_TENSOR_TILING_BRICK_8_WIDE_ARM`, then $`brickOuterSize`
     = 8$.
    * If [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`tiling` is
     `VK_TENSOR_TILING_BRICK_4_WIDE_ARM`, then $`brickOuterSize`
     = 4$.
    * Otherwise, $`brickOuterSize` = 1$.
  * Let $uint32_t `elementSize`$ define the size of individual
    elements of the tensor.

### Valid Usage
  * 
    For each $i$ where $i <
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount`$,
    $`wraps`[i]$ must be less than or equal to
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`[i]
  * 
    For each $i$ where $i <
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount`$,
    $`wraps`[i]$ must either be equal to
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`[i] or must be less than
    $2^16$
  * 
    For each $i$ where $i <
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount`$, if
    $`wraps`[i]$ is not equal to
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`[i] and one element
    `wraps`[j] with $j < i$ is not a power of two, then
    `wraps`[i] must be a power of two
  * 
    If [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount` is greater than 1,
    then `wraps`[`dimensionCount` - 2] must be a multiple of
    `brickOuterSize` or must be equal to
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`[`dimensionCount` -
    2]
  * 
    If `brickOuterSize` is not equal to 1, then
    `wraps`[`dimensionCount` - 1] must be a multiple of $64 /
    `brickOuterSize` / `elementSize`$ or be equal to
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`[`dimensionCount` -
    1]

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_ROLLING_BACKING_CREATE_INFO_ARM`

### Structure Chaining
Extends the structure::
  * [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md)

## See Also

reflink:VK_ARM_tensor_controls, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorRollingBackingCreateInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkTensorCreateInfoARM](VkTensorCreateInfoARM.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md).

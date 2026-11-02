---
title: "VkCopyTensorInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyTensorInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyTensorInfoARM - Structure specifying a tensor copy operation

## C Specification

The `VkCopyTensorInfoARM` structure is defined as:

```c
typedef struct VkCopyTensorInfoARM {
    VkStructureType           sType;
    const void*               pNext;
    VkTensorARM               srcTensor;
    VkTensorARM               dstTensor;
    uint32_t                  regionCount;
    const VkTensorCopyARM*    pRegions;
} VkCopyTensorInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcTensor` is the source tensor.
  * `dstTensor` is the destination tensor.
  * `regionCount` is the number of regions to copy.
  * `pRegions` is a pointer to an array of [VkTensorCopyARM](VkTensorCopyARM.md)
    structures specifying the regions to copy.

## Description

Each region in `pRegions` describes a region to be copied from the
source tensor to a corresponding region of the destination tensor.
`srcTensor` and `dstTensor` can be the same tensor or alias the
same memory.

The formats of `srcTensor` and `dstTensor` must be compatible.
Formats are compatible if they share the same class, as shown in the
[Compatible Formats](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#formats-compatibility) table.

`vkCmdCopyTensorARM` allows copying between _size-compatible_ internal
formats.

### Valid Usage
  * 
    `srcTensor` and `dstTensor` must have been created with equal
    values for [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount`
  * 
    For each of the elements of
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`, `srcTensor` and
    `dstTensor` must be the same size
  * 
    `regionCount` must be equal to 1
  * 
    Each element of `pRegions` must be a [VkTensorCopyARM](VkTensorCopyARM.md)
    structure whose `pSrcOffset` is `NULL` or has all its elements equal
    to `0`
  * 
    Each element of `pRegions` must be a [VkTensorCopyARM](VkTensorCopyARM.md)
    structure whose `pDstOffset` is `NULL` or has all its elements equal
    to `0`
  * 
    Each element of `pRegions` must be a [VkTensorCopyARM](VkTensorCopyARM.md)
    structure whose `pExtent` is `NULL` or equal to the
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions` array specified when
    `srcTensor` and `dstTensor` were created
  * 
    Each element of `pRegions` must be a [VkTensorCopyARM](VkTensorCopyARM.md)
    structure whose `dimensionCount`, if it is not equal to 0, is equal
    to the largest of the [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount`
    of `srcTensor` or `dstTensor`
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-tensor-view-format-features) of
    `srcTensor` must contain `VK_FORMAT_FEATURE_2_TRANSFER_SRC_BIT`
  * 
    `srcTensor` must have been created with the
    `VK_TENSOR_USAGE_TRANSFER_SRC_BIT_ARM` usage flag set
  * 
    The [format features](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-tensor-view-format-features) of
    `dstTensor` must contain `VK_FORMAT_FEATURE_2_TRANSFER_DST_BIT`
  * 
    `dstTensor` must have been created with the
    `VK_TENSOR_USAGE_TRANSFER_DST_BIT_ARM` usage flag set
  * 
    If `srcTensor` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    If `dstTensor` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_TENSOR_INFO_ARM`
*  `pNext` must be `NULL`
*  `srcTensor` must be a valid `VkTensorARM` handle
*  `dstTensor` must be a valid `VkTensorARM` handle
*  `pRegions` must be a valid pointer to an array of `regionCount` valid [VkTensorCopyARM](VkTensorCopyARM.md) structures
*  `regionCount` must be greater than `0`
*  Both of `dstTensor`, and `srcTensor` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_ARM_tensors, [VkStructureType](VkStructureType.md), `VkTensorARM`, [VkTensorCopyARM](VkTensorCopyARM.md), `vkCmdCopyTensorARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyTensorInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [VkTensorCopyARM](VkTensorCopyARM.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md).

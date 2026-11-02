---
title: "VkTensorCopyARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkTensorCopyARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorCopyARM - Structure specifying a tensor copy region

## C Specification

The `VkTensorCopyARM` structure is defined as:

```c
typedef struct VkTensorCopyARM {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           dimensionCount;
    const uint64_t*    pSrcOffset;
    const uint64_t*    pDstOffset;
    const uint64_t*    pExtent;
} VkTensorCopyARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `dimensionCount` is the number of elements in the `pSrcOffset`,
    `pDstOffset` and `pExtent` arrays.
  * `pSrcOffset` is `NULL` or an array of size `dimensionCount`
    providing an offset into the source tensor.
    When `pSrcOffset` is `NULL`, the offset into the source tensor is
    `0` in all dimensions.
  * `pDstOffset` is `NULL` or an array of size `dimensionCount`
    providing an offset into the destination tensor.
    When `pDstOffset` is `NULL`, the offset into the destination tensor
    is `0` in all dimensions.
  * `pExtent` is `NULL` or an array of size `dimensionCount`
    providing the number of elements to copy in each dimension.
    When `pExtent` is `NULL`, the number of elements to copy is taken as
    the total number of elements in each dimension of the source tensor.

## Description

### Valid Usage
  * 
    `dimensionCount` must be greater than 0 if `pSrcOffset`,
    `pDstOffset`, or `pExtent` is not `NULL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_COPY_ARM`
*  `pNext` must be `NULL`
*  If `dimensionCount` is not `0`, and `pSrcOffset` is not `NULL`, `pSrcOffset` must be a valid pointer to an array of `dimensionCount` `uint64_t` values
*  If `dimensionCount` is not `0`, and `pDstOffset` is not `NULL`, `pDstOffset` must be a valid pointer to an array of `dimensionCount` `uint64_t` values
*  If `dimensionCount` is not `0`, and `pExtent` is not `NULL`, `pExtent` must be a valid pointer to an array of `dimensionCount` `uint64_t` values

## See Also

reflink:VK_ARM_tensors, [VkCopyTensorInfoARM](VkCopyTensorInfoARM.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorCopyARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCopyTensorInfoARM](VkCopyTensorInfoARM.md), [VkStructureType](VkStructureType.md).

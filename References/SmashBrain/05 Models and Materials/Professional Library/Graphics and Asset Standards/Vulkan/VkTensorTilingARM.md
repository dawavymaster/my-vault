---
title: "VkTensorTilingARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkTensorTilingARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorTilingARM - Specifies the tiling arrangement of data in an tensor

## C Specification

Possible values of [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`tiling`, specifying
the tiling arrangement of elements in the tensor, are:

```c
typedef enum VkTensorTilingARM {
    VK_TENSOR_TILING_OPTIMAL_ARM = 0,
    VK_TENSOR_TILING_LINEAR_ARM = 1,
  // Provided by VK_ARM_tensor_controls
    VK_TENSOR_TILING_BRICK_16_WIDE_ARM = 1000565000,
  // Provided by VK_ARM_tensor_controls
    VK_TENSOR_TILING_BRICK_8_WIDE_ARM = 1000565001,
  // Provided by VK_ARM_tensor_controls
    VK_TENSOR_TILING_BRICK_4_WIDE_ARM = 1000565002,
  // Provided by VK_ARM_tensor_controls
    VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_ARM = 1000565003,
  // Provided by VK_ARM_tensor_controls
    VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM = 1000565004,
} VkTensorTilingARM;
```

## Description

  * `VK_TENSOR_TILING_OPTIMAL_ARM` specifies optimal tiling (elements
    are laid out in an implementation-dependent arrangement, for more
    efficient memory access).
  * `VK_TENSOR_TILING_LINEAR_ARM` specifies linear tiling (elements are
    laid out linearly and the offset between each element is determined by
    the [strides](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-tensor-description-strides) of the tensor).
  * `VK_TENSOR_TILING_BRICK_16_WIDE_ARM` specifies that the data is laid
    out in 64-byte blocks of $16 x N$ elements where $N$ depends on
    the size of the elements in the tensor.
  * `VK_TENSOR_TILING_BRICK_8_WIDE_ARM` specifies that the data is laid
    out in 64-byte blocks of $8 x N$ elements where $N$ depends on
    the size of the elements in the tensor.
  * `VK_TENSOR_TILING_BRICK_4_WIDE_ARM` specifies that the data is laid
    out in 64-byte blocks of $4 x N$ elements where $N$ depends on
    the size of the elements in the tensor.
  * `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_ARM` specifies that the data
    is laid out using blocks of size $16 x 16 x C$ where $C$ is the
    size of the tensor along the innermost dimension.
  * `VK_TENSOR_TILING_BLOCK_U_INTERLEAVED_64K_ARM` specifies that the
    data is laid out using 64kiB groups of blocks of size $16 x 16 x C$,
    where $C$ is the size of the tensor along the innermost dimension.

## See Also

reflink:VK_ARM_tensors, [VkTensorDescriptionARM](VkTensorDescriptionARM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorTilingARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md).

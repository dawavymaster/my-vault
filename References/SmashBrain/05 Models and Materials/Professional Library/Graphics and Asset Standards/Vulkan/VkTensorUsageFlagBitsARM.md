---
title: "VkTensorUsageFlagBitsARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkTensorUsageFlagBitsARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorUsageFlagBitsARM - Bitmask specifying allowed usage of a tensor

## C Specification

Bits which can be set in [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`usage`,
specifying usage behavior of a tensor, are:

```c
typedef VkFlags64 VkTensorUsageFlagBitsARM;
static const VkTensorUsageFlagBitsARM VK_TENSOR_USAGE_SHADER_BIT_ARM = 0x00000002ULL;
static const VkTensorUsageFlagBitsARM VK_TENSOR_USAGE_TRANSFER_SRC_BIT_ARM = 0x00000004ULL;
static const VkTensorUsageFlagBitsARM VK_TENSOR_USAGE_TRANSFER_DST_BIT_ARM = 0x00000008ULL;
static const VkTensorUsageFlagBitsARM VK_TENSOR_USAGE_IMAGE_ALIASING_BIT_ARM = 0x00000010ULL;
static const VkTensorUsageFlagBitsARM VK_TENSOR_USAGE_DATA_GRAPH_BIT_ARM = 0x00000020ULL;

```

## Description

  * `VK_TENSOR_USAGE_SHADER_BIT_ARM` specifies that the tensor can be
    used to create a `VkTensorViewARM` suitable for occupying a
    `VkDescriptorSet` slot of type `VK_DESCRIPTOR_TYPE_TENSOR_ARM`
    accessed by shader stages.
  * `VK_TENSOR_USAGE_TRANSFER_SRC_BIT_ARM` specifies that the tensor
    can be used as the source of a _transfer command_ (see the definition
    of
    [`VK_PIPELINE_STAGE_TRANSFER_BIT`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-transfer)).
  * `VK_TENSOR_USAGE_TRANSFER_DST_BIT_ARM` specifies that the tensor
    can be used as the destination of a transfer command.
  * `VK_TENSOR_USAGE_IMAGE_ALIASING_BIT_ARM` specifies that the tensor
    can be bound to a range of memory aliased with an image created with
    `VK_IMAGE_TILING_OPTIMAL`.
    See [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-memory-aliasing) for a complete set of rules for
    tensor/image aliasing.
  * `VK_TENSOR_USAGE_DATA_GRAPH_BIT_ARM` specifies that the tensor can
    be used to create a `VkTensorViewARM` suitable for occupying a
    `VkDescriptorSet` slot of type `VK_DESCRIPTOR_TYPE_TENSOR_ARM`
    accessed by [data graph pipelines](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-pipelines).

## See Also

reflink:VK_ARM_tensors, tlink:VkTensorUsageFlagsARM

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorUsageFlagBitsARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md).

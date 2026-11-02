---
title: "VkTensorMemoryBarrierARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkTensorMemoryBarrierARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTensorMemoryBarrierARM - Structure specifying a tensor memory barrier

## C Specification

The `VkTensorMemoryBarrierARM` structure is defined as:

```c
typedef struct VkTensorMemoryBarrierARM {
    VkStructureType          sType;
    const void*              pNext;
    VkPipelineStageFlags2    srcStageMask;
    VkAccessFlags2           srcAccessMask;
    VkPipelineStageFlags2    dstStageMask;
    VkAccessFlags2           dstAccessMask;
    uint32_t                 srcQueueFamilyIndex;
    uint32_t                 dstQueueFamilyIndex;
    VkTensorARM              tensor;
} VkTensorMemoryBarrierARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcStageMask` is a tlink:VkPipelineStageFlags2 mask of pipeline
    stages to be included in the [first synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes).
  * `srcAccessMask` is a tlink:VkAccessFlags2 mask of access flags to be
    included in the [first
    access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes).
  * `dstStageMask` is a tlink:VkPipelineStageFlags2 mask of pipeline
    stages to be included in the [second synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes).
  * `dstAccessMask` is a tlink:VkAccessFlags2 mask of access flags to be
    included in the [second
    access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes).
  * `srcQueueFamilyIndex` is the source queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `dstQueueFamilyIndex` is the destination queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `tensor` is a handle to the tensor whose backing memory is affected
    by the barrier.

## Description

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) and
[access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) described by
this structure include only operations and memory accesses specified by
`srcStageMask` and `srcAccessMask`.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
and [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) described
by this structure include only operations and memory accesses specified by
`dstStageMask` and `dstAccessMask`.

Both [access scopes](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) are
limited to only memory accesses to `tensor`.

If `tensor` was created with `VK_SHARING_MODE_EXCLUSIVE`, and
`srcQueueFamilyIndex` is not equal to `dstQueueFamilyIndex`, this
memory barrier defines a [queue family
transfer operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
When executed on a queue in the family identified by
`srcQueueFamilyIndex`, this barrier defines a
[queue family release operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release)
for the specified tensor, and the second synchronization and access scopes
do not synchronize operations on that queue.
When executed on a queue in the family identified by
`dstQueueFamilyIndex`, this barrier defines a
[queue family acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire)
for the specified tensor, and the first synchronization and access scopes do
not synchronize operations on that queue.

A [queue family transfer operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) is
also defined if the values are not equal, and either is one of the special
queue family values reserved for external memory ownership transfers, as
described in [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
A [queue family release
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release) is defined when `dstQueueFamilyIndex` is one of those
values, and a [queue family
acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire) is defined when `srcQueueFamilyIndex` is one of
those values.

### Valid Usage
  * 
    If `tensor` was created with a sharing mode of
    `VK_SHARING_MODE_CONCURRENT`, `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` must both be `VK_QUEUE_FAMILY_IGNORED`
  * 
    If `tensor` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` must both be either
    `VK_QUEUE_FAMILY_IGNORED`, or a valid queue family (see
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-queueprops](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-queueprops))
  * 
    If `tensor` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not `VK_QUEUE_FAMILY_IGNORED`, at
    least one of them must be the same as the family of the queue that will
    execute this barrier
  * 
    If `tensor` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TENSOR_MEMORY_BARRIER_ARM`
*  If `srcStageMask` is not `0`, `srcStageMask` must be a valid combination of `VkPipelineStageFlagBits2` values
*  If `srcAccessMask` is not `0`, `srcAccessMask` must be a valid combination of `VkAccessFlagBits2` values
*  If `dstStageMask` is not `0`, `dstStageMask` must be a valid combination of `VkPipelineStageFlagBits2` values
*  If `dstAccessMask` is not `0`, `dstAccessMask` must be a valid combination of `VkAccessFlagBits2` values
*  `tensor` must be a valid `VkTensorARM` handle

### Structure Chaining
Extends the structure::
  * [VkDependencyInfo](VkDependencyInfo.md)

## See Also

reflink:VK_ARM_tensors, tlink:VkAccessFlags2, tlink:VkPipelineStageFlags2, [VkStructureType](VkStructureType.md), `VkTensorARM`, `VkTensorDependencyInfoARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTensorMemoryBarrierARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDependencyInfo](VkDependencyInfo.md), [VkStructureType](VkStructureType.md).

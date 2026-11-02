---
title: "VkBindSparseInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# VkBindSparseInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBindSparseInfo - Structure specifying a sparse binding operation

## C Specification

The `VkBindSparseInfo` structure is defined as:

```c
typedef struct VkBindSparseInfo {
    VkStructureType                             sType;
    const void*                                 pNext;
    uint32_t                                    waitSemaphoreCount;
    const VkSemaphore*                          pWaitSemaphores;
    uint32_t                                    bufferBindCount;
    const VkSparseBufferMemoryBindInfo*         pBufferBinds;
    uint32_t                                    imageOpaqueBindCount;
    const VkSparseImageOpaqueMemoryBindInfo*    pImageOpaqueBinds;
    uint32_t                                    imageBindCount;
    const VkSparseImageMemoryBindInfo*          pImageBinds;
    uint32_t                                    signalSemaphoreCount;
    const VkSemaphore*                          pSignalSemaphores;
} VkBindSparseInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `waitSemaphoreCount` is the number of semaphores upon which to wait
    before executing the sparse binding operations for the batch.
  * `pWaitSemaphores` is a pointer to an array of semaphores upon which
    to wait before the sparse binding operations for this batch begin
    execution.
    If semaphores to wait on are provided, they define a
    [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting).
  * `bufferBindCount` is the number of sparse buffer bindings to perform
    in the batch.
  * `pBufferBinds` is a pointer to an array of
    `VkSparseBufferMemoryBindInfo` structures.
  * `imageOpaqueBindCount` is the number of opaque sparse image bindings
    to perform.
  * `pImageOpaqueBinds` is a pointer to an array of
    [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md) structures, indicating opaque
    sparse image bindings to perform.
  * `imageBindCount` is the number of sparse image bindings to perform.
  * `pImageBinds` is a pointer to an array of
    `VkSparseImageMemoryBindInfo` structures, indicating sparse image
    bindings to perform.
  * `signalSemaphoreCount` is the number of semaphores to be signaled
    once the sparse binding operations specified by the structure have
    completed execution.
  * `pSignalSemaphores` is a pointer to an array of semaphores which
    will be signaled when the sparse binding operations for this batch have
    completed execution.
    If semaphores to be signaled are provided, they define a
    [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling).

## Description

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) of
each [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling)
defined by this structure includes all sparse binding operations defined by
this structure.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) of
each [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting) defined
by this structure includes all sparse binding operations defined by this
structure.

### Valid Usage
  * 
    If any element of `pWaitSemaphores` or `pSignalSemaphores` was
    created with a `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE`
    then the `pNext` chain must include a
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md) structure
  * 
    If the `pNext` chain of this structure includes a
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md) structure and any element of
    `pWaitSemaphores` was created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_TIMELINE` then its `waitSemaphoreValueCount`
    member must equal `waitSemaphoreCount`
  * 
    If the `pNext` chain of this structure includes a
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md) structure and any element of
    `pSignalSemaphores` was created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_TIMELINE` then its
    `signalSemaphoreValueCount` member must equal
    `signalSemaphoreCount`
  * 
    For each element of `pSignalSemaphores` created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE` the
    corresponding element of
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md)::`pSignalSemaphoreValues` must
    have a value greater than the current value of the semaphore when the
    [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) is
    executed
  * 
    For each element of `pWaitSemaphores` created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE` the
    corresponding element of
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md)::`pWaitSemaphoreValues` must
    have a value which does not differ from the current value of the
    semaphore or from the value of any outstanding semaphore wait or signal
    operation on that semaphore by more than
    [`maxTimelineSemaphoreValueDifference`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxTimelineSemaphoreValueDifference)
  * 
    For each element of `pSignalSemaphores` created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE` the
    corresponding element of
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md)::`pSignalSemaphoreValues` must
    have a value which does not differ from the current value of the
    semaphore or from the value of any outstanding semaphore wait or signal
    operation on that semaphore by more than
    [`maxTimelineSemaphoreValueDifference`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxTimelineSemaphoreValueDifference)
  * 
    If the `pNext` chain of this structure includes a
    `VkFrameBoundaryTensorsARM` structure then it must also include a
    [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md) structure

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_SPARSE_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDeviceGroupBindSparseInfo](VkDeviceGroupBindSparseInfo.md), [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), `VkFrameBoundaryTensorsARM`, or [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `waitSemaphoreCount` is not `0`, `pWaitSemaphores` must be a valid pointer to an array of `waitSemaphoreCount` valid [VkSemaphore](VkSemaphore.md) handles
*  If `bufferBindCount` is not `0`, `pBufferBinds` must be a valid pointer to an array of `bufferBindCount` valid `VkSparseBufferMemoryBindInfo` structures
*  If `imageOpaqueBindCount` is not `0`, `pImageOpaqueBinds` must be a valid pointer to an array of `imageOpaqueBindCount` valid [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md) structures
*  If `imageBindCount` is not `0`, `pImageBinds` must be a valid pointer to an array of `imageBindCount` valid `VkSparseImageMemoryBindInfo` structures
*  If `signalSemaphoreCount` is not `0`, `pSignalSemaphores` must be a valid pointer to an array of `signalSemaphoreCount` valid [VkSemaphore](VkSemaphore.md) handles
*  Both of the elements of `pSignalSemaphores`, and the elements of `pWaitSemaphores` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, [VkSemaphore](VkSemaphore.md), `VkSparseBufferMemoryBindInfo`, `VkSparseImageMemoryBindInfo`, [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md), [VkStructureType](VkStructureType.md), [vkQueueBindSparse](vkQueueBindSparse.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindSparseInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDeviceGroupBindSparseInfo](VkDeviceGroupBindSparseInfo.md), [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), [VkSemaphore](VkSemaphore.md), [VkSparseImageOpaqueMemoryBindInfo](VkSparseImageOpaqueMemoryBindInfo.md), [VkStructureType](VkStructureType.md), [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md), [vkQueueBindSparse](vkQueueBindSparse.md).

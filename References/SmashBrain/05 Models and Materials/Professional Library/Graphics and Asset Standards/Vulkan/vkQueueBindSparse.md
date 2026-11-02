---
title: "vkQueueBindSparse"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc"
license: "CC-BY-4.0"
---

# vkQueueBindSparse

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/sparsemem.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkQueueBindSparse - Bind device memory to a sparse resource object

## C Specification

To submit sparse binding operations to a queue, call:

```c
VkResult vkQueueBindSparse(
    VkQueue                                     queue,
    uint32_t                                    bindInfoCount,
    const VkBindSparseInfo*                     pBindInfo,
    VkFence                                     fence);
```

## Parameters

  * `queue` is the queue that the sparse binding operations will be
    submitted to.
  * `bindInfoCount` is the number of elements in the `pBindInfo`
    array.
  * `pBindInfo` is a pointer to an array of [VkBindSparseInfo](VkBindSparseInfo.md)
    structures, each specifying a sparse binding submission batch.
  * `fence` is an optional: handle to a fence to be signaled.
    If `fence` is not dlink:VK_NULL_HANDLE, it defines a
    [fence signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-fences-signaling).

## Description

`vkQueueBindSparse` is a [queue submission
command](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission), with each batch defined by an element of `pBindInfo` as a
[VkBindSparseInfo](VkBindSparseInfo.md) structure.
Batches begin execution in the order they appear in `pBindInfo`, but
may complete out of order.

Within a batch, a given range of a resource must not be bound more than
once.
Across batches, if a range is to be bound to one allocation and offset and
then to another allocation and offset, then the application must guarantee
(usually using semaphores) that the binding operations are executed in the
correct order, as well as to order binding operations against the execution
of command buffer submissions.

As no operation to `vkQueueBindSparse` causes any pipeline stage to
access memory, synchronization primitives used in this command effectively
only define execution dependencies.

Additional information about fence and semaphore operation is described in
[the synchronization chapter](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization).

### Valid Usage
  * 
    If `fence` is not dlink:VK_NULL_HANDLE, `fence` must be
    unsignaled
  * 
    If `fence` is not dlink:VK_NULL_HANDLE, `fence` must not be
    associated with any other queue command that has not yet completed
    execution on that queue
  * 
    Each element of the `pSignalSemaphores` member of each element of
    `pBindInfo` must be unsignaled when the semaphore signal operation
    it defines is executed on the device
  * 
    When a semaphore wait operation referring to a binary semaphore defined
    by any element of the `pWaitSemaphores` member of any element of
    `pBindInfo` executes on `queue`, there must be no other queues
    waiting on the same semaphore
  * 
    All elements of the `pWaitSemaphores` member of all elements of
    `pBindInfo` referring to a semaphore
    created with a `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_BINARY`
    must reference a semaphore signal operation that has been submitted for
    execution and any [semaphore
    signal operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) on which it depends must have also been submitted
    for execution

### Valid Usage (Implicit)
*  `queue` must be a valid `VkQueue` handle
*  If `bindInfoCount` is not `0`, `pBindInfo` must be a valid pointer to an array of `bindInfoCount` valid [VkBindSparseInfo](VkBindSparseInfo.md) structures
*  If `fence` is not dlink:VK_NULL_HANDLE, `fence` must be a valid [VkFence](VkFence.md) handle
*  The `queue` must support `VK_QUEUE_SPARSE_BINDING_BIT` operations
*  Both of `fence`, and `queue` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `queue` must be externally synchronized
    if it was not created with
    `VK_DEVICE_QUEUE_CREATE_INTERNALLY_SYNCHRONIZED_BIT_KHR`
* {externsyncprefix} `fence` must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|-|-|-|VK_QUEUE_SPARSE_BINDING_BIT|-
```

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkBindSparseInfo](VkBindSparseInfo.md), [VkFence](VkFence.md), `VkQueue`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkQueueBindSparse).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindSparseInfo](VkBindSparseInfo.md), [VkFence](VkFence.md), [VkResult](VkResult.md).

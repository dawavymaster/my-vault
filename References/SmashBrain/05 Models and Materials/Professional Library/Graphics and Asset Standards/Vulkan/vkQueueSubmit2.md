---
title: "vkQueueSubmit2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# vkQueueSubmit2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkQueueSubmit2 - Submits command buffers to a queue

## C Specification

To submit command buffers to a queue, call:

```c
VkResult vkQueueSubmit2(
    VkQueue                                     queue,
    uint32_t                                    submitCount,
    const VkSubmitInfo2*                        pSubmits,
    VkFence                                     fence);
```

```c
VkResult vkQueueSubmit2KHR(
    VkQueue                                     queue,
    uint32_t                                    submitCount,
    const VkSubmitInfo2*                        pSubmits,
    VkFence                                     fence);
```

## Parameters

  * `queue` is the queue that the command buffers will be submitted to.
  * `submitCount` is the number of elements in the `pSubmits` array.
  * `pSubmits` is a pointer to an array of [VkSubmitInfo2](VkSubmitInfo2.md)
    structures, each specifying a command buffer submission batch.
    Command buffers and semaphores specified in this array may be accessed
    at any point until the [queue operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission)
    they define complete execution on the device.
  * `fence` is an optional: handle to a fence to be signaled once all
    submitted command buffers have completed execution.
    If `fence` is not dlink:VK_NULL_HANDLE, it defines a
    [fence signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-fences-signaling).
    If it is not dlink:VK_NULL_HANDLE, `fence` may be accessed at any
    point until this command completes on the device.

## Description

`vkQueueSubmit2` is a [queue submission
command](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission), with each batch defined by an element of `pSubmits`.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) of
each [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling)
defined by this command includes every command in the same batch that the
signal operation is defined in, and all commands that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
The scope is limited by the `stageMask` member of the
[VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) used to define each such operation.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) of
each [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting) defined
by this command includes every command in the same batch that the wait
operation is defined in, and all commands that occur later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
The scope is limited by the `stageMask` member of the
[VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md) used to define each such operation.

If any command buffer submitted to this queue is in the
[executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle), it is moved to the
[pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).
Once execution of all submissions of a command buffer complete, it moves
from the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle), back to the
[executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).
If a command buffer was recorded with the
`VK_COMMAND_BUFFER_USAGE_ONE_TIME_SUBMIT_BIT` flag, it instead moves
back to the [invalid state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle).

If `vkQueueSubmit2` fails, it may return
`VK_ERROR_OUT_OF_HOST_MEMORY` or `VK_ERROR_OUT_OF_DEVICE_MEMORY`.
If it does, the implementation must ensure that the state and contents of
any resources or synchronization primitives referenced by the submitted
command buffers and any semaphores referenced by `pSubmits` is
unaffected by the call or its failure.
If `vkQueueSubmit2` fails in such a way that the implementation is
unable to make that guarantee, the implementation must return
`VK_ERROR_DEVICE_LOST`.
See [Lost Device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-lost-device).

### Valid Usage
  * 
    If `fence` is not dlink:VK_NULL_HANDLE, `fence` must be
    unsignaled
  * 
    If `fence` is not dlink:VK_NULL_HANDLE, `fence` must not be
    associated with any other queue command that has not yet completed
    execution on that queue
  * 
    The [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature must
    be enabled
  * 
    If a command recorded into the `commandBuffer` member of any element
    of the `pCommandBufferInfos` member of any element of `pSubmits`
    referenced a [VkEvent](VkEvent.md), that event must not be referenced by a
    command that has been submitted to another queue and is still in the
    _pending state_
  * 
    The `semaphore` member of any binary semaphore element of the
    `pSignalSemaphoreInfos` member of any element of `pSubmits`
    must be unsignaled when the semaphore signal operation it defines is
    executed on the device
  * 
    The `stageMask` member of any element of the
    `pSignalSemaphoreInfos` member of any element of `pSubmits`
    must only include pipeline stages that are supported by the queue
    family which `queue` belongs to
  * 
    The `stageMask` member of any element of the
    `pWaitSemaphoreInfos` member of any element of `pSubmits` must
    only include pipeline stages that are supported by the queue family
    which `queue` belongs to
  * 
    When a semaphore wait operation for a binary semaphore is executed, as
    defined by the `semaphore` member of any element of the
    `pWaitSemaphoreInfos` member of any element of `pSubmits`, there
    must be no other queues waiting on the same semaphore
  * 
    The `semaphore` member of any element of the
    `pWaitSemaphoreInfos` member of any element of `pSubmits`
    that was created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_BINARY`
    must reference a semaphore signal operation that has been submitted for
    execution and any [semaphore
    signal operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) on which it depends must have also been submitted
    for execution
  * 
    The `commandBuffer` member of any element of the
    `pCommandBufferInfos` member of any element of `pSubmits` must
    be in the [pending or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    If a command recorded into the `commandBuffer` member of any element
    of the `pCommandBufferInfos` member of any element of `pSubmits`
    was not recorded with the
    `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT`, it must not be in
    the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    Any [secondary command buffers recorded](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-secondary)
    into the `commandBuffer` member of any element of the
    `pCommandBufferInfos` member of any element of `pSubmits` must
    be in the [pending or executable state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    If any [secondary command buffers recorded](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-secondary)
    into the `commandBuffer` member of any element of the
    `pCommandBufferInfos` member of any element of `pSubmits` was
    not recorded with the
    `VK_COMMAND_BUFFER_USAGE_SIMULTANEOUS_USE_BIT`, it must not be in
    the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)
  * 
    The `commandBuffer` member of any element of the
    `pCommandBufferInfos` member of any element of `pSubmits` must
    have been allocated from a `VkCommandPool` that was created for the
    same queue family `queue` belongs to
  * 
    If a command recorded into the `commandBuffer` member of any element
    of the `pCommandBufferInfos` member of any element of `pSubmits`
    includes a [Queue Family
    Ownership Transfer Acquire Operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire), there must exist a previously
    submitted [Queue Family
    Ownership Transfer Release Operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release) on a queue in the queue family
    identified by the acquire operation, with parameters matching the
    acquire operation as defined in the definition of such
    [acquire operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire), and
    which happens before the acquire operation
  * 
    If a command recorded into the `commandBuffer` member of any element
    of the `pCommandBufferInfos` member of any element of `pSubmits`
    includes a [Queue Family
    Ownership Transfer Acquire Operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire), the affected resource must not
    be modified in any way between the last matching release operation and
    the acquire operation
  * 
    If a command recorded into the `commandBuffer` member of any element
    of the `pCommandBufferInfos` member of any element of `pSubmits`
    was a [vkCmdBeginQuery](vkCmdBeginQuery.md) whose `queryPool` was created with a
    `queryType` of `VK_QUERY_TYPE_PERFORMANCE_QUERY_KHR`, the
    [profiling lock](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#profiling-lock) must have been held continuously on
    the `VkDevice` that `queue` was retrieved from, throughout
    recording of those command buffers
  * 
    If `queue` was not created with
    `VK_DEVICE_QUEUE_CREATE_PROTECTED_BIT`, the `flags` member of
    any element of `pSubmits` must not include
    `VK_SUBMIT_PROTECTED_BIT_KHR`

### Valid Usage (Implicit)
*  `queue` must be a valid `VkQueue` handle
*  If `submitCount` is not `0`, `pSubmits` must be a valid pointer to an array of `submitCount` valid [VkSubmitInfo2](VkSubmitInfo2.md) structures
*  If `fence` is not dlink:VK_NULL_HANDLE, `fence` must be a valid [VkFence](VkFence.md) handle
*  Both of `fence`, and `queue` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `queue` must be externally synchronized
    if it was not created with
    `VK_DEVICE_QUEUE_CREATE_INTERNALLY_SYNCHRONIZED_BIT_KHR`
* {externsyncprefix} `fence` must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|-|-|-|Any|-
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

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkFence](VkFence.md), `VkQueue`, [VkSubmitInfo2](VkSubmitInfo2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkQueueSubmit2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkEvent](VkEvent.md), [VkFence](VkFence.md), [VkResult](VkResult.md), [VkSemaphoreSubmitInfo](VkSemaphoreSubmitInfo.md), [VkSubmitInfo2](VkSubmitInfo2.md), [vkCmdBeginQuery](vkCmdBeginQuery.md).

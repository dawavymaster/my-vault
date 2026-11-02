---
title: "vkDeferredOperationJoinKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_deferred_host_operations/deferred_host_operations.adoc"
license: "CC-BY-4.0"
---

# vkDeferredOperationJoinKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_deferred_host_operations/deferred_host_operations.adoc). Copyright 2014-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkDeferredOperationJoinKHR - Assign a thread to a deferred operation

## C Specification

To assign a thread to a deferred operation, call:

```c
VkResult vkDeferredOperationJoinKHR(
    VkDevice                                    device,
    VkDeferredOperationKHR                      operation);
```

## Parameters

  * `device` is the device which owns `operation`.
  * `operation` is the deferred operation that the calling thread should
    work on.

## Description

The `vkDeferredOperationJoinKHR` command will execute a portion of the
deferred operation on the calling thread.

The return value will be one of the following:

  * A return value of `VK_SUCCESS` indicates that `operation` is
    complete.
    The application should use [vkGetDeferredOperationResultKHR](vkGetDeferredOperationResultKHR.md) to
    retrieve the result of `operation`.
  * A return value of `VK_THREAD_DONE_KHR` indicates that the deferred
    operation is not complete, but there is no work remaining to assign to
    threads.
    Future calls to `vkDeferredOperationJoinKHR` are not necessary and
    will simply harm performance.
    This situation may occur when other threads executing
    `vkDeferredOperationJoinKHR` are about to complete `operation`,
    and the implementation is unable to partition the workload any further.
  * A return value of `VK_THREAD_IDLE_KHR` indicates that the deferred
    operation is not complete, and there is no work for the thread to do at
    the time of the call.
    This situation may occur if the operation encounters a temporary
    reduction in parallelism.
    By returning `VK_THREAD_IDLE_KHR`, the implementation is signaling
    that it expects that more opportunities for parallelism will emerge as
    execution progresses, and that future calls to
    `vkDeferredOperationJoinKHR` can be beneficial.
    In the meantime, the application can perform other work on the calling
    thread.

Implementations must guarantee forward progress by enforcing the following
invariants:

  1. If only one thread has invoked `vkDeferredOperationJoinKHR` on a
     given operation, that thread must execute the operation to completion
     and return `VK_SUCCESS`.
  2. If multiple threads have concurrently invoked
     `vkDeferredOperationJoinKHR` on the same operation, then at least
     one of them must complete the operation and return `VK_SUCCESS`.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `operation` must be a valid `VkDeferredOperationKHR` handle
*  `operation` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
* `VK_THREAD_DONE_KHR`
* `VK_THREAD_IDLE_KHR`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_deferred_host_operations, `VkDeferredOperationKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkDeferredOperationJoinKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [vkGetDeferredOperationResultKHR](vkGetDeferredOperationResultKHR.md).

---
title: "vkGetDeferredOperationMaxConcurrencyKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_deferred_host_operations/deferred_host_operations.adoc"
license: "CC-BY-4.0"
---

# vkGetDeferredOperationMaxConcurrencyKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_KHR_deferred_host_operations/deferred_host_operations.adoc). Copyright 2014-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDeferredOperationMaxConcurrencyKHR - Query the maximum concurrency on a deferred operation

## C Specification

To query the number of additional threads that can usefully be joined to a
deferred operation, call:

```c
uint32_t vkGetDeferredOperationMaxConcurrencyKHR(
    VkDevice                                    device,
    VkDeferredOperationKHR                      operation);
```

## Parameters

  * `device` is the device which owns `operation`.
  * `operation` is the deferred operation to be queried.

## Description

The returned value is the maximum number of threads that can usefully
execute a deferred operation concurrently, reported for the state of the
deferred operation at the point this command is called.
This value is intended to be used to better schedule work onto available
threads.
Applications can join any number of threads to the deferred operation and
expect it to eventually complete, though excessive joins may return
`VK_THREAD_DONE_KHR` immediately, performing no useful work.

If `operation` is complete,
`vkGetDeferredOperationMaxConcurrencyKHR` returns zero.

If `operation` is currently joined to any threads, the value returned by
this command may immediately be out of date.

If `operation` is pending, implementations must not return zero unless
at least one thread is currently executing [vkDeferredOperationJoinKHR](vkDeferredOperationJoinKHR.md)
on `operation`.
If there are such threads, the implementation should return an estimate of
the number of additional threads which it could profitably use.

Implementations may return $2^32^-1$ to indicate that the maximum
concurrency is unknown and cannot be easily derived.
Implementations may return values larger than the maximum concurrency
available on the host CPU.
In these situations, an application should clamp the return value rather
than oversubscribing the machine.

**NOTE**
The recommended usage pattern for applications is to query this value once,
after deferral, and schedule no more than the specified number of threads to
join the operation.
Each time a joined thread receives `VK_THREAD_IDLE_KHR`, the application
should schedule an additional join at some point in the future, but is not
required to do so.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `operation` must be a valid `VkDeferredOperationKHR` handle
*  `operation` must have been created, allocated, or retrieved from `device`

## See Also

reflink:VK_KHR_deferred_host_operations, `VkDeferredOperationKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDeferredOperationMaxConcurrencyKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkDeferredOperationJoinKHR](vkDeferredOperationJoinKHR.md).

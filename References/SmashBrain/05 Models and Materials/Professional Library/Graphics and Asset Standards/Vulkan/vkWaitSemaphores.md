---
title: "vkWaitSemaphores"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkWaitSemaphores

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkWaitSemaphores - Wait for timeline semaphores on the host

## C Specification

To wait for a set of semaphores created with a `VkSemaphoreType` of
`VK_SEMAPHORE_TYPE_TIMELINE` to reach particular counter values on the
host, call:

```c
VkResult vkWaitSemaphores(
    VkDevice                                    device,
    const VkSemaphoreWaitInfo*                  pWaitInfo,
    uint64_t                                    timeout);
```

```c
VkResult vkWaitSemaphoresKHR(
    VkDevice                                    device,
    const VkSemaphoreWaitInfo*                  pWaitInfo,
    uint64_t                                    timeout);
```

## Parameters

  * `device` is the logical device that owns the semaphores.
  * `pWaitInfo` is a pointer to a [VkSemaphoreWaitInfo](VkSemaphoreWaitInfo.md) structure
    containing information about the wait condition.
  * `timeout` is the timeout period in units of nanoseconds.
    `timeout` is adjusted to the closest value allowed by the
    implementation-dependent timeout accuracy, which may be substantially
    longer than one nanosecond, and may be longer than the requested
    period.

## Description

If the condition is satisfied when `vkWaitSemaphores` is called, then
`vkWaitSemaphores` returns immediately.
If the condition is not satisfied at the time `vkWaitSemaphores` is
called, then `vkWaitSemaphores` will block and wait until the condition
is satisfied or the `timeout` has expired, whichever is sooner.

If `timeout` is zero, then `vkWaitSemaphores` does not wait, but
simply returns information about the current state of the semaphores.
`VK_TIMEOUT` will be returned in this case if the condition is not
satisfied, even though no actual wait was performed.

If the condition is satisfied before the `timeout` has expired,
`vkWaitSemaphores` returns `VK_SUCCESS`.
Otherwise, `vkWaitSemaphores` returns `VK_TIMEOUT` after the
`timeout` has expired.

If device loss occurs (see [Lost Device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-lost-device)) before
the timeout has expired, `vkWaitSemaphores` must return in finite time
with either `VK_SUCCESS` or `VK_ERROR_DEVICE_LOST`.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pWaitInfo` must be a valid pointer to a valid [VkSemaphoreWaitInfo](VkSemaphoreWaitInfo.md) structure

### Return Codes
Success::
* `VK_SUCCESS`
* `VK_TIMEOUT`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_timeline_semaphore, reflink:VK_VERSION_1_2, `VkDevice`, [VkSemaphoreWaitInfo](VkSemaphoreWaitInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWaitSemaphores).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSemaphoreWaitInfo](VkSemaphoreWaitInfo.md).

---
title: "vkWaitForFences"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkWaitForFences

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkWaitForFences - Wait for one or more fences to become signaled

## C Specification

To wait for one or more fences to enter the signaled state on the host,
call:

```c
VkResult vkWaitForFences(
    VkDevice                                    device,
    uint32_t                                    fenceCount,
    const VkFence*                              pFences,
    VkBool32                                    waitAll,
    uint64_t                                    timeout);
```

## Parameters

  * `device` is the logical device that owns the fences.
  * `fenceCount` is the number of fences to wait on.
  * `pFences` is a pointer to an array of `fenceCount` fence
    handles.
  * `waitAll` is the condition that must be satisfied to successfully
    unblock the wait.
    If `waitAll` is `VK_TRUE`, then the condition is that all fences
    in `pFences` are signaled.
    Otherwise, the condition is that at least one fence in `pFences` is
    signaled.
  * `timeout` is the timeout period in units of nanoseconds.
    `timeout` is adjusted to the closest value allowed by the
    implementation-dependent timeout accuracy, which may be substantially
    longer than one nanosecond, and may be longer than the requested
    period.

## Description

If the condition is satisfied when `vkWaitForFences` is called, then
`vkWaitForFences` returns immediately.
If the condition is not satisfied at the time `vkWaitForFences` is
called, then `vkWaitForFences` will block and wait until the condition
is satisfied or the `timeout` has expired, whichever is sooner.

If `timeout` is zero, then `vkWaitForFences` does not wait, but
simply returns the current state of the fences.
`VK_TIMEOUT` will be returned in this case if the condition is not
satisfied, even though no actual wait was performed.

If the condition is satisfied before the `timeout` has expired,
`vkWaitForFences` returns `VK_SUCCESS`.
Otherwise, `vkWaitForFences` returns `VK_TIMEOUT` after the
`timeout` has expired.

If device loss occurs (see [Lost Device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-lost-device)) before
the timeout has expired, `vkWaitForFences` must return in finite time
with either `VK_SUCCESS` or `VK_ERROR_DEVICE_LOST`.

**NOTE**
While we guarantee that `vkWaitForFences` must return in finite time,
no guarantees are made that it returns immediately upon device loss.
However, the application can reasonably expect that the delay will be on the
order of seconds and that calling `vkWaitForFences` will not result in a
permanently (or seemingly permanently) dead process.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pFences` must be a valid pointer to an array of `fenceCount` valid [VkFence](VkFence.md) handles
*  `fenceCount` must be greater than `0`
*  Each element of `pFences` must have been created, allocated, or retrieved from `device`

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

reflink:VK_VERSION_1_0, `VkBool32`, `VkDevice`, [VkFence](VkFence.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkWaitForFences).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFence](VkFence.md), [VkResult](VkResult.md).

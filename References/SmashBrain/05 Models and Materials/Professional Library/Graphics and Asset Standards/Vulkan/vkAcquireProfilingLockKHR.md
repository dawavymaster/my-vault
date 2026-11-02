---
title: "vkAcquireProfilingLockKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkAcquireProfilingLockKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkAcquireProfilingLockKHR - Acquires the profiling lock

## C Specification

To record and submit a command buffer containing a performance query pool
the profiling lock must be held.
The profiling lock must be acquired prior to any call to
`vkBeginCommandBuffer` that will be using a performance query pool.
The profiling lock must be held while any command buffer containing a
performance query pool is in the _recording_, _executable_, or _pending
state_.
To acquire the profiling lock, call:

```c
VkResult vkAcquireProfilingLockKHR(
    VkDevice                                    device,
    const VkAcquireProfilingLockInfoKHR*        pInfo);
```

## Parameters

  * `device` is the logical device to profile.
  * `pInfo` is a pointer to a `VkAcquireProfilingLockInfoKHR`
    structure containing information about how the profiling is to be
    acquired.

## Description

Implementations may allow multiple actors to hold the profiling lock
concurrently.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid `VkAcquireProfilingLockInfoKHR` structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`
* `VK_TIMEOUT`

## See Also

reflink:VK_KHR_performance_query, `VkAcquireProfilingLockInfoKHR`, `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkAcquireProfilingLockKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).

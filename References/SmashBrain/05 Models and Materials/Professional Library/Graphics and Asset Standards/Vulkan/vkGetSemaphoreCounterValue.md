---
title: "vkGetSemaphoreCounterValue"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkGetSemaphoreCounterValue

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkGetSemaphoreCounterValue - Query the current state of a timeline semaphore

## C Specification

To query the current counter value of a semaphore created with a
`VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE` from the host,
call:

```c
VkResult vkGetSemaphoreCounterValue(
    VkDevice                                    device,
    VkSemaphore                                 semaphore,
    uint64_t*                                   pValue);
```

```c
VkResult vkGetSemaphoreCounterValueKHR(
    VkDevice                                    device,
    VkSemaphore                                 semaphore,
    uint64_t*                                   pValue);
```

## Parameters

  * `device` is the logical device that owns the semaphore.
  * `semaphore` is the handle of the semaphore to query.
  * `pValue` is a pointer to a 64-bit integer value in which the current
    counter value of the semaphore is returned.

## Description

**NOTE**
If a [queue submission](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission) command is pending
execution, then the value returned by this command may immediately be out
of date.

### Valid Usage
  * 
    `semaphore` must have been created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_TIMELINE`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  `pValue` must be a valid pointer to a `uint64_t` value
*  `semaphore` must have been created, allocated, or retrieved from `device`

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

reflink:VK_KHR_timeline_semaphore, reflink:VK_VERSION_1_2, `VkDevice`, [VkSemaphore](VkSemaphore.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetSemaphoreCounterValue).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [VkSemaphore](VkSemaphore.md).

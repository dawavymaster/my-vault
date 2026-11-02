---
title: "vkSignalSemaphore"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkSignalSemaphore

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkSignalSemaphore - Signal a timeline semaphore on the host

## C Specification

To signal a semaphore created with a `VkSemaphoreType` of
`VK_SEMAPHORE_TYPE_TIMELINE` with a particular counter value, on the
host, call:

```c
VkResult vkSignalSemaphore(
    VkDevice                                    device,
    const VkSemaphoreSignalInfo*                pSignalInfo);
```

```c
VkResult vkSignalSemaphoreKHR(
    VkDevice                                    device,
    const VkSemaphoreSignalInfo*                pSignalInfo);
```

## Parameters

  * `device` is the logical device that owns the semaphore.
  * `pSignalInfo` is a pointer to a `VkSemaphoreSignalInfo`
    structure containing information about the signal operation.

## Description

When `vkSignalSemaphore` is executed on the host, it defines and
immediately executes a [_semaphore
signal operation_](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) which sets the timeline semaphore to the given value.

The first synchronization scope is defined by the host execution model, but
includes execution of `vkSignalSemaphore` on the host and anything that
happened-before it.

The second synchronization scope is empty.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pSignalInfo` must be a valid pointer to a valid `VkSemaphoreSignalInfo` structure

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_timeline_semaphore, reflink:VK_VERSION_1_2, `VkDevice`, `VkSemaphoreSignalInfo`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkSignalSemaphore).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md).

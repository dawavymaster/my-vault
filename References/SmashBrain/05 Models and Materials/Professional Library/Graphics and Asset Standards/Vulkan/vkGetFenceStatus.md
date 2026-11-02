---
title: "vkGetFenceStatus"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkGetFenceStatus

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetFenceStatus - Return the status of a fence

## C Specification

To query the status of a fence from the host, call:

```c
VkResult vkGetFenceStatus(
    VkDevice                                    device,
    VkFence                                     fence);
```

## Parameters

  * `device` is the logical device that owns the fence.
  * `fence` is the handle of the fence to query.

## Description

Upon success, `vkGetFenceStatus` returns the status of the fence object,
with the following return codes:

### Fence Object Status Codes
```text
| Status | Meaning
| `VK_SUCCESS` | The fence specified by `fence` is signaled.
| `VK_NOT_READY` | The fence specified by `fence` is unsignaled.
| `VK_ERROR_DEVICE_LOST` | The device has been lost.  See [Lost Device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-lost-device).
```

If a [queue submission](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission) command is pending
execution, then the value returned by this command may immediately be out
of date.

If the device has been lost (see [Lost Device](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-lost-device)),
`vkGetFenceStatus` may return any of the above status codes.
If the device has been lost and `vkGetFenceStatus` is called repeatedly,
it will eventually return either `VK_SUCCESS` or
`VK_ERROR_DEVICE_LOST`.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `fence` must be a valid [VkFence](VkFence.md) handle
*  `fence` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_NOT_READY`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, [VkFence](VkFence.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetFenceStatus).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFence](VkFence.md), [VkResult](VkResult.md).

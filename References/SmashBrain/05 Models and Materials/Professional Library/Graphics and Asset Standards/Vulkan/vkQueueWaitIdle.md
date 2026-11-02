---
title: "vkQueueWaitIdle"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkQueueWaitIdle

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkQueueWaitIdle - Wait for a queue to become idle

## C Specification

To wait on the host for the completion of outstanding queue operations for a
given queue, call:

```c
VkResult vkQueueWaitIdle(
    VkQueue                                     queue);
```

## Parameters

  * `queue` is the queue on which to wait.

## Description

`vkQueueWaitIdle` is equivalent to having submitted a valid fence to
every previously executed [queue submission
command](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#devsandqueues-submission) that accepts a fence, then waiting for all of those fences to
signal using [vkWaitForFences](vkWaitForFences.md) with an infinite timeout and
`waitAll` set to `VK_TRUE`.

**NOTE**
Even though [vkQueuePresentKHR](vkQueuePresentKHR.md) does not have a fence parameter, it does
accept a fence through `VkSwapchainPresentFenceInfoEXT`.

### Valid Usage (Implicit)
*  `queue` must be a valid `VkQueue` handle

### {externsynctitle}
* {externsyncprefix} `queue` must be externally synchronized
    if it was not created with
    `VK_DEVICE_QUEUE_CREATE_INTERNALLY_SYNCHRONIZED_BIT_KHR`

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

reflink:VK_VERSION_1_0, `VkQueue`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkQueueWaitIdle).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkResult](VkResult.md), [vkQueuePresentKHR](vkQueuePresentKHR.md), [vkWaitForFences](vkWaitForFences.md).

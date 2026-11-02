---
title: "vkSetEvent"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkSetEvent

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkSetEvent - Set an event to signaled state

## C Specification

To set the state of an event to signaled from the host, call:

```c
VkResult vkSetEvent(
    VkDevice                                    device,
    VkEvent                                     event);
```

## Parameters

  * `device` is the logical device that owns the event.
  * `event` is the event to set.

## Description

When `vkSetEvent` is executed on the host, it defines an _event signal
operation_ which sets the event to the signaled state.

If `event` is already in the signaled state when `vkSetEvent` is
executed, then `vkSetEvent` has no effect, and no event signal operation
occurs.

**NOTE**
If a command buffer is waiting for an event to be signaled from the host,
the application must signal the event before submitting the command buffer,
as described in the [queue forward
progress](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-submission-progress) section.

### Valid Usage
  * 
    `event` must not have been created with
    `VK_EVENT_CREATE_DEVICE_ONLY_BIT`
  * 
    `event` must not be waited on by a command buffer in the
    [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle)

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `event` must be a valid [VkEvent](VkEvent.md) handle
*  `event` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `event` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, [VkEvent](VkEvent.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkSetEvent).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkEvent](VkEvent.md), [VkResult](VkResult.md).

---
title: "vkGetEventStatus"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkGetEventStatus

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetEventStatus - Retrieve the status of an event object

## C Specification

To query the state of an event from the host, call:

```c
VkResult vkGetEventStatus(
    VkDevice                                    device,
    VkEvent                                     event);
```

## Parameters

  * `device` is the logical device that owns the event.
  * `event` is the handle of the event to query.

## Description

Upon success, `vkGetEventStatus` returns the state of the event object
with the following return codes:

### Event Object Status Codes
```text
| Status | Meaning
| `VK_EVENT_SET` | The event specified by `event` is signaled.
| `VK_EVENT_RESET` | The event specified by `event` is unsignaled.
```

If a [vkCmdSetEvent](vkCmdSetEvent.md) or [vkCmdResetEvent](vkCmdResetEvent.md) command is in a command
buffer that is in the [pending state](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-lifecycle), then the
value returned by this command may immediately be out of date.

The state of an event can be updated by the host.
The state of the event is immediately changed, and subsequent calls to
`vkGetEventStatus` will return the new state.
If an event is already in the requested state, then updating it to the same
state has no effect.

### Valid Usage
  * 
    `event` must not have been created with
    `VK_EVENT_CREATE_DEVICE_ONLY_BIT`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `event` must be a valid [VkEvent](VkEvent.md) handle
*  `event` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_EVENT_RESET`
* `VK_EVENT_SET`
Failure::
* `VK_ERROR_DEVICE_LOST`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, [VkEvent](VkEvent.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetEventStatus).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkEvent](VkEvent.md), [VkResult](VkResult.md), [vkCmdResetEvent](vkCmdResetEvent.md), [vkCmdSetEvent](vkCmdSetEvent.md).

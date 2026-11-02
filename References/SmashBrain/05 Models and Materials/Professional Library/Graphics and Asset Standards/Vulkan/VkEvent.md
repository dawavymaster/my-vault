---
title: "VkEvent"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkEvent

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkEvent - Opaque handle to an event object

## C Specification

Events are a synchronization primitive that can be used to insert a
fine-grained dependency between commands submitted to the same queue, or
between the host and a queue.
Events must not be used to insert a dependency between commands submitted
to different queues.
Events have two states - signaled and unsignaled.
An application can signal or unsignal an event either on the host or on the
device.
A device can be made to wait for an event to become signaled before
executing further operations.
No command exists to wait for an event to become signaled on the host, but
the current state of an event can be queried.

Events are represented by `VkEvent` handles:

```c
VK_DEFINE_NON_DISPATCHABLE_HANDLE(VkEvent)

```

## See Also

dlink:VK_DEFINE_NON_DISPATCHABLE_HANDLE, reflink:VK_VERSION_1_0, [VkExportMetalSharedEventInfoEXT](VkExportMetalSharedEventInfoEXT.md), [vkCmdResetEvent](vkCmdResetEvent.md), [vkCmdResetEvent2](vkCmdResetEvent2.md), [vkCmdResetEvent2](vkCmdResetEvent2.md), [vkCmdSetEvent](vkCmdSetEvent.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdWaitEvents](vkCmdWaitEvents.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md), [vkCreateEvent](vkCreateEvent.md), `vkDestroyEvent`, [vkGetEventStatus](vkGetEventStatus.md), [vkResetEvent](vkResetEvent.md), [vkSetEvent](vkSetEvent.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkEvent).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportMetalSharedEventInfoEXT](VkExportMetalSharedEventInfoEXT.md), [vkCmdResetEvent](vkCmdResetEvent.md), [vkCmdResetEvent2](vkCmdResetEvent2.md), [vkCmdSetEvent](vkCmdSetEvent.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdWaitEvents](vkCmdWaitEvents.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md), [vkCreateEvent](vkCreateEvent.md), [vkGetEventStatus](vkGetEventStatus.md), [vkResetEvent](vkResetEvent.md), [vkSetEvent](vkSetEvent.md).

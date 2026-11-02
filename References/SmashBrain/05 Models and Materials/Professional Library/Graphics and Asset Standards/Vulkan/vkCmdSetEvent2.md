---
title: "vkCmdSetEvent2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkCmdSetEvent2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdSetEvent2 - Set an event object to signaled state

## C Specification

To signal an event from a device, call:

```c
void vkCmdSetEvent2(
    VkCommandBuffer                             commandBuffer,
    VkEvent                                     event,
    const VkDependencyInfo*                     pDependencyInfo);
```

```c
void vkCmdSetEvent2KHR(
    VkCommandBuffer                             commandBuffer,
    VkEvent                                     event,
    const VkDependencyInfo*                     pDependencyInfo);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `event` is the event that will be signaled.
  * `pDependencyInfo` is a pointer to a [VkDependencyInfo](VkDependencyInfo.md) structure
    defining the first scopes of this operation.

## Description

When `vkCmdSetEvent2` is submitted to a queue, it defines the first half
of memory dependencies defined by `pDependencyInfo`, as well as an event
signal operation which sets the event to the signaled state.
A memory dependency is defined between the event signal operation and
commands that occur earlier in submission order.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) and
[access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) are defined by
the union of all the memory dependencies defined by `pDependencyInfo`,
and are applied to all operations that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
[Queue family ownership transfers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) and
[image layout transitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions)
defined by `pDependencyInfo` are also included in the first scopes.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes only the event signal operation, and any
[queue family ownership transfers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) and
[image layout transitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions)
defined by `pDependencyInfo`.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes)
includes only [queue family ownership
transfers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers) and [image layout
transitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions).

If `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR` is not set in
`pDependencyInfo`->dependencyFlags, future
[vkCmdWaitEvents2](vkCmdWaitEvents2.md) commands rely on all values of each element in
`pDependencyInfo` matching exactly with those used to signal the
corresponding event.
If `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR` is set, `vkCmdSetEvent2`
must only include the [source stage
mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks) of the first synchronization scope in
`pDependencyInfo`->pMemoryBarriers[0].`srcStageMask`.
[vkCmdWaitEvents](vkCmdWaitEvents.md) must not be used to wait on the result of a signal
operation defined by `vkCmdSetEvent2`.

**NOTE**
The extra information provided by `vkCmdSetEvent2` compared to
[vkCmdSetEvent](vkCmdSetEvent.md) allows implementations to more efficiently schedule the
operations required to satisfy the requested dependencies.
With [vkCmdSetEvent](vkCmdSetEvent.md), the full dependency information is not known until
[vkCmdWaitEvents](vkCmdWaitEvents.md) is recorded, forcing implementations to insert the
required operations at that point and not before.

If `event` is already in the signaled state when `vkCmdSetEvent2` is
executed on the device, then `vkCmdSetEvent2` has no effect, no event
signal operation occurs, and no dependency is generated.

### Valid Usage
  * 
    The [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature must
    be enabled
  * 
    The `dependencyFlags` member of `pDependencyInfo` must be `0`
or `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`
  * 
    The `srcStageMask` member of any element of the
    `pMemoryBarriers`, `pBufferMemoryBarriers`, or
    `pImageMemoryBarriers` members of `pDependencyInfo` must not
    include `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    The `dstStageMask` member of any element of the
    `pMemoryBarriers`, `pBufferMemoryBarriers`, or
    `pImageMemoryBarriers` members of `pDependencyInfo` must not
    include `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    The current device mask of `commandBuffer` must include exactly one
    physical device
  * 
    The `srcStageMask` member of any element of the
    `pMemoryBarriers`, `pBufferMemoryBarriers`, or
    `pImageMemoryBarriers` members of `pDependencyInfo` must only
    include pipeline stages valid for the queue family that was used to
    create the command pool that `commandBuffer` was allocated from
  * 
    The `dstStageMask` member of any element of the
    `pMemoryBarriers`, `pBufferMemoryBarriers`, or
    `pImageMemoryBarriers` members of `pDependencyInfo` must only
    include pipeline stages valid for the queue family that was used to
    create the command pool that `commandBuffer` was allocated from
  * 
    If the `dependencyFlags` member of `pDependencyInfo` includes
    `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`, the
    `bufferMemoryBarrierCount` and `imageMemoryBarrierCount` members
    of `pDependencyInfo` must be `0`
  * 
    If the `dependencyFlags` member of `pDependencyInfo` includes
    `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`, the
    `memoryBarrierCount` member of `pDependencyInfo` must be `1`
  * 
    If the `dependencyFlags` member of `pDependencyInfo` includes
    `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`, the `srcAccessMask`,
    `dstStageMask`, and `dstAccessMask` members of
    `pDependencyInfo`->pMemoryBarriers[0] must be `0`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `event` must be a valid [VkEvent](VkEvent.md) handle
*  `pDependencyInfo` must be a valid pointer to a valid [VkDependencyInfo](VkDependencyInfo.md) structure
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, `VK_QUEUE_VIDEO_DECODE_BIT_KHR`, or `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
*  This command must only be called outside of a render pass instance
*  This command must not be called between suspended render pass instances
*  Both of `commandBuffer`, and `event` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Outside|Both|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Synchronization
```

### Conditional Rendering
vkCmdSetEvent2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkDependencyInfo](VkDependencyInfo.md), [VkEvent](VkEvent.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdSetEvent2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDependencyInfo](VkDependencyInfo.md), [VkEvent](VkEvent.md), [vkCmdSetEvent](vkCmdSetEvent.md), [vkCmdWaitEvents](vkCmdWaitEvents.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md).

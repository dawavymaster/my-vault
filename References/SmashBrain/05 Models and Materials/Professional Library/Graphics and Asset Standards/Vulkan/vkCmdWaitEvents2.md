---
title: "vkCmdWaitEvents2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkCmdWaitEvents2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdWaitEvents2 - Wait for one or more events

## C Specification

To wait for one or more events to enter the signaled state on a device,
call:

```c
void vkCmdWaitEvents2(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    eventCount,
    const VkEvent*                              pEvents,
    const VkDependencyInfo*                     pDependencyInfos);
```

```c
void vkCmdWaitEvents2KHR(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    eventCount,
    const VkEvent*                              pEvents,
    const VkDependencyInfo*                     pDependencyInfos);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `eventCount` is the length of the `pEvents` array.
  * `pEvents` is a pointer to an array of `eventCount` events to
    wait on.
  * `pDependencyInfos` is a pointer to an array of `eventCount`
    [VkDependencyInfo](VkDependencyInfo.md) structures, defining the second
    [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes).

## Description

When `vkCmdWaitEvents2` is submitted to a queue, it inserts memory
dependencies according to the elements of `pDependencyInfos` and each
corresponding element of `pEvents`.
`vkCmdWaitEvents2` must not be used to wait on event signal operations
occurring on other queues, or signal operations executed by
[vkCmdSetEvent](vkCmdSetEvent.md).

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) and
[access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) of each memory
dependency defined by any element $i$ of `pDependencyInfos` are
applied to operations that occurred earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) than the last event
signal operation on element $i$ of `pEvents`.

Signal operations for an event at index $i$ are only included if:

  * The event was signaled by a [vkCmdSetEvent2](vkCmdSetEvent2.md) command that occurred
    earlier in [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) with a
    `dependencyInfo` parameter exactly equal to the element of
    `pDependencyInfos` at index $i$; or
  * The event was created without `VK_EVENT_CREATE_DEVICE_ONLY_BIT`, and
    the first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
    defined by the element of `pDependencyInfos` at index $i$ only
    includes host operations (`VK_PIPELINE_STAGE_2_HOST_BIT`).

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
and [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) of each
memory dependency defined by any element $i$ of `pDependencyInfos`
are applied to operations that occurred later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) than
`vkCmdWaitEvents2`.

**NOTE**
`vkCmdWaitEvents2` is used with [vkCmdSetEvent2](vkCmdSetEvent2.md) to define a memory
dependency between two sets of action commands, roughly in the same way as
pipeline barriers, but split into two commands such that work between the
two may execute unhindered.

**NOTE**
Applications should be careful to avoid race conditions when using events.
There is no direct ordering guarantee between [vkCmdSetEvent2](vkCmdSetEvent2.md) and
[vkCmdResetEvent2](vkCmdResetEvent2.md), [vkCmdResetEvent](vkCmdResetEvent.md), or [vkCmdSetEvent](vkCmdSetEvent.md).
Another execution dependency (e.g. a pipeline barrier or semaphore with
`VK_PIPELINE_STAGE_2_ALL_COMMANDS_BIT`) is needed to prevent such a race
condition.

### Valid Usage

  * 
    If `vkCmdWaitEvents2` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, the corresponding color
    attachment must be `VK_ATTACHMENT_UNUSED`
  * 
    If `vkCmdWaitEvents2` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, it must have been created
    with a non-zero [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat`
    value
  * 
    If `vkCmdWaitEvents2` is called within a render pass instance, the
    `oldLayout` and `newLayout` members of any image memory barrier
    included in this command must be equal
  * 
    If `vkCmdWaitEvents2` is called within a render pass instance, the
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members of any
    memory barrier included in this command must be equal
  * 
    The [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature must
    be enabled
  * 
    Members of `pEvents` must not have been signaled by
    [vkCmdSetEvent](vkCmdSetEvent.md)
  * 
    For each element $i$ of `pEvents`,
    if the `dependencyFlags` member of the [eq]##i##th element of
    `pDependencyInfos` does not include
    `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`, and
    if that event is signaled by [vkCmdSetEvent2](vkCmdSetEvent2.md), that command's
    `dependencyInfo` parameter must be exactly equal to the [eq]##i##th
    element of `pDependencyInfos`
  * 
    For each element $i$ of `pEvents`, if the `dependencyFlags`
    member of the [eq]##i##th element of `pDependencyInfos` includes
    `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`, that event must be
    signaled by [vkCmdSetEvent2](vkCmdSetEvent2.md) with
    `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`
  * 
    For each element $i$ of `pEvents`, if the `dependencyFlags`
    member of the [eq]##i##th element of `pDependencyInfos` includes
    `VK_DEPENDENCY_ASYMMETRIC_EVENT_BIT_KHR`, the union of
    `srcStageMask` members of all elements of `pMemoryBarriers`,
    `pBufferMemoryBarriers`, and `pImageMemoryBarriers` of the
    [eq]##i##th element of `pDependencyInfos` must equal
    `pDependencyInfos`->pMemoryBarriers[0].`srcStageMask` in the
    [vkCmdSetEvent2](vkCmdSetEvent2.md) command
  * 
    For each element $i$ of `pEvents`, if that event is signaled by
    [vkSetEvent](vkSetEvent.md), barriers in the [eq]##i##th element of
    `pDependencyInfos` must include only host operations in their first
    [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
  * 
    For each element $i$ of `pEvents`, if barriers in the
    [eq]##i##th element of `pDependencyInfos` include only host
    operations, the [eq]##i##th element of `pEvents` must be signaled
    before `vkCmdWaitEvents2` is executed
  * 
    For each element $i$ of `pEvents`, if barriers in the
    [eq]##i##th element of `pDependencyInfos` do not include host
    operations, the [eq]##i##th element of `pEvents` must be signaled
    by a corresponding [vkCmdSetEvent2](vkCmdSetEvent2.md) that occurred earlier in
    [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order)
  * 
    The `srcStageMask` member of any element of the
    `pMemoryBarriers`, `pBufferMemoryBarriers`, or
    `pImageMemoryBarriers` members of `pDependencyInfos` must only
    include pipeline stages valid for the queue family that was used to
    create the command pool that `commandBuffer` was allocated from
  * 
    The `dstStageMask` member of any element of the
    `pMemoryBarriers`, `pBufferMemoryBarriers`, or
    `pImageMemoryBarriers` members of `pDependencyInfos` must only
    include pipeline stages valid for the queue family that was used to
    create the command pool that `commandBuffer` was allocated from
  * 
    The `dependencyFlags` member of any element of
    `pDependencyInfos` must not include any of the following bits:
    * `VK_DEPENDENCY_BY_REGION_BIT`
    * `VK_DEPENDENCY_DEVICE_GROUP_BIT`
    * `VK_DEPENDENCY_VIEW_LOCAL_BIT`
    * `VK_DEPENDENCY_FEEDBACK_LOOP_BIT_EXT`
  * 
    If the [`maintenance8`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-maintenance8) feature is not
    enabled, the `dependencyFlags` members of any element of
    `pDependencyInfos` must not include
    `VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`
  * 
    If this command is called inside a render pass instance, the
    `srcStageMask` member of any element of the `pMemoryBarriers`,
    `pBufferMemoryBarriers`, or `pImageMemoryBarriers` members of
    `pDependencyInfos` must not include
    `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    `commandBuffer`'s current device mask must include exactly one
    physical device
  * 
    This command must not be recorded when
    [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model) is
    enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pEvents` must be a valid pointer to an array of `eventCount` valid [VkEvent](VkEvent.md) handles
*  `pDependencyInfos` must be a valid pointer to an array of `eventCount` valid [VkDependencyInfo](VkDependencyInfo.md) structures
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, `VK_QUEUE_VIDEO_DECODE_BIT_KHR`, or `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
*  This command must not be called between suspended render pass instances
*  `eventCount` must be greater than `0`
*  Both of `commandBuffer`, and the elements of `pEvents` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Both|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Synchronization
```

### Conditional Rendering
vkCmdWaitEvents2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkDependencyInfo](VkDependencyInfo.md), [VkEvent](VkEvent.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdWaitEvents2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkDependencyInfo](VkDependencyInfo.md), [VkEvent](VkEvent.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [vkCmdResetEvent](vkCmdResetEvent.md), [vkCmdResetEvent2](vkCmdResetEvent2.md), [vkCmdSetEvent](vkCmdSetEvent.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkSetEvent](vkSetEvent.md).

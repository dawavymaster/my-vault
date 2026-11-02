---
title: "vkCmdWaitEvents"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkCmdWaitEvents

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdWaitEvents - Wait for one or more events and insert a set of memory

## C Specification

To wait for one or more events to enter the signaled state on a device,
call:

WARNING: This functionality is superseded by vkCmdWaitEvents2. See Legacy Functionality for more information.

```c
void vkCmdWaitEvents(
    VkCommandBuffer                             commandBuffer,
    uint32_t                                    eventCount,
    const VkEvent*                              pEvents,
    VkPipelineStageFlags                        srcStageMask,
    VkPipelineStageFlags                        dstStageMask,
    uint32_t                                    memoryBarrierCount,
    const VkMemoryBarrier*                      pMemoryBarriers,
    uint32_t                                    bufferMemoryBarrierCount,
    const VkBufferMemoryBarrier*                pBufferMemoryBarriers,
    uint32_t                                    imageMemoryBarrierCount,
    const VkImageMemoryBarrier*                 pImageMemoryBarriers);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `eventCount` is the length of the `pEvents` array.
  * `pEvents` is a pointer to an array of event object handles to wait
    on.
  * `srcStageMask` is a bitmask of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md)
    specifying the [source stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages).
  * `dstStageMask` is a bitmask of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md)
    specifying the [destination stage
    mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages).
  * `memoryBarrierCount` is the length of the `pMemoryBarriers`
    array.
  * `pMemoryBarriers` is a pointer to an array of [VkMemoryBarrier](VkMemoryBarrier.md)
    structures.
  * `bufferMemoryBarrierCount` is the length of the
    `pBufferMemoryBarriers` array.
  * `pBufferMemoryBarriers` is a pointer to an array of
    [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md) structures.
  * `imageMemoryBarrierCount` is the length of the
    `pImageMemoryBarriers` array.
  * `pImageMemoryBarriers` is a pointer to an array of
    [VkImageMemoryBarrier](VkImageMemoryBarrier.md) structures.

## Description

`vkCmdWaitEvents` is largely similar to [vkCmdWaitEvents2](vkCmdWaitEvents2.md), but can
only wait on signal operations defined by [vkCmdSetEvent](vkCmdSetEvent.md).
As [vkCmdSetEvent](vkCmdSetEvent.md) does not define any access scopes,
`vkCmdWaitEvents` defines the first access scope for each event signal
operation in addition to its own access scopes.

**NOTE**
Since [vkCmdSetEvent](vkCmdSetEvent.md) does not have any dependency information beyond a
stage mask, implementations do not have the same opportunity to perform
[availability and
visibility operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) or [image
layout transitions](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-image-layout-transitions) in advance as they do with [vkCmdSetEvent2](vkCmdSetEvent2.md) and
[vkCmdWaitEvents2](vkCmdWaitEvents2.md).

When `vkCmdWaitEvents` is submitted to a queue, it defines a memory
dependency between prior event signal operations on the same queue or the
host, and subsequent commands.
`vkCmdWaitEvents` must not be used to wait on event signal operations
occurring on other queues.

The first synchronization scope only includes event signal operations that
operate on members of `pEvents`, and the operations that happened-before
the event signal operations.
Event signal operations performed by [vkCmdSetEvent](vkCmdSetEvent.md) that occur earlier
in [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) are included in the
first synchronization scope, if the [logically latest](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-order) pipeline stage in their `stageMask` parameter is
[logically earlier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-order) than or equal
to the [logically latest](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-order) pipeline
stage in `srcStageMask`.
Event signal operations performed by [vkSetEvent](vkSetEvent.md) are only included in
the first synchronization scope if `VK_PIPELINE_STAGE_HOST_BIT` is
included in `srcStageMask`.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands that occur later in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
The second synchronization scope is limited to operations on the pipeline
stages determined by the [destination stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks) specified by `dstStageMask`.

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to accesses in the pipeline stages determined by the
`srcStageMask`.
Within that, the first access scope only includes the first access scopes
defined by elements of the `pMemoryBarriers`,
`pBufferMemoryBarriers` and `pImageMemoryBarriers` arrays, which
each define a set of [memory barriers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-memory-barriers).
If no memory barriers are specified, then the first access scope includes no
accesses.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to accesses in the pipeline stages determined by the
[destination stage mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-masks) specified
by `dstStageMask`.
Within that, the second access scope only includes the second access scopes
defined by elements of the `pMemoryBarriers`,
`pBufferMemoryBarriers` and `pImageMemoryBarriers` arrays, which
each define a set of [memory barriers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-memory-barriers).
If no memory barriers are specified, then the second access scope includes
no accesses.

### Valid Usage

  * 
    If the `geometryShader` feature is not
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    or the `attachmentFragmentShadingRate` features are enabled,
    `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `srcStageMask` must not be `0`
  * 
    If neither the `VK_NV_ray_tracing` extension or the
    `rayTracingPipeline` feature are
    enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `srcStageMask` must not contain
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`

  * 
    If
    the `rayQuery` feature is not enabled and
    a memory barrier `srcAccessMask` includes
    `VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR`,
    `srcStageMask` must include
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`,
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`, or
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT`

  * 
    If the `geometryShader` feature is not
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    or the `attachmentFragmentShadingRate` features are enabled,
    `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `dstStageMask` must not be `0`
  * 
    If neither the `VK_NV_ray_tracing` extension or the
    `rayTracingPipeline` feature are
    enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `dstStageMask` must not contain
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`

  * 
    If
    the `rayQuery` feature is not enabled and
    a memory barrier `dstAccessMask` includes
    `VK_ACCESS_ACCELERATION_STRUCTURE_READ_BIT_KHR`,
    `dstStageMask` must include
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`,
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`, or
    `VK_PIPELINE_STAGE_ALL_COMMANDS_BIT`

  * 
    The `srcAccessMask` member of each element of `pMemoryBarriers`
    must only include access flags that are supported by one or more of the
    pipeline stages in `srcStageMask`, as specified in the
    table of supported access     types
  * 
    The `dstAccessMask` member of each element of `pMemoryBarriers`
    must only include access flags that are supported by one or more of the
    pipeline stages in `dstStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pBufferMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `srcQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `srcAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `srcStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pBufferMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `dstQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `dstAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `dstStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pImageMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `srcQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `srcAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `srcStageMask`, as specified in the
    table of supported access     types
  * 
    For each element of `pImageMemoryBarriers`, if its
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members are
    equal, or if its `dstQueueFamilyIndex` is the queue family index
    that was used to create the command pool that `commandBuffer` was
    allocated from, then its `dstAccessMask` member must only contain
    access flags that are supported by one or more of the pipeline stages in
    `dstStageMask`, as specified in the
    table of supported access     types

  * 
    If `vkCmdWaitEvents` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, the corresponding color
    attachment must be `VK_ATTACHMENT_UNUSED`
  * 
    If `vkCmdWaitEvents` is called within a render pass instance using a
    `VkRenderPass` object, and the `image` member of any image
    memory barrier is a color resolve attachment, it must have been created
    with a non-zero [VkExternalFormatANDROID](VkExternalFormatANDROID.md)::`externalFormat`
    value
  * 
    If `vkCmdWaitEvents` is called within a render pass instance, the
    `oldLayout` and `newLayout` members of any image memory barrier
    included in this command must be equal
  * 
    If `vkCmdWaitEvents` is called within a render pass instance, the
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members of any
    memory barrier included in this command must be equal
  * 
    Any pipeline stage included in `srcStageMask` must be supported by
    the capabilities of the queue family specified by the
    `queueFamilyIndex` member of the [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md)
    structure that was used to create the `VkCommandPool` that
    `commandBuffer` was allocated from, as specified in the
    [table of supported pipeline
    stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-supported)
  * 
    Any pipeline stage included in `dstStageMask` must be supported by
    the capabilities of the queue family specified by the
    `queueFamilyIndex` member of the [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md)
    structure that was used to create the `VkCommandPool` that
    `commandBuffer` was allocated from, as specified in the
    [table of supported pipeline
    stages](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-supported)
  * 
    `srcStageMask` must be the bitwise OR of the `stageMask`
    parameter used in previous calls to [vkCmdSetEvent](vkCmdSetEvent.md) with any of the
    elements of `pEvents` and `VK_PIPELINE_STAGE_HOST_BIT` if any of
    the elements of `pEvents` was set using [vkSetEvent](vkSetEvent.md)
  * 
    If this command is called inside a render pass instance,
    `srcStageMask` must not include `VK_PIPELINE_STAGE_HOST_BIT`
  * 
    The `srcQueueFamilyIndex` and `dstQueueFamilyIndex` members of
    any element of `pBufferMemoryBarriers` or `pImageMemoryBarriers`
    must be equal
  * 
    `commandBuffer`'s current device mask must include exactly one
    physical device
  * 
    Elements of `pEvents` must not have been signaled by
    [vkCmdSetEvent2](vkCmdSetEvent2.md)
  * 
    This command must not be recorded when
    [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model) is
    enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pEvents` must be a valid pointer to an array of `eventCount` valid [VkEvent](VkEvent.md) handles
*  If `srcStageMask` is not `0`, `srcStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `dstStageMask` is not `0`, `dstStageMask` must be a valid combination of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `memoryBarrierCount` is not `0`, `pMemoryBarriers` must be a valid pointer to an array of `memoryBarrierCount` valid [VkMemoryBarrier](VkMemoryBarrier.md) structures
*  If `bufferMemoryBarrierCount` is not `0`, `pBufferMemoryBarriers` must be a valid pointer to an array of `bufferMemoryBarrierCount` valid [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md) structures
*  If `imageMemoryBarrierCount` is not `0`, `pImageMemoryBarriers` must be a valid pointer to an array of `imageMemoryBarrierCount` valid [VkImageMemoryBarrier](VkImageMemoryBarrier.md) structures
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
vkCmdWaitEvents is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md), [VkCommandBuffer](VkCommandBuffer.md), [VkEvent](VkEvent.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkMemoryBarrier](VkMemoryBarrier.md), tlink:VkPipelineStageFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdWaitEvents).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkEvent](VkEvent.md), [VkExternalFormatANDROID](VkExternalFormatANDROID.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkMemoryBarrier](VkMemoryBarrier.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), [vkCmdSetEvent](vkCmdSetEvent.md), [vkCmdSetEvent2](vkCmdSetEvent2.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md), [vkSetEvent](vkSetEvent.md).

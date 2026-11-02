---
title: "vkCmdWriteTimestamp"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc"
license: "CC-BY-4.0"
---

# vkCmdWriteTimestamp

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/queries.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 Intel Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdWriteTimestamp - Write a device timestamp into a query object

## C Specification

To request a timestamp and write the value to memory, call:

WARNING: This functionality is superseded by vkCmdWriteTimestamp2. See Legacy Functionality for more information.

```c
void vkCmdWriteTimestamp(
    VkCommandBuffer                             commandBuffer,
    VkPipelineStageFlagBits                     pipelineStage,
    VkQueryPool                                 queryPool,
    uint32_t                                    query);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `pipelineStage` is a [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) value, specifying
    a stage of the pipeline.
  * `queryPool` is the query pool that will manage the timestamp.
  * `query` is the query within the query pool that will contain the
    timestamp.

## Description

When `vkCmdWriteTimestamp` is submitted to a queue, it defines an
execution dependency on commands that were submitted before it, and writes a
timestamp to a query pool.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
The synchronization scope is limited to operations on the pipeline stage
specified by `pipelineStage`.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes only the timestamp write operation.

**NOTE**
Implementations may write the timestamp at any stage that is
[logically later](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-order) than
`pipelineStage`.

Any timestamp write that [happens-after](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-execution) another timestamp write in the same submission must not
have a lower value unless its value overflows the maximum supported integer
bit width of the query.
If
``VK_KHR_calibrated_timestamps``
or
``VK_EXT_calibrated_timestamps``
is enabled, this extends to timestamp writes across all submissions on the
same logical device: any timestamp write that
[happens-after](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-execution) another must not
have a lower value unless its value overflows the maximum supported integer
bit width of the query.
Timestamps written by this command must be in the
`VK_TIME_DOMAIN_DEVICE_KHR`
link:VkTimeDomainKHR.html[time domain^].
If an overflow occurs, the timestamp value must wrap back to zero.

If `vkCmdWriteTimestamp` is called while executing a render pass
instance that has multiview enabled, the timestamp uses $N$ consecutive
query indices in the query pool (starting at `query`) where $N$ is
the number of bits set in the view mask of the subpass
or dynamic render pass
the command is executed in.
The resulting query values are determined by an implementation-dependent
choice of one of the following behaviors:

  * The first query is a timestamp value and (if more than one bit is set in
    the view mask) zero is written to the remaining queries.
  * All $N$ queries are timestamp values.

Either way, if two timestamps are written in the same subpass
or dynamic render pass
with multiview enabled, each of the $N$ consecutive queries written for
a timestamp must not have a lower value than the queries with corresponding
indices written by the timestamp that happens-before unless the value
overflows the maximum supported integer bit width of the query.

### Valid Usage

  * 
    `pipelineStage` must be a
    valid stage for the queue
    family that was used to create the command pool that `commandBuffer`
    was allocated from
  * 
    If the `geometryShader` feature is not
    enabled, `pipelineStage` must not be
    `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `pipelineStage` must not be
    `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `pipelineStage` must not be
    `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `pipelineStage` must not be
    `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `pipelineStage` must not be
    `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `pipelineStage` must not be
    `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `pipelineStage` must not be
    `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    or the `attachmentFragmentShadingRate` features are enabled,
    `pipelineStage` must not be
    `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `pipelineStage` must not be
    `VK_PIPELINE_STAGE_NONE`
  * 
    If neither of the `VK_NV_ray_tracing` extension or the
    `rayTracingPipeline` feature are
    enabled, `pipelineStage` must not be
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`
  * 
    `queryPool` must have been created with a `queryType` of
    `VK_QUERY_TYPE_TIMESTAMP`
  * 
    The command pool's queue family must support a non-zero
    `timestampValidBits`
  * 
    `query` must be less than the number of queries in `queryPool`
  * 
    All queries used by the command must be _unavailable_
  * 
    If `vkCmdWriteTimestamp` is called within a render pass instance,
    the sum of `query` and the number of bits set in the current
    subpass's view mask must be less than or equal to the number of queries
    in `queryPool`
  * 
    This command must not be recorded when
    [per-tile execution model](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-per-tile-execution-model) is
    enabled

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pipelineStage` must be a valid [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) value
*  `queryPool` must be a valid `VkQueryPool` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, `VK_QUEUE_OPTICAL_FLOW_BIT_NV`, `VK_QUEUE_TRANSFER_BIT`, `VK_QUEUE_VIDEO_DECODE_BIT_KHR`, or `VK_QUEUE_VIDEO_ENCODE_BIT_KHR` operations
*  This command must not be called between suspended render pass instances
*  Both of `commandBuffer`, and `queryPool` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Both|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_OPTICAL_FLOW_BIT_NV + 
VK_QUEUE_TRANSFER_BIT + 
VK_QUEUE_VIDEO_DECODE_BIT_KHR + 
VK_QUEUE_VIDEO_ENCODE_BIT_KHR|Action
```

### Conditional Rendering
vkCmdWriteTimestamp is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), `VkQueryPool`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdWriteTimestamp).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), [VkTimeDomainKHR](VkTimeDomainKHR.md), [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md).

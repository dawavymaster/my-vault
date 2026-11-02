---
title: "vkCmdWriteBufferMarker2AMD"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# vkCmdWriteBufferMarker2AMD

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdWriteBufferMarker2AMD - Execute a pipelined write of a marker value into a buffer

## C Specification

To write a 32-bit marker value into a buffer as a pipelined operation, call:

WARNING: This functionality is superseded by vkCmdWriteMarkerToMemoryAMD. See Legacy Functionality for more information.

```c
void vkCmdWriteBufferMarker2AMD(
    VkCommandBuffer                             commandBuffer,
    VkPipelineStageFlags2                       stage,
    VkBuffer                                    dstBuffer,
    VkDeviceSize                                dstOffset,
    uint32_t                                    marker);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command will be
    recorded.
  * `stage` specifies the pipeline stage whose completion triggers the
    marker write.
  * `dstBuffer` is the buffer where the marker will be written.
  * `dstOffset` is the byte offset into the buffer where the marker will
    be written.
  * `marker` is the 32-bit value of the marker.

## Description

When `vkCmdWriteBufferMarker2AMD` is submitted to a queue, it defines an
execution dependency between prior operations and writing the marker value,
as well as a memory dependency from earlier [buffer
marker write commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffer-markers).

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes operations performed by operations that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) in the pipeline stage
identified by `pipelineStage`.
It additionally includes other [buffer marker write
commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffer-markers) that occur earlier in [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) that specified either the same `pipelineStage` or a
stage that is [logically earlier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-order).

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes only the buffer marker write.

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes)
includes only accesses performed by other [buffer
marker write commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#copies-buffer-markers).

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
empty.

The access scope for buffer marker writes falls under the
`VK_ACCESS_TRANSFER_WRITE_BIT` flag, and is performed by either
`pipelineStage` or `VK_PIPELINE_STAGE_TRANSFER_BIT`.
[Synchronization commands](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization) should specify this access
flag and both pipeline stages when defining dependencies with this command.

**NOTE**
Similar to [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md), if an implementation is unable to
write a marker at any specific pipeline stage, it may instead do so at any
logically later stage.

**NOTE**
Implementations may only support a limited number of pipelined marker write
operations in flight at a given time.
Thus an excessive number of marker write operations may degrade command
execution performance.

### Valid Usage

  * 
    If the `geometryShader` feature is not
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `stage` must not contain
    `VK_PIPELINE_STAGE_2_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `stage` must not contain
    `VK_PIPELINE_STAGE_2_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    nor the `attachmentFragmentShadingRate` features are enabled,
    `stage` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `subpassShading` feature is not
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_SUBPASS_SHADER_BIT_HUAWEI`
  * 
    If the `invocationMask` feature is not
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_INVOCATION_MASK_BIT_HUAWEI`
  * 
    If neither the `VK_NV_ray_tracing` extension nor the
    `rayTracingPipeline` feature are
    enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
  * 
    If the `rayTracingMaintenance1`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`
  * 
    If the
    [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`
    feature is not enabled, `stage` must not contain
    `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
  * 
    The [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature must
    be enabled
  * 
    `stage` must include only a single pipeline stage
  * 
    `stage` must include only stages that are valid for the queue
    family that was used to create the command pool that `commandBuffer`
    was allocated from
  * 
    `dstOffset` must be less than or equal to the size of
    `dstBuffer` minus `4`
  * 
    `dstBuffer` must have been created with the
    `VK_BUFFER_USAGE_TRANSFER_DST_BIT` usage flag set
  * 
    If `dstBuffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    `dstOffset` must be a multiple of `4`

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  If `stage` is not `0`, `stage` must be a valid combination of `VkPipelineStageFlagBits2` values
*  `dstBuffer` must be a valid `VkBuffer` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_GRAPHICS_BIT`, or `VK_QUEUE_TRANSFER_BIT` operations
*  This command must not be called between suspended render pass instances
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `dstBuffer` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_GRAPHICS_BIT + 
VK_QUEUE_TRANSFER_BIT|Action
```

### Conditional Rendering
vkCmdWriteBufferMarker2AMD is not affected by conditional rendering

## See Also

reflink:VK_AMD_buffer_marker, reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, `VkBuffer`, [VkCommandBuffer](VkCommandBuffer.md), `VkDeviceSize`, tlink:VkPipelineStageFlags2

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdWriteBufferMarker2AMD).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [vkCmdWriteMarkerToMemoryAMD](vkCmdWriteMarkerToMemoryAMD.md), [vkCmdWriteTimestamp2](vkCmdWriteTimestamp2.md).

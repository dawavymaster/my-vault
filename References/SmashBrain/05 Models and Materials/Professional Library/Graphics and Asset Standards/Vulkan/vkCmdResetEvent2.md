---
title: "vkCmdResetEvent2"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# vkCmdResetEvent2

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
vkCmdResetEvent2 - Reset an event object to non-signaled state

## C Specification

To unsignal the event from a device, call:

```c
void vkCmdResetEvent2(
    VkCommandBuffer                             commandBuffer,
    VkEvent                                     event,
    VkPipelineStageFlags2                       stageMask);
```

```c
void vkCmdResetEvent2KHR(
    VkCommandBuffer                             commandBuffer,
    VkEvent                                     event,
    VkPipelineStageFlags2                       stageMask);
```

## Parameters

  * `commandBuffer` is the command buffer into which the command is
    recorded.
  * `event` is the event that will be unsignaled.
  * `stageMask` is a tlink:VkPipelineStageFlags2 mask of pipeline stages
    used to determine the first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes).

## Description

When `vkCmdResetEvent2` is submitted to a queue, it defines an execution
dependency on commands that were submitted before it, and defines an event
unsignal operation which resets the event to the unsignaled state.

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all commands that occur earlier in
[submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order).
The synchronization scope is limited to operations by `stageMask` or
stages that are [logically earlier](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-pipeline-stages-order)
than `stageMask`.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes only the event unsignal operation.

If `event` is already in the unsignaled state when
`vkCmdResetEvent2` is executed on the device, then this command has no
effect, no event unsignal operation occurs, and no execution dependency is
generated.

### Valid Usage

  * 
    If the `geometryShader` feature is not
    enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_2_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    nor the `attachmentFragmentShadingRate` features are enabled,
    `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `subpassShading` feature is not
    enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_SUBPASS_SHADER_BIT_HUAWEI`
  * 
    If the `invocationMask` feature is not
    enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_INVOCATION_MASK_BIT_HUAWEI`
  * 
    If neither the `VK_NV_ray_tracing` extension nor the
    `rayTracingPipeline` feature are
    enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`
  * 
    If the `rayTracingMaintenance1`
    feature is not enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_ACCELERATION_STRUCTURE_COPY_BIT_KHR`
  * 
    If the
    [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md)::`micromap`
    feature is not enabled, `stageMask` must not contain
    `VK_PIPELINE_STAGE_2_MICROMAP_BUILD_BIT_EXT`
  * 
    The [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature must
    be enabled
  * 
    `stageMask` must not include `VK_PIPELINE_STAGE_2_HOST_BIT`
  * 
    There must be an execution dependency between `vkCmdResetEvent2`
    and the execution of any earlier [vkCmdWaitEvents](vkCmdWaitEvents.md) in
    [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) that includes
    `event` in its `pEvents` parameter
  * 
    There must be an execution dependency between `vkCmdResetEvent2`
    and the execution of any earlier [vkCmdWaitEvents2](vkCmdWaitEvents2.md) in
    [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order) that includes
    `event` in its `pEvents` parameter
  * 
    `commandBuffer`'s current device mask must include exactly one
    physical device

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `event` must be a valid [VkEvent](VkEvent.md) handle
*  If `stageMask` is not `0`, `stageMask` must be a valid combination of `VkPipelineStageFlagBits2` values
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
vkCmdResetEvent2 is not affected by conditional rendering

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, [VkCommandBuffer](VkCommandBuffer.md), [VkEvent](VkEvent.md), tlink:VkPipelineStageFlags2

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdResetEvent2).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkEvent](VkEvent.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [vkCmdWaitEvents](vkCmdWaitEvents.md), [vkCmdWaitEvents2](vkCmdWaitEvents2.md).

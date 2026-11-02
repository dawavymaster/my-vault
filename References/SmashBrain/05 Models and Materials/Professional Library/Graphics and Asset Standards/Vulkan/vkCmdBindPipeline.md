---
title: "vkCmdBindPipeline"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkCmdBindPipeline

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCmdBindPipeline - Bind a pipeline object to a command buffer

## C Specification

Once a pipeline has been created, it can be bound to the command buffer
using the command:

```c
void vkCmdBindPipeline(
    VkCommandBuffer                             commandBuffer,
    VkPipelineBindPoint                         pipelineBindPoint,
    VkPipeline                                  pipeline);
```

## Parameters

  * `commandBuffer` is the command buffer that the pipeline will be
    bound to.
  * `pipelineBindPoint` is a `VkPipelineBindPoint` value specifying
    to which bind point the pipeline is bound.
    Binding one does not disturb the others.
  * `pipeline` is the pipeline to be bound.

## Description

Once bound, a pipeline binding affects subsequent commands that interact
with the given pipeline type in the command buffer until a different
pipeline of the same type is bound to the bind
point, or until the pipeline bind point is disturbed by binding a
[shader object](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects) as described in
[Interaction with Pipelines](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-objects-pipeline-interaction).
Commands that do not interact with the [given pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#shaders-binding)
type must not be affected by the pipeline state.

### Valid Usage
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_COMPUTE`, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support compute operations
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_GRAPHICS`, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support graphics operations
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_COMPUTE`,
    `pipeline` must be a compute pipeline
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_GRAPHICS`,
    `pipeline` must be a graphics pipeline
  * 
    If the [`variableMultisampleRate`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-variableMultisampleRate) feature is not supported, `pipeline`
    is a graphics pipeline, the current subpass [uses no attachments](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-noattachments), and this is not the first call to this function
    with a graphics pipeline after transitioning to the current subpass,
    then the sample count specified by this pipeline must match that set in
    the previous pipeline
  * 
    If
    [VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md)::`variableSampleLocations`
    is `VK_FALSE`, and `pipeline` is a graphics pipeline created
    with a `renderPass` that is not dlink:VK_NULL_HANDLE and with a
    [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md) structure having its
    `sampleLocationsEnable` member set to `VK_TRUE` but without
    `VK_DYNAMIC_STATE_SAMPLE_LOCATIONS_EXT` enabled then the current
    render pass instance must have been begun by specifying a
    [VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md) structure whose
    `pPostSubpassSampleLocations` member contains an element with a
    `subpassIndex` matching the current subpass index and the
    `sampleLocationsInfo` member of that element must match the
    `sampleLocationsInfo` specified in
    [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md) when the pipeline was
    created
  * 
    This command must not be recorded when transform feedback is active
  * 
    If `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_RAY_TRACING_KHR`, the `VkCommandPool`
    that `commandBuffer` was allocated from must support compute
    operations
  * 
    If `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_RAY_TRACING_KHR`, `pipeline` must be a
    ray tracing pipeline
  * 
    If `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_RAY_TRACING_KHR`, `commandBuffer` must
    not be a protected command buffer
  * 
    If the [`pipelineProtectedAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineProtectedAccess) feature is enabled, and
    `commandBuffer` is a protected command buffer, `pipeline` must
    have been created without
    `VK_PIPELINE_CREATE_NO_PROTECTED_ACCESS_BIT`
  * 
    If the [`pipelineProtectedAccess`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineProtectedAccess) feature is enabled, and
    `commandBuffer` is not a protected command buffer, `pipeline`
    must have been created without
    `VK_PIPELINE_CREATE_PROTECTED_ACCESS_ONLY_BIT`
  * 
    `pipeline` must not have been created with
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR` set
  * 
    If `commandBuffer` is a secondary command buffer with
    [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md)::`viewportScissor2D`
    enabled and `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_GRAPHICS`, then the `pipeline` must
    have been created with `VK_DYNAMIC_STATE_VIEWPORT_WITH_COUNT` or
    `VK_DYNAMIC_STATE_VIEWPORT`, and
    `VK_DYNAMIC_STATE_SCISSOR_WITH_COUNT` or
    `VK_DYNAMIC_STATE_SCISSOR` enabled
  * 
    If `commandBuffer` is a secondary command buffer with
    [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md)::`viewportScissor2D`
    enabled and `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_GRAPHICS` and `pipeline` was created
    with [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md) structure and
    its `discardRectangleCount` member is not `0`, or the pipeline was
    created with `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_ENABLE_EXT`
    enabled, then the pipeline must have been created with
    `VK_DYNAMIC_STATE_DISCARD_RECTANGLE_EXT` enabled
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_GRAPHICS` and
    the [`provokingVertexModePerPipeline`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-provokingVertexModePerPipeline) limit is `VK_FALSE`, then the
    pipeline's
    [VkPipelineRasterizationProvokingVertexStateCreateInfoEXT](VkPipelineRasterizationProvokingVertexStateCreateInfoEXT.md)::`provokingVertexMode`
    must be the same as that of any other pipelines previously bound to
    this bind point within the current render pass instance, including any
    pipeline already bound when beginning the render pass instance
  * 
    If `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_SUBPASS_SHADING_HUAWEI`, the
    `VkCommandPool` that `commandBuffer` was allocated from must
    support compute operations
  * 
    If `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_SUBPASS_SHADING_HUAWEI`, `pipeline`
    must be a subpass shading pipeline
  * 
    If `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_DATA_GRAPH_ARM`, the `VkCommandPool`
    that `commandBuffer` was allocated from must have been created for
    a queue family that supports `VK_QUEUE_DATA_GRAPH_BIT_ARM`
  * 
    If `pipelineBindPoint` is
    `VK_PIPELINE_BIND_POINT_DATA_GRAPH_ARM`, `pipeline` must be a
    [data graph pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-pipelines)
  * 
    If `pipeline` is a [data graph pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-pipelines) and the
    [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md) structure used to create it had a
    `VkDataGraphProcessingEngineCreateInfoARM` structure in its
    `pNext` chain that specified any foreign data processing engines,
    then the command pool from which `commandBuffer` was allocated must
    have been created with a [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md) structure that
    had a `VkDataGraphProcessingEngineCreateInfoARM` structure
    specifying a superset of the foreign data graph processing engines
    specified at pipeline creation time in its `pNext` chain
  * 
    If `pipeline` is a [data graph pipeline](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#graphs-pipelines) and the
    [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md) structure used to create it did
    not have a `VkDataGraphProcessingEngineCreateInfoARM` structure in
    its `pNext` chain, then the command pool from which
    `commandBuffer` was allocated must not have been created with a
    [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md) that had a
    `VkDataGraphProcessingEngineCreateInfoARM` structure in its
    `pNext` chain

### Valid Usage (Implicit)
*  `commandBuffer` must be a valid [VkCommandBuffer](VkCommandBuffer.md) handle
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  `pipeline` must be a valid `VkPipeline` handle
*  `commandBuffer` must be in the recording state
*  The `VkCommandPool` that `commandBuffer` was allocated from must support `VK_QUEUE_COMPUTE_BIT`, `VK_QUEUE_DATA_GRAPH_BIT_ARM`, or `VK_QUEUE_GRAPHICS_BIT` operations
*  This command must only be called outside of a video coding scope
*  Both of `commandBuffer`, and `pipeline` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `commandBuffer` must be externally synchronized
* {externsyncprefix} the `VkCommandPool` that `commandBuffer` was allocated from must be externally synchronized

### Command Properties
```text
|Command Buffer Levels|Render Pass Scope|Video Coding Scope|Supported Queue Types|Command Type
|Primary + 
Secondary|Both|Outside|VK_QUEUE_COMPUTE_BIT + 
VK_QUEUE_DATA_GRAPH_BIT_ARM + 
VK_QUEUE_GRAPHICS_BIT|State
```

### Conditional Rendering
vkCmdBindPipeline is not affected by conditional rendering

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), `VkPipeline`, `VkPipelineBindPoint`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCmdBindPipeline).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferInheritanceViewportScissorInfoNV](VkCommandBufferInheritanceViewportScissorInfoNV.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkPhysicalDeviceSampleLocationsPropertiesEXT](VkPhysicalDeviceSampleLocationsPropertiesEXT.md), [VkPipelineDiscardRectangleStateCreateInfoEXT](VkPipelineDiscardRectangleStateCreateInfoEXT.md), [VkPipelineRasterizationProvokingVertexStateCreateInfoEXT](VkPipelineRasterizationProvokingVertexStateCreateInfoEXT.md), [VkPipelineSampleLocationsStateCreateInfoEXT](VkPipelineSampleLocationsStateCreateInfoEXT.md), [VkRenderPassSampleLocationsBeginInfoEXT](VkRenderPassSampleLocationsBeginInfoEXT.md).

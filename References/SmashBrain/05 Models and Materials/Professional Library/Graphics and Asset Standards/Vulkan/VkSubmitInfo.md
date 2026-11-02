---
title: "VkSubmitInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkSubmitInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkSubmitInfo - Structure specifying a queue submit operation

## C Specification

The `VkSubmitInfo` structure is defined as:

WARNING: This functionality is superseded by VkSubmitInfo2. See Legacy Functionality for more information.

```c
typedef struct VkSubmitInfo {
    VkStructureType                sType;
    const void*                    pNext;
    uint32_t                       waitSemaphoreCount;
    const VkSemaphore*             pWaitSemaphores;
    const VkPipelineStageFlags*    pWaitDstStageMask;
    uint32_t                       commandBufferCount;
    const VkCommandBuffer*         pCommandBuffers;
    uint32_t                       signalSemaphoreCount;
    const VkSemaphore*             pSignalSemaphores;
} VkSubmitInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `waitSemaphoreCount` is the number of semaphores upon which to wait
    before executing the command buffers for the batch.
  * `pWaitSemaphores` is a pointer to an array of [VkSemaphore](VkSemaphore.md)
    handles upon which to wait before the command buffers for this batch
    begin execution.
    If semaphores to wait on are provided, they define a
    [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting).
  * `pWaitDstStageMask` is a pointer to an array of pipeline stages at
    which each corresponding semaphore wait will occur.
  * `commandBufferCount` is the number of command buffers to execute in
    the batch.
  * `pCommandBuffers` is a pointer to an array of [VkCommandBuffer](VkCommandBuffer.md)
    handles to execute in the batch.
  * `signalSemaphoreCount` is the number of semaphores to be signaled
    once the commands specified in `pCommandBuffers` have completed
    execution.
  * `pSignalSemaphores` is a pointer to an array of [VkSemaphore](VkSemaphore.md)
    handles which will be signaled when the command buffers for this batch
    have completed execution.
    If semaphores to be signaled are provided, they define a
    [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling).

## Description

The order that command buffers appear in `pCommandBuffers` is used to
determine [submission order](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-order), and thus
all the [implicit ordering guarantees](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-implicit) that
respect it.
Other than these implicit ordering guarantees and any [explicit synchronization primitives](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization), these command buffers may overlap or
otherwise execute out of order.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) of
each [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting) defined
by this structure is limited to operations in stages indicated by the
corresponding element of `pWaitDstStageMask`.

**NOTE**
A common scenario for using `pWaitDstStageMask` with values other than
`VK_PIPELINE_STAGE_ALL_COMMANDS_BIT` is when synchronizing a window
system presentation operation against subsequent command buffers which
render the next frame.
In this case, a presentation image must not be overwritten until the
presentation operation completes, but other pipeline stages can execute
without waiting.
A mask of `VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT` prevents
subsequent color attachment writes from executing until the semaphore
signals.
Some implementations may be able to execute transfer operations and/or
pre-rasterization work before the semaphore is signaled.

If an image layout transition needs to be performed on a presentable image
before it is used in a framebuffer, that can be performed as the first
operation submitted to the queue after acquiring the image, and should not
prevent other work from overlapping with the presentation operation.
For example, a [VkImageMemoryBarrier](VkImageMemoryBarrier.md) could use:

  * `srcStageMask` = `VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT`
  * `srcAccessMask` = 0
  * `dstStageMask` = `VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT`
  * `dstAccessMask` = `VK_ACCESS_COLOR_ATTACHMENT_READ_BIT` |
    `VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT`.
  * `oldLayout` = `VK_IMAGE_LAYOUT_PRESENT_SRC_KHR`
  * `newLayout` = `VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL`

Alternatively, `oldLayout` can be `VK_IMAGE_LAYOUT_UNDEFINED`, if
the image's contents need not be preserved.

This barrier accomplishes a dependency chain between previous presentation
operations and subsequent color attachment output operations, with the
layout transition performed in between, and does not introduce a dependency
between previous work and any
[pre-rasterization shader
stage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-graphics-subsets-pre-rasterization)s.
More precisely, the semaphore signals after the presentation operation
completes, the semaphore wait stalls the
`VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT` stage, and there is a
dependency from that same stage to itself with the layout transition
performed in between.

### Valid Usage

  * 
    If the `geometryShader` feature is not
    enabled, `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_GEOMETRY_SHADER_BIT`
  * 
    If the `tessellationShader` feature
    is not enabled, `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_TESSELLATION_CONTROL_SHADER_BIT` or
    `VK_PIPELINE_STAGE_TESSELLATION_EVALUATION_SHADER_BIT`
  * 
    If the `conditionalRendering`
    feature is not enabled, `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_CONDITIONAL_RENDERING_BIT_EXT`
  * 
    If the `fragmentDensityMap` feature
    is not enabled, `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_DENSITY_PROCESS_BIT_EXT`
  * 
    If the `transformFeedback` feature
    is not enabled, `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_TRANSFORM_FEEDBACK_BIT_EXT`
  * 
    If the `meshShader` feature is not enabled,
    `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_MESH_SHADER_BIT_EXT`
  * 
    If the `taskShader` feature is not enabled,
    `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_TASK_SHADER_BIT_EXT`
  * 
    If neither of the `shadingRateImage`
    or the `attachmentFragmentShadingRate` features are enabled,
    `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_FRAGMENT_SHADING_RATE_ATTACHMENT_BIT_KHR`
  * 
    If the `synchronization2` feature is
    not enabled, `pWaitDstStageMask` must not be `0`
  * 
    If neither the `VK_NV_ray_tracing` extension or the
    `rayTracingPipeline` feature are
    enabled, `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_RAY_TRACING_SHADER_BIT_KHR`
  * 
    If the `accelerationStructure`
    feature is not enabled, `pWaitDstStageMask` must not contain
    `VK_PIPELINE_STAGE_ACCELERATION_STRUCTURE_BUILD_BIT_KHR`

  * 
    Each element of `pCommandBuffers` must not have been allocated with
    `VK_COMMAND_BUFFER_LEVEL_SECONDARY`
  * 
    Each element of `pWaitDstStageMask` must not include
    `VK_PIPELINE_STAGE_HOST_BIT`
  * 
    If any element of `pWaitSemaphores` or `pSignalSemaphores` was
    created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_TIMELINE`, then the `pNext` chain must
    include a [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md) structure
  * 
    If the `pNext` chain of this structure includes a
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md) structure and any element of
    `pWaitSemaphores` was created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_TIMELINE`, then its `waitSemaphoreValueCount`
    member must equal `waitSemaphoreCount`
  * 
    If the `pNext` chain of this structure includes a
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md) structure and any element of
    `pSignalSemaphores` was created with a `VkSemaphoreType` of
    `VK_SEMAPHORE_TYPE_TIMELINE`, then its
    `signalSemaphoreValueCount` member must equal
    `signalSemaphoreCount`
  * 
    For each element of `pSignalSemaphores` created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE` the
    corresponding element of
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md)::`pSignalSemaphoreValues` must
    have a value greater than the current value of the semaphore when the
    [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) is
    executed
  * 
    For each element of `pWaitSemaphores` created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE` the
    corresponding element of
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md)::`pWaitSemaphoreValues` must
    have a value which does not differ from the current value of the
    semaphore or the value of any outstanding semaphore wait or signal
    operation on that semaphore by more than
    [`maxTimelineSemaphoreValueDifference`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxTimelineSemaphoreValueDifference)
  * 
    For each element of `pSignalSemaphores` created with a
    `VkSemaphoreType` of `VK_SEMAPHORE_TYPE_TIMELINE` the
    corresponding element of
    [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md)::`pSignalSemaphoreValues` must
    have a value which does not differ from the current value of the
    semaphore or the value of any outstanding semaphore wait or signal
    operation on that semaphore by more than
    [`maxTimelineSemaphoreValueDifference`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxTimelineSemaphoreValueDifference)
  * 
    If the `pNext` chain of this structure does not include a
    `VkProtectedSubmitInfo` structure with `protectedSubmit` set to
    `VK_TRUE`, then each element of the `pCommandBuffers` array
    must be an unprotected command buffer
  * 
    If the `pNext` chain of this structure includes a
    `VkProtectedSubmitInfo` structure with `protectedSubmit` set to
    `VK_TRUE`, then each element of the `pCommandBuffers` array
    must be a protected command buffer
  * 
    If `pCommandBuffers` contains any [resumed
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), they must be suspended by a render pass
    instance earlier in submission order within `pCommandBuffers`
  * 
    If `pCommandBuffers` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), they must be resumed by a render pass instance
    later in submission order within `pCommandBuffers`
  * 
    If `pCommandBuffers` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), there must be no action or synchronization
    commands executed in a primary or [secondary](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#commandbuffers-secondary) command buffer between that render pass instance and the
    render pass instance that resumes it
  * 
    If `pCommandBuffers` contains any [suspended
    render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension), there must be no render pass instances between
    that render pass instance and the render pass instance that resumes it
  * 
    If the [`variableSampleLocations`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-variableSampleLocations)
    limit is not supported, and any element of `pCommandBuffers`
    contains any [suspended render pass instances](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#renderpass-suspension),
    where a graphics pipeline has been bound, any pipelines bound in the
    render pass instance that resumes it, or any subsequent render pass
    instances that resume from that one and so on, must use the same sample
    locations
  * 
    If the `pNext` chain of this structure includes a
    `VkFrameBoundaryTensorsARM` structure then it must also include a
    [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md) structure
  * 
    If at least one [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md) structure in
    `pCommandBufferInfos` references a `commandBuffer` allocated
    from a pool that was created with a
    `VkDataGraphProcessingEngineCreateInfoARM` structure in the
    `pNext` chain of [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md) that included a
    foreign data graph processing engine in its `pProcessingEngines`
    member, then `pWaitSemaphoreInfos` and `pSignalSemaphoreInfos`
    must only reference `semaphore` objects that were created from
    external handle types reported as supported in a
    `VkQueueFamilyDataGraphProcessingEnginePropertiesARM`::`foreignSemaphoreHandleTypes`
    structure via
    [vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM.md)
    with a `queueFamilyIndex` matching the one the command pool was
    created for, for all the foreign data graph processing engines that were
    part of the `VkDataGraphProcessingEngineCreateInfoARM` used to
    create the command pool

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SUBMIT_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkAmigoProfilingSubmitInfoSEC`, [VkD3D12FenceSubmitInfoKHR](VkD3D12FenceSubmitInfoKHR.md), [VkDeviceGroupSubmitInfo](VkDeviceGroupSubmitInfo.md), [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), `VkFrameBoundaryTensorsARM`, [VkLatencySubmissionPresentIdNV](VkLatencySubmissionPresentIdNV.md), `VkPerformanceQuerySubmitInfoKHR`, `VkProtectedSubmitInfo`, `VkThrottleHintSubmitInfoSEC`, [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md), [VkWin32KeyedMutexAcquireReleaseInfoKHR](VkWin32KeyedMutexAcquireReleaseInfoKHR.md), or [VkWin32KeyedMutexAcquireReleaseInfoNV](VkWin32KeyedMutexAcquireReleaseInfoNV.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `waitSemaphoreCount` is not `0`, `pWaitSemaphores` must be a valid pointer to an array of `waitSemaphoreCount` valid [VkSemaphore](VkSemaphore.md) handles
*  If `waitSemaphoreCount` is not `0`, `pWaitDstStageMask` must be a valid pointer to an array of `waitSemaphoreCount` valid combinations of [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md) values
*  If `commandBufferCount` is not `0`, `pCommandBuffers` must be a valid pointer to an array of `commandBufferCount` valid [VkCommandBuffer](VkCommandBuffer.md) handles
*  If `signalSemaphoreCount` is not `0`, `pSignalSemaphores` must be a valid pointer to an array of `signalSemaphoreCount` valid [VkSemaphore](VkSemaphore.md) handles
*  Each of the elements of `pCommandBuffers`, the elements of `pSignalSemaphores`, and the elements of `pWaitSemaphores` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_VERSION_1_0, [VkCommandBuffer](VkCommandBuffer.md), tlink:VkPipelineStageFlags, [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [vkQueueSubmit](vkQueueSubmit.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSubmitInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBuffer](VkCommandBuffer.md), [VkCommandBufferSubmitInfo](VkCommandBufferSubmitInfo.md), [VkCommandPoolCreateInfo](VkCommandPoolCreateInfo.md), [VkD3D12FenceSubmitInfoKHR](VkD3D12FenceSubmitInfoKHR.md), [VkDeviceGroupSubmitInfo](VkDeviceGroupSubmitInfo.md), [VkFrameBoundaryEXT](VkFrameBoundaryEXT.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkLatencySubmissionPresentIdNV](VkLatencySubmissionPresentIdNV.md), [VkPipelineStageFlagBits](VkPipelineStageFlagBits.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo2](VkSubmitInfo2.md), [VkTimelineSemaphoreSubmitInfo](VkTimelineSemaphoreSubmitInfo.md), [VkWin32KeyedMutexAcquireReleaseInfoKHR](VkWin32KeyedMutexAcquireReleaseInfoKHR.md), [VkWin32KeyedMutexAcquireReleaseInfoNV](VkWin32KeyedMutexAcquireReleaseInfoNV.md), [vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM](vkGetPhysicalDeviceQueueFamilyDataGraphProcessingEnginePropertiesARM.md), [vkQueueSubmit](vkQueueSubmit.md).

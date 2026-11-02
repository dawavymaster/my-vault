---
title: "VkSemaphoreSubmitInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkSemaphoreSubmitInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkSemaphoreSubmitInfo - Structure specifying a semaphore signal or wait operation

## C Specification

The `VkSemaphoreSubmitInfo` structure is defined as:

```c
typedef struct VkSemaphoreSubmitInfo {
    VkStructureType          sType;
    const void*              pNext;
    VkSemaphore              semaphore;
    uint64_t                 value;
    VkPipelineStageFlags2    stageMask;
    uint32_t                 deviceIndex;
} VkSemaphoreSubmitInfo;
```

```c
typedef VkSemaphoreSubmitInfo VkSemaphoreSubmitInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `semaphore` is a [VkSemaphore](VkSemaphore.md) affected by this operation.
  * `value` is
    either the value used to signal `semaphore` or the value waited on
    by `semaphore`, if `semaphore` is a timeline semaphore.
    Otherwise it is
    ignored.
  * `stageMask` is a tlink:VkPipelineStageFlags2 mask of pipeline stages
    which limit the first synchronization scope of a semaphore signal
    operation, or second synchronization scope of a semaphore wait operation
    as described in the [semaphore wait
    operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting) and [semaphore signal
    operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) sections of [the synchronization
    chapter](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization).
  * `deviceIndex` is the index of the device within a device group that
    executes the semaphore wait or signal operation.

## Description

Whether this structure defines a semaphore wait or signal operation is
defined by how it is used.
The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) of
a [semaphore signal operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-signaling) or the
second synchronization scope of a [semaphore wait operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphores-waiting) defined by this structure are limited to
operations in stages indicated by `stageMask`.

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
    If the `device` that `semaphore` was created on is not a device
    group, `deviceIndex` must be `0`
  * 
    If the `device` that `semaphore` was created on is a device
    group, `deviceIndex` must be a valid device index

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_SEMAPHORE_SUBMIT_INFO`
*  `pNext` must be `NULL`
*  `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `stageMask` is not `0`, `stageMask` must be a valid combination of `VkPipelineStageFlagBits2` values

## See Also

reflink:VK_KHR_synchronization2, reflink:VK_VERSION_1_3, tlink:VkPipelineStageFlags2, [VkRenderPassStripeSubmitInfoARM](VkRenderPassStripeSubmitInfoARM.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo2](VkSubmitInfo2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkSemaphoreSubmitInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceOpacityMicromapFeaturesEXT](VkPhysicalDeviceOpacityMicromapFeaturesEXT.md), [VkRenderPassStripeSubmitInfoARM](VkRenderPassStripeSubmitInfoARM.md), [VkSemaphore](VkSemaphore.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo2](VkSubmitInfo2.md).

---
title: "vkGetRayTracingCaptureReplayShaderGroupHandlesKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkGetRayTracingCaptureReplayShaderGroupHandlesKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetRayTracingCaptureReplayShaderGroupHandlesKHR - Query opaque capture replay data for pipeline shader group handles

## C Specification

To query the opaque capture data of shader groups in a ray tracing pipeline,
call:

```c
VkResult vkGetRayTracingCaptureReplayShaderGroupHandlesKHR(
    VkDevice                                    device,
    VkPipeline                                  pipeline,
    uint32_t                                    firstGroup,
    uint32_t                                    groupCount,
    size_t                                      dataSize,
    void*                                       pData);
```

## Parameters

  * `device` is the logical device containing the ray tracing pipeline.
  * `pipeline` is the ray tracing pipeline object containing the
    shaders.
  * `firstGroup` is the index of the first group to retrieve a handle
    for from the [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pGroups`
    array.
  * `groupCount` is the number of shader handles to retrieve.
  * `dataSize` is the size in bytes of the buffer pointed to by
    `pData`.
  * `pData` is a pointer to an application-allocated buffer where the
    results will be written.

## Description

On success, an array of `groupCount` shader handles will be written to
`pData`, with each element being of size
[VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleCaptureReplaySize`.
The first handle written corresponds to the group identified by
`firstGroup`, with subsequent handles corresponding to consecutive
shader groups in the order they appear in the
[VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md)::`pGroups` array.

Once queried, this opaque data can be provided at pipeline creation time
(in a subsequent execution), using
[VkRayTracingShaderGroupCreateInfoKHR](VkRayTracingShaderGroupCreateInfoKHR.md)::`pShaderGroupCaptureReplayHandle`,
as described in [Ray Tracing Capture Replay](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#ray-tracing-capture-replay).

If `pipeline` was created with `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`
and the [pipelineLibraryGroupHandles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineLibraryGroupHandles)
feature is enabled applications can query capture replay group handles from
that pipeline.
The capture replay handle remains bitwise identical for any `pipeline`
which references the pipeline library.
Group indices are assigned as-if the pipeline was created without
`VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`.

### Valid Usage
  * 
    `pipeline` must be a ray tracing pipeline
  * 
    `firstGroup` must be less than the number of shader groups in
    `pipeline`
  * 
    The sum of `firstGroup` and `groupCount` must be less than or
    equal to the number of shader groups in `pipeline`
  * 
    `dataSize` must be at least
    $[VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md)::`shaderGroupHandleCaptureReplaySize`
    {times} `groupCount`$
  * 
    [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md)::`rayTracingPipelineShaderGroupHandleCaptureReplay`
    must be enabled to call this function
  * 
    `pipeline` must have been created with a `flags` that included
    `VK_PIPELINE_CREATE_RAY_TRACING_SHADER_GROUP_HANDLE_CAPTURE_REPLAY_BIT_KHR`
  * 
    If the
    [pipelineLibraryGroupHandles](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-pipelineLibraryGroupHandles)
    feature is not enabled,
    `pipeline` must not have been created with
    `VK_PIPELINE_CREATE_LIBRARY_BIT_KHR`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pipeline` must be a valid `VkPipeline` handle
*  `pData` must be a valid pointer to an array of `dataSize` bytes
*  `dataSize` must be greater than `0`
*  `pipeline` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_KHR_ray_tracing_pipeline, `VkDevice`, `VkPipeline`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetRayTracingCaptureReplayShaderGroupHandlesKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceRayTracingPipelineFeaturesKHR](VkPhysicalDeviceRayTracingPipelineFeaturesKHR.md), [VkPhysicalDeviceRayTracingPipelinePropertiesKHR](VkPhysicalDeviceRayTracingPipelinePropertiesKHR.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkRayTracingShaderGroupCreateInfoKHR](VkRayTracingShaderGroupCreateInfoKHR.md), [VkResult](VkResult.md).

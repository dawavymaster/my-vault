---
title: "vkCreateExecutionGraphPipelinesAMDX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc"
license: "CC-BY-4.0"
---

# vkCreateExecutionGraphPipelinesAMDX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateExecutionGraphPipelinesAMDX - Creates a new execution graph pipeline object

## C Specification

To create execution graph pipelines, call:

```c
VkResult vkCreateExecutionGraphPipelinesAMDX(
    VkDevice                                    device,
    VkPipelineCache                             pipelineCache,
    uint32_t                                    createInfoCount,
    const VkExecutionGraphPipelineCreateInfoAMDX* pCreateInfos,
    const VkAllocationCallbacks*                pAllocator,
    VkPipeline*                                 pPipelines);
```

## Parameters

  * `device` is the logical device that creates the execution graph
    pipelines.
  * `pipelineCache` is either dlink:VK_NULL_HANDLE, indicating that
    pipeline caching is disabled; or the handle of a valid
    [pipeline cache](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-cache) object, in which case use of that
    cache is enabled for the duration of the command.
    The implementation must not access this object outside of the duration
    of this command.
  * `createInfoCount` is the length of the `pCreateInfos` and
    `pPipelines` arrays.
  * `pCreateInfos` is a pointer to an array of
    [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md) structures.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pPipelines` is a pointer to an array of `VkPipeline` handles in
    which the resulting execution graph pipeline objects are returned.

## Description

Pipelines are created and returned as described for [Multiple Pipeline Creation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-multiple).

### Valid Usage
  * 
    The [`shaderEnqueue`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-shaderEnqueue) feature must be
    enabled
  * 
    If the `flags` member of any element of `pCreateInfos` contains
    the `VK_PIPELINE_CREATE_DERIVATIVE_BIT` flag, and the
    `basePipelineIndex` member of that same element is not `-1`,
    `basePipelineIndex` must be less than the index into
    `pCreateInfos` that corresponds to that element
  * 
    If the `flags` member of any element of `pCreateInfos` contains
    the `VK_PIPELINE_CREATE_DERIVATIVE_BIT` flag, the base pipeline
    must have been created with the
    `VK_PIPELINE_CREATE_ALLOW_DERIVATIVES_BIT` flag set
  * 
    If `pipelineCache` was created with
    `VK_PIPELINE_CACHE_CREATE_EXTERNALLY_SYNCHRONIZED_BIT`, host access
    to `pipelineCache` must be
    [externally synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-threadingbehavior)

  * 
    If [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` is not `0` for any
    element of `pCreateInfos`, `pipelineCache` must be
    dlink:VK_NULL_HANDLE
  * 
    If a `VkPipelineCreateFlags2CreateInfoKHR` structure with the
    `VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR` flag set is included in
    the `pNext` chain of any element of `pCreateInfos`,
    `pipelineCache` must be dlink:VK_NULL_HANDLE
  * 
    If [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` is not `0` for any
    element of `pCreateInfos`,
    `VK_PIPELINE_CREATION_FEEDBACK_APPLICATION_PIPELINE_CACHE_HIT_BIT`
    must not be set in the `flags` of that element
  * 
    If [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` is not `0` for any
    element of `pCreateInfos`,
    `VK_PIPELINE_CREATION_FEEDBACK_BASE_PIPELINE_ACCELERATION_BIT` must
    not be set in the `flags` of that element
  * 
    If [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md)::`binaryCount` is not `0` for any
    element of `pCreateInfos`,
    `VK_PIPELINE_CREATE_FAIL_ON_PIPELINE_COMPILE_REQUIRED_BIT_EXT` must
    not be set in the `flags` of that element
  * 
    If any element of `pCreateInfos` sets
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT` and includes embedded
    sampler mappings, there must be less than
    $(`maxSamplerAllocationCount`
    {minus} (`minSamplerHeapReservedRangeWithEmbedded` /
    `samplerDescriptorSize`))$
    `VkSampler` objects currently created on the device
  * 
    If any element of `pCreateInfos` sets
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT` and includes embedded
    sampler mappings, this command must not cause the total number of
    unique embedded samplers in pipelines
and shaders
    on this device to exceed `maxDescriptorHeapEmbeddedSamplers`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `pipelineCache` is not dlink:VK_NULL_HANDLE, `pipelineCache` must be a valid [VkPipelineCache](VkPipelineCache.md) handle
*  `pCreateInfos` must be a valid pointer to an array of `createInfoCount` valid [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md) structures
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pPipelines` must be a valid pointer to an array of `createInfoCount` `VkPipeline` handles
*  `createInfoCount` must be greater than `0`
*  If `pipelineCache` is a valid handle, it must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_PIPELINE_COMPILE_REQUIRED_EXT`
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_AMDX_shader_enqueue, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md), `VkPipeline`, [VkPipelineCache](VkPipelineCache.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateExecutionGraphPipelinesAMDX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkExecutionGraphPipelineCreateInfoAMDX](VkExecutionGraphPipelineCreateInfoAMDX.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineCache](VkPipelineCache.md), [VkResult](VkResult.md).

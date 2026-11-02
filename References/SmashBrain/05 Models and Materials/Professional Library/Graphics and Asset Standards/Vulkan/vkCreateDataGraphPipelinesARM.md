---
title: "vkCreateDataGraphPipelinesARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkCreateDataGraphPipelinesARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateDataGraphPipelinesARM - Create data graph pipeline objects

## C Specification

To create data graph pipelines, call:

```c
VkResult vkCreateDataGraphPipelinesARM(
    VkDevice                                    device,
    VkDeferredOperationKHR                      deferredOperation,
    VkPipelineCache                             pipelineCache,
    uint32_t                                    createInfoCount,
    const VkDataGraphPipelineCreateInfoARM*     pCreateInfos,
    const VkAllocationCallbacks*                pAllocator,
    VkPipeline*                                 pPipelines);
```

## Parameters

  * `device` is the logical device that creates the data graph
    pipelines.
  * `deferredOperation` is dlink:VK_NULL_HANDLE or the handle of a valid
    `VkDeferredOperationKHR` [request deferral](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#deferred-host-operations-requesting) object for this command.
  * `pipelineCache` is either dlink:VK_NULL_HANDLE, indicating that
    pipeline caching is disabled; or the handle of a valid
    [pipeline cache](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-cache) object, in which case use of that
    cache is enabled for the duration of the command.
  * `createInfoCount` is the length of the `pCreateInfos` and
    `pPipelines` arrays.
  * `pCreateInfos` is a pointer to an array of
    [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md) structures.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pPipelines` is a pointer to an array of `VkPipeline` handles in
    which the resulting data graph pipelines objects are returned.

## Description

The implementation will create a pipeline in each element of
`pPipelines` from the corresponding element of `pCreateInfos`.
If the creation of any pipeline fails, that pipeline will be set to
dlink:VK_NULL_HANDLE.

### Valid Usage
  * 
    The [`dataGraph`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraph) feature must be enabled
  * 
    `device` must support at least one queue family with the
    `VK_QUEUE_DATA_GRAPH_BIT_ARM` capability
  * 
    `deferredOperation` must be dlink:VK_NULL_HANDLE
  * 
    If `deferredOperation` is not dlink:VK_NULL_HANDLE, the `flags`
    member of elements of `pCreateInfos` must not include
    `VK_PIPELINE_CREATE_EARLY_RETURN_ON_FAILURE_BIT`
  * 
    If at least one of the [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md) includes a
    [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md) structure in its
    `pNext` chain then `pipelineCache` must not be
    dlink:VK_NULL_HANDLE
  * 
    If `pipelineCache` was created with
    `VK_PIPELINE_CACHE_CREATE_EXTERNALLY_SYNCHRONIZED_BIT`, host access
    to `pipelineCache` must be
    [externally synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-threadingbehavior)

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  If `deferredOperation` is not dlink:VK_NULL_HANDLE, `deferredOperation` must be a valid `VkDeferredOperationKHR` handle
*  If `pipelineCache` is not dlink:VK_NULL_HANDLE, `pipelineCache` must be a valid [VkPipelineCache](VkPipelineCache.md) handle
*  `pCreateInfos` must be a valid pointer to an array of `createInfoCount` valid [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md) structures
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pPipelines` must be a valid pointer to an array of `createInfoCount` `VkPipeline` handles
*  The device must have been created with at least `1` queue
*  `createInfoCount` must be greater than `0`
*  If `deferredOperation` is a valid handle, it must have been created, allocated, or retrieved from `device`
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

reflink:VK_ARM_data_graph, [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), `VkDeferredOperationKHR`, `VkDevice`, `VkPipeline`, [VkPipelineCache](VkPipelineCache.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateDataGraphPipelinesARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkDataGraphPipelineIdentifierCreateInfoARM](VkDataGraphPipelineIdentifierCreateInfoARM.md), [VkPipelineCache](VkPipelineCache.md), [VkResult](VkResult.md).

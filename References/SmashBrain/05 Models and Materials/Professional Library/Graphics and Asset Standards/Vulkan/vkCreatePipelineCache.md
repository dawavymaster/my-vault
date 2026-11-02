---
title: "vkCreatePipelineCache"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# vkCreatePipelineCache

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreatePipelineCache - Creates a new pipeline cache

## C Specification

To create pipeline cache objects, call:

```c
VkResult vkCreatePipelineCache(
    VkDevice                                    device,
    const VkPipelineCacheCreateInfo*            pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkPipelineCache*                            pPipelineCache);
```

## Parameters

  * `device` is the logical device that creates the pipeline cache
    object.
  * `pCreateInfo` is a pointer to a [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md)
    structure containing initial parameters for the pipeline cache object.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pPipelineCache` is a pointer to a [VkPipelineCache](VkPipelineCache.md) handle in
    which the resulting pipeline cache object is returned.

## Description

**NOTE**
Applications can track and manage the total host memory size of a pipeline
cache object using the `pAllocator`.
Applications can limit the amount of data retrieved from a pipeline cache
object in [vkGetPipelineCacheData](vkGetPipelineCacheData.md).
Implementations should not internally limit the total number of entries
added to a pipeline cache object or the total host memory consumed.

Once created, a pipeline cache can be passed to the
[vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md),
[vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md),
[vkCreateRayTracingPipelinesNV](vkCreateRayTracingPipelinesNV.md),
[vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md),
and [vkCreateComputePipelines](vkCreateComputePipelines.md) commands.
If the pipeline cache passed into these commands is not
dlink:VK_NULL_HANDLE, the implementation will query it for possible reuse
opportunities and update it with new content.
The use of the pipeline cache object in these commands is internally
synchronized, and the same pipeline cache object can be used in multiple
threads simultaneously.

If `flags` of `pCreateInfo` includes
`VK_PIPELINE_CACHE_CREATE_EXTERNALLY_SYNCHRONIZED_BIT`, all commands
that modify the returned pipeline cache object must be
[externally synchronized](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#fundamentals-threadingbehavior).

**NOTE**
Implementations should make every effort to limit any critical sections to
the actual accesses to the cache, which is expected to be significantly
shorter than the duration of the `vkCreate`*Pipelines commands.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pPipelineCache` must be a valid pointer to a [VkPipelineCache](VkPipelineCache.md) handle

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, [VkPipelineCache](VkPipelineCache.md), [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreatePipelineCache).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkPipelineCache](VkPipelineCache.md), [VkPipelineCacheCreateInfo](VkPipelineCacheCreateInfo.md), [VkResult](VkResult.md), [vkCreateComputePipelines](vkCreateComputePipelines.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md), [vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md), [vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md), [vkCreateRayTracingPipelinesNV](vkCreateRayTracingPipelinesNV.md), [vkGetPipelineCacheData](vkGetPipelineCacheData.md).

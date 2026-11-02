---
title: "VkPipelineCache"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineCache

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineCache - Opaque handle to a pipeline cache object

## C Specification

Pipeline cache objects allow the result of pipeline construction to be
reused between pipelines and between runs of an application.
Reuse between pipelines is achieved by passing the same pipeline cache
object when creating multiple related pipelines.
Reuse across runs of an application is achieved by retrieving pipeline cache
contents in one run of an application, saving the contents, and using them
to preinitialize a pipeline cache on a subsequent run.
The contents of the pipeline cache objects are managed by the
implementation.
Applications can manage the host memory consumed by a pipeline cache object
and control the amount of data retrieved from a pipeline cache object.

Pipeline cache objects are represented by `VkPipelineCache` handles:

```c
VK_DEFINE_NON_DISPATCHABLE_HANDLE(VkPipelineCache)

```

## See Also

dlink:VK_DEFINE_NON_DISPATCHABLE_HANDLE, reflink:VK_VERSION_1_0, [vkCreateComputePipelines](vkCreateComputePipelines.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md), [vkCreateExecutionGraphPipelinesAMDX](vkCreateExecutionGraphPipelinesAMDX.md), [vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md), [vkCreatePipelineCache](vkCreatePipelineCache.md), [vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md), [vkCreateRayTracingPipelinesNV](vkCreateRayTracingPipelinesNV.md), `vkDestroyPipelineCache`, [vkGetPipelineCacheData](vkGetPipelineCacheData.md), [vkMergePipelineCaches](vkMergePipelineCaches.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineCache).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkCreateComputePipelines](vkCreateComputePipelines.md), [vkCreateDataGraphPipelinesARM](vkCreateDataGraphPipelinesARM.md), [vkCreateExecutionGraphPipelinesAMDX](vkCreateExecutionGraphPipelinesAMDX.md), [vkCreateGraphicsPipelines](vkCreateGraphicsPipelines.md), [vkCreatePipelineCache](vkCreatePipelineCache.md), [vkCreateRayTracingPipelinesKHR](vkCreateRayTracingPipelinesKHR.md), [vkCreateRayTracingPipelinesNV](vkCreateRayTracingPipelinesNV.md), [vkGetPipelineCacheData](vkGetPipelineCacheData.md), [vkMergePipelineCaches](vkMergePipelineCaches.md).

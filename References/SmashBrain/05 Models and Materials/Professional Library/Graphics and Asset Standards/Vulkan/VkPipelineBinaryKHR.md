---
title: "VkPipelineBinaryKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineBinaryKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineBinaryKHR - Opaque handle to a pipeline binary object

## C Specification

Pipeline binary objects allow the result of pipeline construction to be
reused between pipelines and between runs of an application.
Reuse is achieved by extracting pipeline binaries from a `VkPipeline`
object, associating them with a corresponding [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md)
and then adding a [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md) to the `pNext` chain of
any stext:Vk*PipelineCreateInfo when creating a pipeline.
Pipeline binaries can be reused between runs by extracting
`VkPipelineBinaryDataKHR` from `VkPipelineBinaryKHR` objects, saving
the contents, and then using them to create a `VkPipelineBinaryKHR`
object on subsequent runs.

When creating a pipeline that includes [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md) in the
`pNext` chain, or has the
`VK_PIPELINE_CREATE_2_CAPTURE_DATA_BIT_KHR` flag set, the use of
[VkPipelineCache](VkPipelineCache.md) objects is not allowed.

Pipeline binary objects are represented by `VkPipelineBinaryKHR`
handles:

```c
VK_DEFINE_NON_DISPATCHABLE_HANDLE(VkPipelineBinaryKHR)

```

## See Also

dlink:VK_DEFINE_NON_DISPATCHABLE_HANDLE, reflink:VK_KHR_pipeline_binary, `VkPipelineBinaryDataInfoKHR`, [VkPipelineBinaryHandlesInfoKHR](VkPipelineBinaryHandlesInfoKHR.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), `vkDestroyPipelineBinaryKHR`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineBinaryKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineBinaryHandlesInfoKHR](VkPipelineBinaryHandlesInfoKHR.md), [VkPipelineBinaryInfoKHR](VkPipelineBinaryInfoKHR.md), [VkPipelineBinaryKeyKHR](VkPipelineBinaryKeyKHR.md), [VkPipelineCache](VkPipelineCache.md).

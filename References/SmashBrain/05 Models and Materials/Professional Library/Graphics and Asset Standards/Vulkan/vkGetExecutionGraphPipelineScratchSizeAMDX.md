---
title: "vkGetExecutionGraphPipelineScratchSizeAMDX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc"
license: "CC-BY-4.0"
---

# vkGetExecutionGraphPipelineScratchSizeAMDX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetExecutionGraphPipelineScratchSizeAMDX - Query scratch space required to dispatch an execution graph

## C Specification

To query the scratch space required to dispatch an execution graph, call:

```c
VkResult vkGetExecutionGraphPipelineScratchSizeAMDX(
    VkDevice                                    device,
    VkPipeline                                  executionGraph,
    VkExecutionGraphPipelineScratchSizeAMDX*    pSizeInfo);
```

## Parameters

  * `device` is the logical device that `executionGraph` was created
    on.
  * `executionGraph` is the execution graph pipeline to query the
    scratch space for.
  * `pSizeInfo` is a pointer to a
    [VkExecutionGraphPipelineScratchSizeAMDX](VkExecutionGraphPipelineScratchSizeAMDX.md) structure that will
    contain the required scratch size.

## Description

After this function returns, information about the scratch space required
will be returned in `pSizeInfo`.

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `executionGraph` must be a valid `VkPipeline` handle
*  `pSizeInfo` must be a valid pointer to a [VkExecutionGraphPipelineScratchSizeAMDX](VkExecutionGraphPipelineScratchSizeAMDX.md) structure
*  `executionGraph` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_AMDX_shader_enqueue, `VkDevice`, [VkExecutionGraphPipelineScratchSizeAMDX](VkExecutionGraphPipelineScratchSizeAMDX.md), `VkPipeline`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetExecutionGraphPipelineScratchSizeAMDX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExecutionGraphPipelineScratchSizeAMDX](VkExecutionGraphPipelineScratchSizeAMDX.md), [VkResult](VkResult.md).

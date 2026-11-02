---
title: "vkGetExecutionGraphPipelineNodeIndexAMDX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc"
license: "CC-BY-4.0"
---

# vkGetExecutionGraphPipelineNodeIndexAMDX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetExecutionGraphPipelineNodeIndexAMDX - Query internal id of a node in an execution graph

## C Specification

To query the internal node index for a particular node in an execution
graph, call:

```c
VkResult vkGetExecutionGraphPipelineNodeIndexAMDX(
    VkDevice                                    device,
    VkPipeline                                  executionGraph,
    const VkPipelineShaderStageNodeCreateInfoAMDX* pNodeInfo,
    uint32_t*                                   pNodeIndex);
```

## Parameters

  * `device` is the logical device that `executionGraph` was created
    on.
  * `executionGraph` is the execution graph pipeline to query the
    internal node index for.
  * `pNodeInfo` is a pointer to a
    [VkPipelineShaderStageNodeCreateInfoAMDX](VkPipelineShaderStageNodeCreateInfoAMDX.md) structure identifying the
    name and index of the node to query.
  * `pNodeIndex` is the returned internal node index of the identified
    node.

## Description

Once this function returns, the contents of `pNodeIndex` contain the
internal node index of the identified node.

### Valid Usage
  * 
    `pNodeInfo`->pName must not be `NULL`
  * 
    `pNodeInfo`->index must not be `VK_SHADER_INDEX_UNUSED_AMDX`
  * 
    There must be a node in `executionGraph` with a shader name and
    index equal to `pNodeInfo`->pName and `pNodeInfo`->index

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `executionGraph` must be a valid `VkPipeline` handle
*  `pNodeInfo` must be a valid pointer to a valid [VkPipelineShaderStageNodeCreateInfoAMDX](VkPipelineShaderStageNodeCreateInfoAMDX.md) structure
*  `pNodeIndex` must be a valid pointer to a `uint32_t` value
*  `executionGraph` must have been created, allocated, or retrieved from `device`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_AMDX_shader_enqueue, `VkDevice`, `VkPipeline`, [VkPipelineShaderStageNodeCreateInfoAMDX](VkPipelineShaderStageNodeCreateInfoAMDX.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetExecutionGraphPipelineNodeIndexAMDX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineShaderStageNodeCreateInfoAMDX](VkPipelineShaderStageNodeCreateInfoAMDX.md), [VkResult](VkResult.md).

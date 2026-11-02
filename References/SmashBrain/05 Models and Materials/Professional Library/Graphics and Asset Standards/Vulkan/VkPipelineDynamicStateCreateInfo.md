---
title: "VkPipelineDynamicStateCreateInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkPipelineDynamicStateCreateInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineDynamicStateCreateInfo - Structure specifying parameters of a newly created pipeline dynamic state

## C Specification

The `VkPipelineDynamicStateCreateInfo` structure is defined as:

```c
typedef struct VkPipelineDynamicStateCreateInfo {
    VkStructureType                      sType;
    const void*                          pNext;
    VkPipelineDynamicStateCreateFlags    flags;
    uint32_t                             dynamicStateCount;
    const VkDynamicState*                pDynamicStates;
} VkPipelineDynamicStateCreateInfo;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is reserved for future use.
  * `dynamicStateCount` is the number of elements in the
    `pDynamicStates` array.
  * `pDynamicStates` is a pointer to an array of [VkDynamicState](VkDynamicState.md)
    values specifying which pieces of pipeline state will use the values
    from dynamic state commands rather than from pipeline state creation
    information.

## Description

### Valid Usage
  * 
    Each element of `pDynamicStates` must be unique

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_DYNAMIC_STATE_CREATE_INFO`
*  `pNext` must be `NULL`
*  `flags` must be `0`
*  If `dynamicStateCount` is not `0`, `pDynamicStates` must be a valid pointer to an array of `dynamicStateCount` valid [VkDynamicState](VkDynamicState.md) values

## See Also

reflink:VK_VERSION_1_0, [VkDynamicState](VkDynamicState.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), tlink:VkPipelineDynamicStateCreateFlags, [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineDynamicStateCreateInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDynamicState](VkDynamicState.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkRayTracingPipelineCreateInfoKHR](VkRayTracingPipelineCreateInfoKHR.md), [VkStructureType](VkStructureType.md).

---
title: "VkDataGraphPipelineSessionMemoryRequirementsInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineSessionMemoryRequirementsInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineSessionMemoryRequirementsInfoARM - Structure specifying parameters to query the memory requirements of a data graph pipeline session

## C Specification

The `VkDataGraphPipelineSessionMemoryRequirementsInfoARM` structure is
defined as:

```c
typedef struct VkDataGraphPipelineSessionMemoryRequirementsInfoARM {
    VkStructureType                           sType;
    const void*                               pNext;
    VkDataGraphPipelineSessionARM             session;
    VkDataGraphPipelineSessionBindPointARM    bindPoint;
    uint32_t                                  objectIndex;
} VkDataGraphPipelineSessionMemoryRequirementsInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `session` is the data graph pipeline session to query.
  * `bindPoint` is the bind point of a data graph pipeline session for
    which memory requirements are being queried.
  * `objectIndex` is the index of the object whose memory requirements
    are being queried.

## Description

### Valid Usage
  * 
    `objectIndex` must be less than the number of objects returned by
    [vkGetDataGraphPipelineSessionBindPointRequirementsARM](vkGetDataGraphPipelineSessionBindPointRequirementsARM.md) via
    `VkDataGraphPipelineSessionBindPointRequirementARM`::`numObjects`
    with
    `VkDataGraphPipelineSessionMemoryRequirementsInfoARM`::`bindPoint`
    equal to `bindPoint`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SESSION_MEMORY_REQUIREMENTS_INFO_ARM`
*  `pNext` must be `NULL`
*  `session` must be a valid `VkDataGraphPipelineSessionARM` handle
*  `bindPoint` must be a valid `VkDataGraphPipelineSessionBindPointARM` value

## See Also

reflink:VK_ARM_data_graph, `VkDataGraphPipelineSessionARM`, `VkDataGraphPipelineSessionBindPointARM`, [VkStructureType](VkStructureType.md), [vkGetDataGraphPipelineSessionMemoryRequirementsARM](vkGetDataGraphPipelineSessionMemoryRequirementsARM.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineSessionMemoryRequirementsInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetDataGraphPipelineSessionBindPointRequirementsARM](vkGetDataGraphPipelineSessionBindPointRequirementsARM.md), [vkGetDataGraphPipelineSessionMemoryRequirementsARM](vkGetDataGraphPipelineSessionMemoryRequirementsARM.md).

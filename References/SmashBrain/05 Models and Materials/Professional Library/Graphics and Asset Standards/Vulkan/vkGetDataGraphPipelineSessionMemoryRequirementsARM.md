---
title: "vkGetDataGraphPipelineSessionMemoryRequirementsARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# vkGetDataGraphPipelineSessionMemoryRequirementsARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkGetDataGraphPipelineSessionMemoryRequirementsARM - Get the memory requirements of a data graph pipeline session

## C Specification

To determine the memory requirements for a data graph pipeline session,
call:

```c
void vkGetDataGraphPipelineSessionMemoryRequirementsARM(
    VkDevice                                    device,
    const VkDataGraphPipelineSessionMemoryRequirementsInfoARM* pInfo,
    VkMemoryRequirements2*                      pMemoryRequirements);
```

## Parameters

  * `device` is the logical device that owns the data graph pipeline
    session.
  * `pInfo` is a pointer to a
    [VkDataGraphPipelineSessionMemoryRequirementsInfoARM](VkDataGraphPipelineSessionMemoryRequirementsInfoARM.md) structure
    containing parameters for the memory requirements query.
  * `pMemoryRequirements` is a pointer to a `VkMemoryRequirements2`
    structure in which the memory requirements of the data graph pipeline
    session object are returned.

## Description

### Valid Usage
  * 
    The `session` member of `pInfo` must have been created with
    `device`
  * 
    The `bindPoint` member of `pInfo` must have been returned as
    part of a `VkDataGraphPipelineSessionBindPointRequirementARM` whose
    `bindPointType` member is
    `VK_DATA_GRAPH_PIPELINE_SESSION_BIND_POINT_TYPE_MEMORY_ARM` by a
    prior call to
    [vkGetDataGraphPipelineSessionBindPointRequirementsARM](vkGetDataGraphPipelineSessionBindPointRequirementsARM.md) for the
    `session` member of `pInfo`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pInfo` must be a valid pointer to a valid [VkDataGraphPipelineSessionMemoryRequirementsInfoARM](VkDataGraphPipelineSessionMemoryRequirementsInfoARM.md) structure
*  `pMemoryRequirements` must be a valid pointer to a `VkMemoryRequirements2` structure

## See Also

reflink:VK_ARM_data_graph, [VkDataGraphPipelineSessionMemoryRequirementsInfoARM](VkDataGraphPipelineSessionMemoryRequirementsInfoARM.md), `VkDevice`, `VkMemoryRequirements2`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkGetDataGraphPipelineSessionMemoryRequirementsARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineSessionMemoryRequirementsInfoARM](VkDataGraphPipelineSessionMemoryRequirementsInfoARM.md), [vkGetDataGraphPipelineSessionBindPointRequirementsARM](vkGetDataGraphPipelineSessionBindPointRequirementsARM.md).

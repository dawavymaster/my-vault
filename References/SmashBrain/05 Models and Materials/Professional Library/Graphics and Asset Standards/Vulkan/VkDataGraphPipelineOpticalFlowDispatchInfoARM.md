---
title: "VkDataGraphPipelineOpticalFlowDispatchInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineOpticalFlowDispatchInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineOpticalFlowDispatchInfoARM - Structure specifying parameters of an optical flow vector calculation

## C Specification

The `VkDataGraphPipelineOpticalFlowDispatchInfoARM` structure is defined
as:

```c
typedef struct VkDataGraphPipelineOpticalFlowDispatchInfoARM {
    VkStructureType                          sType;
    void*                                    pNext;
    VkDataGraphOpticalFlowExecuteFlagsARM    flags;
    uint32_t                                 meanFlowL1NormHint;
} VkDataGraphPipelineOpticalFlowDispatchInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` are the tlink:VkDataGraphOpticalFlowExecuteFlagsARM used for
    this command.
  * `meanFlowL1NormHint` is an integer used to hint to the
    implementation that the mean L1 norm of flow vectors is expected to be
    centered around this value (in number of pixels of the input image).
    The implementation may use this value to influence how flow vectors are
    computed.
    Different values may result in different flow vectors and will affect
    the cost of computing the flow vectors.
    A value of 0 means that the application does not wish to provide a hint.

## Description

### Valid Usage
  * 
    `meanFlowL1NormHint`, when different from 0, must be less than or
    equal to the maximum of the width or height of the input image provided
    at pipeline creation time via
    [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md)::`width` or
    [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md)::`height`,
    respectively
### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_OPTICAL_FLOW_DISPATCH_INFO_ARM`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkDataGraphOpticalFlowExecuteFlagBitsARM](VkDataGraphOpticalFlowExecuteFlagBitsARM.md) values

### Structure Chaining
Extends the structure::
  * `VkDataGraphPipelineDispatchInfoARM`

## See Also

reflink:VK_ARM_data_graph_optical_flow, tlink:VkDataGraphOpticalFlowExecuteFlagsARM, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineOpticalFlowDispatchInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphOpticalFlowExecuteFlagBitsARM](VkDataGraphOpticalFlowExecuteFlagBitsARM.md), [VkDataGraphPipelineOpticalFlowCreateInfoARM](VkDataGraphPipelineOpticalFlowCreateInfoARM.md), [VkStructureType](VkStructureType.md).

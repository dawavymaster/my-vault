---
title: "VkDataGraphPipelineSingleNodeConnectionARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineSingleNodeConnectionARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineSingleNodeConnectionARM - Structure describing a single connection between a data graph node and the pipeline layout of a graph pipeline

## C Specification

The `VkDataGraphPipelineSingleNodeConnectionARM` structure is defined
as:

```c
typedef struct VkDataGraphPipelineSingleNodeConnectionARM {
    VkStructureType                             sType;
    void*                                       pNext;
    uint32_t                                    set;
    uint32_t                                    binding;
    VkDataGraphPipelineNodeConnectionTypeARM    connection;
} VkDataGraphPipelineSingleNodeConnectionARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `set` is the descriptor set number of the graph pipeline layout
    resource to be connected to this connection point.
  * `binding` is the binding number of the graph pipeline layout
    resource to be connected to this connection point.
  * `connection` is a `VkDataGraphPipelineNodeConnectionTypeARM`
    specifying the connection point to link to a graph pipeline layout
    resource.

## Description

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SINGLE_NODE_CONNECTION_ARM`
*  `pNext` must be `NULL`
*  `connection` must be a valid `VkDataGraphPipelineNodeConnectionTypeARM` value

## See Also

reflink:VK_ARM_data_graph_optical_flow, `VkDataGraphPipelineNodeConnectionTypeARM`, `VkDataGraphPipelineSingleNodeCreateInfoARM`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineSingleNodeConnectionARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md).

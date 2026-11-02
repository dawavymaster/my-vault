---
title: "VkDataGraphPipelineResourceInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineResourceInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineResourceInfoARM - Structure specifying parameters of a data graph pipeline resource

## C Specification

The `VkDataGraphPipelineResourceInfoARM` structure is defined as:

```c
typedef struct VkDataGraphPipelineResourceInfoARM {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           descriptorSet;
    uint32_t           binding;
    uint32_t           arrayElement;
} VkDataGraphPipelineResourceInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `descriptorSet` is the descriptor set number of the resource being
    described.
  * `binding` is the binding number of the resource being described.
  * `arrayElement` is the element in the resource array if
    `descriptorSet` and `binding` identify an array of resources or
    `0` otherwise.

## Description

### Valid Usage
  * 
    If the `pNext` chain of this structure includes a
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md) structure, then its `usage` must
    contain `VK_TENSOR_USAGE_DATA_GRAPH_BIT_ARM`
  * 
    If `descriptorSet` and `binding` identify an image resource or
    an array of image resources, then a
    `VkDataGraphPipelineResourceInfoImageLayoutARM` structure must be
    included in the `pNext` chain
    , unless the [`unifiedImageLayouts`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-unifiedImageLayouts)
    feature is enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_RESOURCE_INFO_ARM`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkDataGraphPipelineResourceInfoImageLayoutARM` or [VkTensorDescriptionARM](VkTensorDescriptionARM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique

## See Also

reflink:VK_ARM_data_graph, [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineResourceInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkStructureType](VkStructureType.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md).

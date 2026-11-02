---
title: "VkDataGraphPipelineConstantARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineConstantARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineConstantARM - Structure specifying parameters of a data graph pipeline constant

## C Specification

The `VkDataGraphPipelineConstantARM` structure is defined as:

```c
typedef struct VkDataGraphPipelineConstantARM {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           id;
    const void*        pConstantData;
} VkDataGraphPipelineConstantARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is a pointer to a structure extending this structure.
  * `id` is the unique identifier of the graph constant this structure
    describes.
  * `pConstantData` is a pointer to the data for this graph constant.

## Description

The size and layout of the data pointed to by `pConstantData` is
specified by a specific structure in the `pNext` chain for each type of
graph constant.

For graph constants of tensor type, the layout of the data is specified by a
[VkTensorDescriptionARM](VkTensorDescriptionARM.md) structure.
The data must be laid out according to the following members of this
structure:

  * [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`tiling`
  * [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`format`
  * [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount`
  * [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`
  * [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pStrides`

The presence of a
[VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)
structure in the `pNext` chain has no impact on the expected layout of
the data pointed to by `pConstantData`.

### Valid Usage
  * 
    If the `pNext` chain of this structure includes one or more
    [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)
    structures then it must also include a [VkTensorDescriptionARM](VkTensorDescriptionARM.md)
    structure
  * 
    If the `pNext` chain of this structure includes one or more
    [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)
    structures then, for each structure,
    [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)::`dimension`
    must be less than [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`dimensionCount`
  * 
    If the `pNext` chain of this structure includes a
    [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)
    structure then, for each structure,
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md)::`pDimensions`[[VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)::`dimension`]
    must be a multiple of
    [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)::`groupSize`
  * 
    If the `pNext` chain of this structure includes multiple
    [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)
    structures then no two structures may have their
    [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)::`dimension`
    member set to the same value
  * 
    If the `pNext` chain of this structure includes a
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md) structure, then its `usage` member
    must contain `VK_TENSOR_USAGE_DATA_GRAPH_BIT_ARM`
  * 
    If the `pNext` chain of this structure includes a
    [VkTensorDescriptionARM](VkTensorDescriptionARM.md) structure, then its `tiling` member
    must be `VK_TENSOR_TILING_LINEAR_ARM`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_CONSTANT_ARM`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md) or [VkTensorDescriptionARM](VkTensorDescriptionARM.md)
*  The `sType` value of each structure in the `pNext` chain must be unique, with the exception of structures of type [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md)
*  `pConstantData` must be a pointer value

## See Also

reflink:VK_ARM_data_graph, [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineConstantARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM](VkDataGraphPipelineConstantTensorSemiStructuredSparsityInfoARM.md), [VkDataGraphPipelineShaderModuleCreateInfoARM](VkDataGraphPipelineShaderModuleCreateInfoARM.md), [VkStructureType](VkStructureType.md), [VkTensorDescriptionARM](VkTensorDescriptionARM.md).

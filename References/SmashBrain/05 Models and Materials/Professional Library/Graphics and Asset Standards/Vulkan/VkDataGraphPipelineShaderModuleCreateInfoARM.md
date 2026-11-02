---
title: "VkDataGraphPipelineShaderModuleCreateInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkDataGraphPipelineShaderModuleCreateInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDataGraphPipelineShaderModuleCreateInfoARM - Structure specifying shader module parameters of a newly created data graph pipeline

## C Specification

The `VkDataGraphPipelineShaderModuleCreateInfoARM` structure is defined
as:

```c
typedef struct VkDataGraphPipelineShaderModuleCreateInfoARM {
    VkStructureType                          sType;
    const void*                              pNext;
    VkShaderModule                           module;
    const char*                              pName;
    const VkSpecializationInfo*              pSpecializationInfo;
    uint32_t                                 constantCount;
    const VkDataGraphPipelineConstantARM*    pConstants;
} VkDataGraphPipelineShaderModuleCreateInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `module` is optionally a `VkShaderModule` object containing the
    description of the graph.
  * `pName` is a pointer to a null-terminated UTF-8 string specifying
    the graph entry point name for this pipeline.
  * `pSpecializationInfo` is a pointer to a `VkSpecializationInfo`
    structure as described in
    [Specialization Constants](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#pipelines-specialization-constants), or
    `NULL`.
  * `constantCount` is the length of the `pConstants` array.
  * `pConstants` is a pointer to an array of
    [VkDataGraphPipelineConstantARM](VkDataGraphPipelineConstantARM.md) structures.

## Description

If `module` is not dlink:VK_NULL_HANDLE, the pipeline's graph is defined
by `module`.
If `module` is dlink:VK_NULL_HANDLE, the pipeline's graph is defined by
the chained [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md).

### Valid Usage
  * 
    If the [`dataGraphSpecializationConstants`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dataGraphSpecializationConstants) feature is not enabled then
    `pSpecializationInfo` must be `NULL` and `module` must not
    contain any `OpSpec`* instructions
  * 
    `pName` must be the name of an `OpGraphEntryPointARM` in
    `module`
  * 
    If the `pNext` chain includes a [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md)
    structure, then `module` must be dlink:VK_NULL_HANDLE
  * 
    If the `pNext` chain does not include a
    [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md) structure, then `module` must be a
    valid `VkShaderModule`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DATA_GRAPH_PIPELINE_SHADER_MODULE_CREATE_INFO_ARM`
*  If `module` is not dlink:VK_NULL_HANDLE, `module` must be a valid `VkShaderModule` handle
*  `pName` must be a null-terminated UTF-8 string
*  If `pSpecializationInfo` is not `NULL`, `pSpecializationInfo` must be a valid pointer to a valid `VkSpecializationInfo` structure
*  If `constantCount` is not `0`, and `pConstants` is not `NULL`, `pConstants` must be a valid pointer to an array of `constantCount` valid [VkDataGraphPipelineConstantARM](VkDataGraphPipelineConstantARM.md) structures

### Structure Chaining
Extends the structure::
  * [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md)

## See Also

reflink:VK_ARM_data_graph, [VkDataGraphPipelineConstantARM](VkDataGraphPipelineConstantARM.md), `VkShaderModule`, `VkSpecializationInfo`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDataGraphPipelineShaderModuleCreateInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDataGraphPipelineConstantARM](VkDataGraphPipelineConstantARM.md), [VkDataGraphPipelineCreateInfoARM](VkDataGraphPipelineCreateInfoARM.md), [VkShaderModuleCreateInfo](VkShaderModuleCreateInfo.md), [VkStructureType](VkStructureType.md).

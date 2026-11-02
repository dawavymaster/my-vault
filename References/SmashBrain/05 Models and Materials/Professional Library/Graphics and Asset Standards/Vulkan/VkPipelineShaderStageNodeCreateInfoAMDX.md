---
title: "VkPipelineShaderStageNodeCreateInfoAMDX"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc"
license: "CC-BY-4.0"
---

# VkPipelineShaderStageNodeCreateInfoAMDX

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/executiongraphs.adoc). Copyright 2023-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkPipelineShaderStageNodeCreateInfoAMDX - Structure specifying the shader name and index with an execution graph

## C Specification

The `VkPipelineShaderStageNodeCreateInfoAMDX` structure is defined as:

```c
typedef struct VkPipelineShaderStageNodeCreateInfoAMDX {
      VkStructureType    sType;
    const void*          pNext;
    const char*          pName;
    uint32_t             index;
} VkPipelineShaderStageNodeCreateInfoAMDX;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pName` is the shader name to use when creating a node in an
    execution graph.
    If `pName` is `NULL`, the name of the entry point specified in
    SPIR-V is used as the shader name.
  * `index` is the shader index to use when creating a node in an
    execution graph.
    If `index` is `VK_SHADER_INDEX_UNUSED_AMDX` then the original
    index is used, either as specified by the `ShaderIndexAMDX` execution
    mode, or `0` if that too is not specified.

## Description

When included in the `pNext` chain of a
[VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structure, this structure specifies
the shader name and shader index of a node when creating an execution graph
pipeline.
If this structure is omitted, the shader name is set to the name of the
entry point in SPIR-V and the shader index is set to `0`.

When dispatching a node from another shader, the name is fixed at pipeline
creation, but the index can be set dynamically.
By associating multiple shaders with the same name but different indexes,
applications can dynamically select different nodes to execute.
Applications must ensure each node has a unique name and index.

**NOTE**
Shaders with the same name must be of the same type - e.g. a compute and
graphics shader, or even two compute shaders where one is coalescing and the
other is not, cannot share the same name.
### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_PIPELINE_SHADER_STAGE_NODE_CREATE_INFO_AMDX`
*  If `pName` is not `NULL`, `pName` must be a null-terminated UTF-8 string

### Structure Chaining
Extends the structure::
  * [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md)

## See Also

reflink:VK_AMDX_shader_enqueue, [VkStructureType](VkStructureType.md), [vkGetExecutionGraphPipelineNodeIndexAMDX](vkGetExecutionGraphPipelineNodeIndexAMDX.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkPipelineShaderStageNodeCreateInfoAMDX).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkStructureType](VkStructureType.md), [vkGetExecutionGraphPipelineNodeIndexAMDX](vkGetExecutionGraphPipelineNodeIndexAMDX.md).

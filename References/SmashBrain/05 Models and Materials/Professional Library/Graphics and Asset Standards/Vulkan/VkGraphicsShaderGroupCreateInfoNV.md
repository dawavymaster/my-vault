---
title: "VkGraphicsShaderGroupCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkGraphicsShaderGroupCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGraphicsShaderGroupCreateInfoNV - Structure specifying override parameters for each shader group

## C Specification

The `VkGraphicsShaderGroupCreateInfoNV` structure provides the state
overrides for each shader group.
Each shader group behaves like a pipeline that was created from its state as
well as the remaining parent's state.
It is defined as:

```c
typedef struct VkGraphicsShaderGroupCreateInfoNV {
    VkStructureType                                 sType;
    const void*                                     pNext;
    uint32_t                                        stageCount;
    const VkPipelineShaderStageCreateInfo*          pStages;
    const VkPipelineVertexInputStateCreateInfo*     pVertexInputState;
    const VkPipelineTessellationStateCreateInfo*    pTessellationState;
} VkGraphicsShaderGroupCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `stageCount` is the number of entries in the `pStages` array.
  * `pStages` is a pointer to an array of
    [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structures specifying the set of
    the shader stages to be included in this shader group.
  * `pVertexInputState` is a pointer to a
    [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md) structure.
  * `pTessellationState` is a pointer to a
    `VkPipelineTessellationStateCreateInfo` structure, and is ignored if
    the shader group does not include a tessellation control shader stage
    and tessellation evaluation shader stage.

## Description

### Valid Usage
  * 
    For `stageCount`, the same restrictions as in
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`stageCount` apply
  * 
    For `pStages`, the same restrictions as in
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pStages` apply
  * 
    For `pVertexInputState`, the same restrictions as in
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pVertexInputState` apply
  * 
    For `pTessellationState`, the same restrictions as in
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`pTessellationState` apply

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GRAPHICS_SHADER_GROUP_CREATE_INFO_NV`
*  `pNext` must be `NULL`
*  `pStages` must be a valid pointer to an array of `stageCount` valid [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md) structures
*  `stageCount` must be greater than `0`

## See Also

reflink:VK_NV_device_generated_commands, [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), `VkPipelineTessellationStateCreateInfo`, [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGraphicsShaderGroupCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkGraphicsPipelineShaderGroupsCreateInfoNV](VkGraphicsPipelineShaderGroupsCreateInfoNV.md), [VkPipelineShaderStageCreateInfo](VkPipelineShaderStageCreateInfo.md), [VkPipelineVertexInputStateCreateInfo](VkPipelineVertexInputStateCreateInfo.md), [VkStructureType](VkStructureType.md).

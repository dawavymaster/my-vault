---
title: "VkGraphicsPipelineShaderGroupsCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc"
license: "CC-BY-4.0"
---

# VkGraphicsPipelineShaderGroupsCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/pipelines.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGraphicsPipelineShaderGroupsCreateInfoNV - Structure specifying parameters of a newly created multi shader group pipeline

## C Specification

The `VkGraphicsPipelineShaderGroupsCreateInfoNV` structure is defined
as:

```c
typedef struct VkGraphicsPipelineShaderGroupsCreateInfoNV {
    VkStructureType                             sType;
    const void*                                 pNext;
    uint32_t                                    groupCount;
    const VkGraphicsShaderGroupCreateInfoNV*    pGroups;
    uint32_t                                    pipelineCount;
    const VkPipeline*                           pPipelines;
} VkGraphicsPipelineShaderGroupsCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `groupCount` is the number of elements in the `pGroups` array.
  * `pGroups` is a pointer to an array of
    [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md) structures specifying which
    state of the original [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md) each shader
    group overrides.
  * `pipelineCount` is the number of elements in the `pPipelines`
    array.
  * `pPipelines` is a pointer to an array of graphics `VkPipeline`
    structures which are referenced within the created pipeline, including
    all their shader groups.

## Description

When referencing shader groups by index, groups defined in the referenced
pipelines are treated as if they were defined as additional entries in
`pGroups`.
They are appended in the order they appear in the `pPipelines` array and
in the `pGroups` array when those pipelines were defined.

The application must maintain the lifetime of all such referenced pipelines
based on the pipelines that make use of them.

### Valid Usage
  * 
    `groupCount` must be at least `1` and as maximum
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxGraphicsShaderGroupCount`
  * 
    The sum of `groupCount` including those groups added from referenced
    `pPipelines` must also be as maximum
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxGraphicsShaderGroupCount`
  * 
    The state of the first element of `pGroups` must match its
    equivalent within the parent's [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)
  * 
    Each element of `pGroups` must in combination with the rest of the
    pipeline state yield a valid state configuration
  * 
    All elements of `pGroups` must use the same shader stage
    combinations
    unless any mesh shader stage is used, then either combination of task
    and mesh or just mesh shader is valid
  * 
    Mesh and regular primitive shading stages cannot be mixed across
    `pGroups`
  * 
    Each element of `pPipelines` must have been created with identical
    state to the pipeline currently created except the state that can be
    overridden by [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md)
  * 
    The [`VkPhysicalDeviceDeviceGeneratedCommandsFeaturesNV`::`deviceGeneratedCommands`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCommandsNV)
    feature must be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GRAPHICS_PIPELINE_SHADER_GROUPS_CREATE_INFO_NV`
*  If `groupCount` is not `0`, `pGroups` must be a valid pointer to an array of `groupCount` valid [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md) structures
*  If `pipelineCount` is not `0`, `pPipelines` must be a valid pointer to an array of `pipelineCount` valid `VkPipeline` handles

### Structure Chaining
Extends the structure::
  * [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)

## See Also

reflink:VK_NV_device_generated_commands, [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md), `VkPipeline`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGraphicsPipelineShaderGroupsCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkGraphicsShaderGroupCreateInfoNV](VkGraphicsShaderGroupCreateInfoNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md), [VkStructureType](VkStructureType.md).

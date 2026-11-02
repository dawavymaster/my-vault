---
title: "VkIndirectExecutionSetPipelineInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectExecutionSetPipelineInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectExecutionSetPipelineInfoEXT - Struct specifying parameters of a newly created indirect execution set containing only pipelines

## C Specification

The `VkIndirectExecutionSetPipelineInfoEXT` structure is defined as:

```c
typedef struct VkIndirectExecutionSetPipelineInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkPipeline         initialPipeline;
    uint32_t           maxPipelineCount;
} VkIndirectExecutionSetPipelineInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `initialPipeline` is the initial pipeline for the set.
    This pipeline will be automatically added to the set at index `0`.
  * `maxPipelineCount` is the maximum number of pipelines stored in the
    set.

## Description

The characteristics of `initialPipeline` will be used to validate all
pipelines added to the set even if they are removed from the set or
destroyed.

When an Indirect Execution Set created with pipelines is used,
`initialPipeline` constitutes the initial shader state.

### Valid Usage
  * 
    If [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`supportedIndirectCommandsShaderStagesPipelineBinding`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-supportedIndirectCommandsShaderStagesPipelineBinding)
    does not contain `VK_SHADER_STAGE_COMPUTE_BIT`, the
    `VkPipelineBindPoint` of `initialPipeline` must not be
    `VK_PIPELINE_BIND_POINT_COMPUTE`
  * 
    If [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`supportedIndirectCommandsShaderStagesPipelineBinding`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-supportedIndirectCommandsShaderStagesPipelineBinding)
    does not contain `VK_SHADER_STAGE_FRAGMENT_BIT`, the
    `VkPipelineBindPoint` of `initialPipeline` must not be
    `VK_PIPELINE_BIND_POINT_GRAPHICS`
  * 
    If [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`supportedIndirectCommandsShaderStagesPipelineBinding`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-supportedIndirectCommandsShaderStagesPipelineBinding)
    does not contain ray tracing stages, the `VkPipelineBindPoint` of
    `initialPipeline` must not be
    `VK_PIPELINE_BIND_POINT_RAY_TRACING_KHR`
  * 
    `maxPipelineCount` must be between `1` and
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectPipelineCount`
  * 
    `initialPipeline` must not use descriptors of type
    `VK_DESCRIPTOR_TYPE_UNIFORM_BUFFER_DYNAMIC` or
    `VK_DESCRIPTOR_TYPE_STORAGE_BUFFER_DYNAMIC`
  * 
    `initialPipeline` must have been created with
    `VK_PIPELINE_CREATE_2_INDIRECT_BINDABLE_BIT_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INDIRECT_EXECUTION_SET_PIPELINE_INFO_EXT`
*  `initialPipeline` must be a valid `VkPipeline` handle

## See Also

reflink:VK_EXT_device_generated_commands, `VkIndirectExecutionSetInfoEXT`, `VkPipeline`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectExecutionSetPipelineInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md), [VkStructureType](VkStructureType.md).

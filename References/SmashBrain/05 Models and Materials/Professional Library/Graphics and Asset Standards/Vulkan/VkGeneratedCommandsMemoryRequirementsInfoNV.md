---
title: "VkGeneratedCommandsMemoryRequirementsInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkGeneratedCommandsMemoryRequirementsInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGeneratedCommandsMemoryRequirementsInfoNV - Structure specifying parameters for the reservation of preprocess buffer space

## C Specification

```c
typedef struct VkGeneratedCommandsMemoryRequirementsInfoNV {
    VkStructureType               sType;
    const void*                   pNext;
    VkPipelineBindPoint           pipelineBindPoint;
    VkPipeline                    pipeline;
    VkIndirectCommandsLayoutNV    indirectCommandsLayout;
    uint32_t                      maxSequencesCount;
} VkGeneratedCommandsMemoryRequirementsInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pipelineBindPoint` is the `VkPipelineBindPoint` of the
    `pipeline` that this buffer memory is intended to be used with
    during the execution.
  * `pipeline` is the `VkPipeline` that this buffer memory is
    intended to be used with during the execution.
  * `indirectCommandsLayout` is the `VkIndirectCommandsLayoutNV`
    that this buffer memory is intended to be used with.
  * `maxSequencesCount` is the maximum number of sequences that this
    buffer memory in combination with the other state provided can be used
    with.

## Description

### Valid Usage
  * 
    `maxSequencesCount` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxIndirectSequenceCount`
  * 
    If `pipelineBindPoint` is of type
    `VK_PIPELINE_BIND_POINT_GRAPHICS`, then `pipeline` must be a
    valid `VkPipeline` handle
  * 
    If `pipelineBindPoint` is of type
    `VK_PIPELINE_BIND_POINT_COMPUTE`, and the
    `indirectCommandsLayout` was not created with a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PIPELINE_NV` token, then the
    `pipeline` must be a valid `VkPipeline` handle
  * 
    If `pipelineBindPoint` is of type
    `VK_PIPELINE_BIND_POINT_COMPUTE`, and the
    `indirectCommandsLayout` contains a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PIPELINE_NV` token, then the
    `pipeline` must be dlink:VK_NULL_HANDLE

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GENERATED_COMMANDS_MEMORY_REQUIREMENTS_INFO_NV`
*  `pNext` must be `NULL`
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  If `pipeline` is not dlink:VK_NULL_HANDLE, `pipeline` must be a valid `VkPipeline` handle
*  `indirectCommandsLayout` must be a valid `VkIndirectCommandsLayoutNV` handle
*  Both of `indirectCommandsLayout`, and `pipeline` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_NV_device_generated_commands, `VkIndirectCommandsLayoutNV`, `VkPipeline`, `VkPipelineBindPoint`, [VkStructureType](VkStructureType.md), [vkGetGeneratedCommandsMemoryRequirementsNV](vkGetGeneratedCommandsMemoryRequirementsNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGeneratedCommandsMemoryRequirementsInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md), [VkStructureType](VkStructureType.md), [vkGetGeneratedCommandsMemoryRequirementsNV](vkGetGeneratedCommandsMemoryRequirementsNV.md).

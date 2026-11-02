---
title: "VkGeneratedCommandsMemoryRequirementsInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkGeneratedCommandsMemoryRequirementsInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGeneratedCommandsMemoryRequirementsInfoEXT - Structure specifying parameters for the reservation of preprocess buffer space

## C Specification

```c
typedef struct VkGeneratedCommandsMemoryRequirementsInfoEXT {
    VkStructureType                sType;
    const void*                    pNext;
    VkIndirectExecutionSetEXT      indirectExecutionSet;
    VkIndirectCommandsLayoutEXT    indirectCommandsLayout;
    uint32_t                       maxSequenceCount;
    uint32_t                       maxDrawCount;
} VkGeneratedCommandsMemoryRequirementsInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `indirectExecutionSet` is the indirect execution set to be used for
    binding shaders.
  * `indirectCommandsLayout` is the `VkIndirectCommandsLayoutEXT`
    that this buffer memory is intended to be used with.
  * `maxSequenceCount` is the maximum number of sequences that this
    buffer memory can be used with.
  * `maxDrawCount` is the maximum number of indirect draws that can be
    executed by any COUNT-type multi-draw indirect tokens.
    The draw count in the indirect buffer is clamped to this value for these
    token types.

## Description

If the action command token for the layout is not a COUNT-type multi-draw
indirect token, `maxDrawCount` is ignored.

### Valid Usage
  * 
    `maxSequencesCount` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectSequenceCount`
  * 
    If `indirectCommandsLayout` was created with a token sequence that
    contained the `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`
    token, `indirectExecutionSet` must not be dlink:VK_NULL_HANDLE
  * 
    If `indirectCommandsLayout` was created with a token sequence that
    contained the `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`
    token, the shader stages used to create the initial shader state of
    `indirectExecutionSet` must equal the
    `VkIndirectCommandsExecutionSetTokenEXT`::`shaderStages` used to
    create `indirectCommandsLayout`
  * 
    If `indirectCommandsLayout` was not created with a token sequence
    that contained the
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token,
    `indirectExecutionSet` must be dlink:VK_NULL_HANDLE
  * 
    When not ignored, $`maxDrawCount` {times}
    `maxSequenceCount`$ must be less than $2^24$
  * 
    If `indirectExecutionSet` is dlink:VK_NULL_HANDLE,
either
    a `VkGeneratedCommandsPipelineInfoEXT`
or a `VkGeneratedCommandsShaderInfoEXT`
    must be included in the `pNext` chain

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GENERATED_COMMANDS_MEMORY_REQUIREMENTS_INFO_EXT`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of `VkGeneratedCommandsPipelineInfoEXT` or `VkGeneratedCommandsShaderInfoEXT`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `indirectExecutionSet` is not dlink:VK_NULL_HANDLE, `indirectExecutionSet` must be a valid `VkIndirectExecutionSetEXT` handle
*  `indirectCommandsLayout` must be a valid `VkIndirectCommandsLayoutEXT` handle
*  Both of `indirectCommandsLayout`, and `indirectExecutionSet` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_EXT_device_generated_commands, `VkIndirectCommandsLayoutEXT`, `VkIndirectExecutionSetEXT`, [VkStructureType](VkStructureType.md), [vkGetGeneratedCommandsMemoryRequirementsEXT](vkGetGeneratedCommandsMemoryRequirementsEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGeneratedCommandsMemoryRequirementsInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md), [VkStructureType](VkStructureType.md), [vkGetGeneratedCommandsMemoryRequirementsEXT](vkGetGeneratedCommandsMemoryRequirementsEXT.md).

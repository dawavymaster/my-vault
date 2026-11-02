---
title: "VkGeneratedCommandsInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkGeneratedCommandsInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGeneratedCommandsInfoEXT - Structure specifying parameters for the generation of commands

## C Specification

The `VkGeneratedCommandsInfoEXT` structure is defined as:

```c
typedef struct VkGeneratedCommandsInfoEXT {
    VkStructureType                sType;
    const void*                    pNext;
    VkShaderStageFlags             shaderStages;
    VkIndirectExecutionSetEXT      indirectExecutionSet;
    VkIndirectCommandsLayoutEXT    indirectCommandsLayout;
    VkDeviceAddress                indirectAddress;
    VkDeviceSize                   indirectAddressSize;
    VkDeviceAddress                preprocessAddress;
    VkDeviceSize                   preprocessSize;
    uint32_t                       maxSequenceCount;
    VkDeviceAddress                sequenceCountAddress;
    uint32_t                       maxDrawCount;
} VkGeneratedCommandsInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `shaderStages` is the mask of shader stages used by the commands.
  * `indirectExecutionSet` is the indirect execution set to be used for
    binding shaders.
  * `indirectCommandsLayout` is the `VkIndirectCommandsLayoutEXT`
    that specifies the command sequence data.
  * `indirectAddress` is an address that holds the indirect buffer data.
  * `indirectAddressSize` is the size in bytes of indirect buffer data
    starting at `indirectAddress`.
  * `preprocessAddress` specifies a physical address of the
    `VkBuffer` used for preprocessing the input data for execution.
    If this structure is used with [vkCmdExecuteGeneratedCommandsEXT](vkCmdExecuteGeneratedCommandsEXT.md)
    with its `isPreprocessed` set to `VK_TRUE`, then the
    preprocessing step is skipped but data in this address may still be
    modified.
    The contents and the layout of this address are opaque to applications
    and must not be modified outside functions related to device-generated
    commands or copied to another buffer for reuse.
  * `preprocessSize` is the maximum byte size within
    `preprocessAddress` that is available for preprocessing.
  * `maxSequenceCount` is used to determine the number of sequences to
    execute.
  * `sequenceCountAddress` specifies an optional physical address of a
    single `uint32_t` value containing the requested number of sequences
    to execute.
  * `maxDrawCount` is the maximum number of indirect draws that can be
    executed by any COUNT-type multi-draw indirect tokens.
    The draw count in the indirect buffer is clamped to this value for these
    token types.

## Description

If `sequenceCountAddress` is not `NULL`, then `maxSequenceCount` is
the maximum number of sequences that can be executed.
The actual number is `min(maxSequenceCount, *sequenceCountAddress)`.
If `sequenceCountAddress` is `NULL`, then `maxSequenceCount` is the
exact number of sequences to execute.

If the action command token for the layout is not a COUNT-type multi-draw
indirect token, `maxDrawCount` is ignored.

### Valid Usage
  * 
    If [vkGetGeneratedCommandsMemoryRequirementsEXT](vkGetGeneratedCommandsMemoryRequirementsEXT.md) returns a non-zero
    size, `preprocessAddress` must not be `0`
  * 
    `VkDeviceMemory` objects bound to the underlying buffer for
    `preprocessAddress` must have been allocated using one of the
    memory types allowed in the `memoryTypeBits` member of the
    `VkMemoryRequirements` structure returned by
    [vkGetGeneratedCommandsMemoryRequirementsEXT](vkGetGeneratedCommandsMemoryRequirementsEXT.md)
  * 
    If the `indirectCommandsLayout` uses a token of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT`, then the
    `indirectExecutionSet`'s push constant layout must contain the
    `updateRange` specified in
    `VkIndirectCommandsPushConstantTokenEXT`
  * 
    If the `indirectCommandsLayout` uses a token of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT`, then the
    `indirectExecutionSet`'s push constant layout must contain the
    `updateRange` specified in
    `VkIndirectCommandsPushConstantTokenEXT`
  * 
    `maxSequenceCount` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectSequenceCount`
    and
    [VkGeneratedCommandsMemoryRequirementsInfoEXT](VkGeneratedCommandsMemoryRequirementsInfoEXT.md)::`maxSequenceCount`
    that was used to determine the `preprocessSize`
  * 
    If `sequenceCountAddress` is not `NULL`, the value contained in the
    address must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectSequenceCount`
    and
    [VkGeneratedCommandsMemoryRequirementsInfoEXT](VkGeneratedCommandsMemoryRequirementsInfoEXT.md)::`maxSequenceCount`
    that was used to determine the `preprocessSize`
  * 
    `maxSequenceCount` must not be zero
  * 
    `preprocessAddress` must be a device address allocated to the
    application from a buffer created with the
    `VK_BUFFER_USAGE_2_PREPROCESS_BUFFER_BIT_EXT` usage flag set
  * 
    If the `indirectCommandsLayout` contains a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token, and there
    is a descriptor and push constant layout info provided either by
    `pipelineLayout` or through a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) in
    `pNext` of the [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md) used to
    create `indirectCommandsLayout`, the pipeline layout must be
    [compatible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#descriptors-compatibility) with the descriptor and push
    constant layout info used by `indirectExecutionSet`
  * 
    If the `indirectCommandsLayout` contains a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token, and there
    was no descriptor and push constant layout info provided either by
    `pipelineLayout` or through a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) in
    `pNext` of the [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md) used to
    create `indirectCommandsLayout`, pipelines in
    `indirectExecutionSet` must have been created with
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`
  * 
    If the `indirectCommandsLayout` contains a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token, and there
    was a descriptor and push constant layout info provided either by
    `pipelineLayout` or through a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) in
    `pNext` of the [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md) used to
    create `indirectCommandsLayout`, pipelines in
    `indirectExecutionSet` must have been created without
    `VK_PIPELINE_CREATE_2_DESCRIPTOR_HEAP_BIT_EXT`
  * 
    If the `indirectCommandsLayout` contains a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token, and there
    was no descriptor and push constant layout info provided either by
    `pipelineLayout` or through a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) in
    `pNext` of the [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md) used to
    create `indirectCommandsLayout`, shaders in
    `indirectExecutionSet` must have been created with
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
  * 
    If the `indirectCommandsLayout` contains a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token, and there
    was a descriptor and push constant layout info provided either by
    `pipelineLayout` or through a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) in
    `pNext` of the [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md) used to
    create `indirectCommandsLayout`, shaders in
    `indirectExecutionSet` must have been created without
    `VK_SHADER_CREATE_DESCRIPTOR_HEAP_BIT_EXT`
  * 
    If `indirectCommandsLayout` was created with a token sequence that
    contained the `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`
    token, the shader stages used to create the initial shader state of
    `indirectExecutionSet` must equal the
    `VkIndirectCommandsExecutionSetTokenEXT`::`shaderStages` used to
    create `indirectCommandsLayout`
  * 
    `preprocessSize` must be greater than or equal to the memory
    requirement's size returned by
    [vkGetGeneratedCommandsMemoryRequirementsEXT](vkGetGeneratedCommandsMemoryRequirementsEXT.md) using the matching
    inputs (`indirectCommandsLayout`, ...) as within this structure
  * 
    The underlying buffer for `sequenceCountAddress` must have the
    `VK_BUFFER_USAGE_2_INDIRECT_BUFFER_BIT_KHR` bit set in its usage
    flag
  * 
    If `sequenceCountAddress` is not `NULL`, `sequenceCountAddress`
    must be aligned to `4`
  * 
    The underlying buffer for `indirectAddress` must have the
    `VK_BUFFER_USAGE_2_INDIRECT_BUFFER_BIT_KHR` bit set in its usage
    flag
  * 
    `indirectAddress` must be aligned to `4`
  * 
    `indirectAddressSize` must be greater than zero
  * 
    When not ignored, $`maxDrawCount` {times}
    `maxSequenceCount`$ must be less than $2^24$
  * 
    If `indirectCommandsLayout` was created using a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_VERTEX_BUFFER_EXT` token
and shader objects are not bound
    then the bound graphics pipeline must have been created with
    `VK_DYNAMIC_STATE_VERTEX_INPUT_BINDING_STRIDE` in
    `pDynamicStates`
  * 
    If the token sequence of the passed `indirectCommandsLayout`
    contains a `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`
    token, the `indirectExecutionSet` must not be dlink:VK_NULL_HANDLE
  * 
    If the token sequence of the passed `indirectCommandsLayout` does
    not contain a `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`
    token, the `indirectExecutionSet` must be dlink:VK_NULL_HANDLE
  * 
    If `indirectExecutionSet` is dlink:VK_NULL_HANDLE, a
    `VkGeneratedCommandsPipelineInfoEXT`
or `VkGeneratedCommandsShaderInfoEXT`
    must be included in the `pNext` chain

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GENERATED_COMMANDS_INFO_EXT`
*  `shaderStages` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  If `indirectExecutionSet` is not dlink:VK_NULL_HANDLE, `indirectExecutionSet` must be a valid `VkIndirectExecutionSetEXT` handle
*  `indirectCommandsLayout` must be a valid `VkIndirectCommandsLayoutEXT` handle
*  `indirectAddress` must be a valid `VkDeviceAddress` value
*  If `preprocessAddress` is not `0`, `preprocessAddress` must be a valid `VkDeviceAddress` value
*  If `sequenceCountAddress` is not `0`, `sequenceCountAddress` must be a valid `VkDeviceAddress` value
*  Both of `indirectCommandsLayout`, and `indirectExecutionSet` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_EXT_device_generated_commands, `VkDeviceAddress`, `VkDeviceSize`, `VkIndirectCommandsLayoutEXT`, `VkIndirectExecutionSetEXT`, tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), [vkCmdExecuteGeneratedCommandsEXT](vkCmdExecuteGeneratedCommandsEXT.md), [vkCmdPreprocessGeneratedCommandsEXT](vkCmdPreprocessGeneratedCommandsEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGeneratedCommandsInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkGeneratedCommandsMemoryRequirementsInfoEXT](VkGeneratedCommandsMemoryRequirementsInfoEXT.md), [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [vkCmdExecuteGeneratedCommandsEXT](vkCmdExecuteGeneratedCommandsEXT.md), [vkCmdPreprocessGeneratedCommandsEXT](vkCmdPreprocessGeneratedCommandsEXT.md), [vkGetGeneratedCommandsMemoryRequirementsEXT](vkGetGeneratedCommandsMemoryRequirementsEXT.md).

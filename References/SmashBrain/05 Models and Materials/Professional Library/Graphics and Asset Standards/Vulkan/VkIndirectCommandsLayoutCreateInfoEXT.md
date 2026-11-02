---
title: "VkIndirectCommandsLayoutCreateInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectCommandsLayoutCreateInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectCommandsLayoutCreateInfoEXT - Structure specifying the parameters of a newly created indirect commands layout object

## C Specification

The `VkIndirectCommandsLayoutCreateInfoEXT` structure is defined as:

```c
typedef struct VkIndirectCommandsLayoutCreateInfoEXT {
    VkStructureType                            sType;
    const void*                                pNext;
    VkIndirectCommandsLayoutUsageFlagsEXT      flags;
    VkShaderStageFlags                         shaderStages;
    uint32_t                                   indirectStride;
    VkPipelineLayout                           pipelineLayout;
    uint32_t                                   tokenCount;
    const VkIndirectCommandsLayoutTokenEXT*    pTokens;
} VkIndirectCommandsLayoutCreateInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of
    `VkIndirectCommandsLayoutUsageFlagBitsEXT` specifying usage rules
    for this layout.
  * `shaderStages` is the tlink:VkShaderStageFlags that this layout
    supports.
  * `indirectStride` is the distance in bytes between sequences in the
    indirect buffer.
  * `pipelineLayout` is the optional [VkPipelineLayout](VkPipelineLayout.md) that tokens
    in this layout use.
    If the [`dynamicGeneratedPipelineLayout`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicGeneratedPipelineLayout) feature is enabled,
    `pipelineLayout` can be dlink:VK_NULL_HANDLE and the layout must
    be specified by chaining the [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure
    off the `pNext`.
    If the [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap) feature is
    enabled, `pipelineLayout` can be dlink:VK_NULL_HANDLE without
    providing a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) structure.
  * `tokenCount` is the length of the individual command sequence.
  * `pTokens` is a pointer to an array of
    [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md) describing each command token in
    detail.

## Description

The following code illustrates some of the flags:

```c
void cmdProcessAllSequences(cmd, indirectExecutionSet, indirectCommandsLayout, indirectAddress, sequencesCount)
{
  for (s = 0; s < sequencesCount; s++)
  {
    sUsed = s;

    if (indirectCommandsLayout.flags & VK_INDIRECT_COMMANDS_LAYOUT_USAGE_UNORDERED_SEQUENCES_BIT_EXT) {
      sUsed = incoherent_implementation_dependent_permutation[ sUsed ];
    }

    cmdProcessSequence( cmd, indirectExecutionSet, indirectCommandsLayout, indirectAddress, sUsed );
  }
}
```

When tokens are consumed, an offset is computed based on token offset and
stream stride.
The resulting offset is required to be aligned.
The alignment for a specific token is equal to the scalar alignment of the
data type as defined in [Alignment
Requirements](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-alignment-requirements), or `4`, whichever is lower.

### Valid Usage
  * 
    `indirectStride` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectCommandsIndirectStride`
  * 
    `shaderStages` must only contain stages supported by
    [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`supportedIndirectCommandsShaderStages`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-supportedIndirectCommandsShaderStages)
  * 
    `tokenCount` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectCommandsTokenCount`
  * 
    The number of tokens in the `pTokens` array with `type` equal to
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` must be less
    than or equal to `1`
  * 
    The number of tokens in the `pTokens` array with `type` equal to
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT` must be less
    than or equal to `1`
  * 
    The number of tokens in the `pTokens` array with `type` equal to
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT`
or `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`
    must be less than or equal to `1`
  * 
    If the action command token in the `pTokens` array is not an indexed
    draw token, then `pTokens` must not contain a member with
    `type` set to `VK_INDIRECT_COMMANDS_TOKEN_TYPE_INDEX_BUFFER_EXT`
  * 
    If the action command token in the `pTokens` array is not a non-mesh
    draw token, then `pTokens` must not contain a member with
    `type` set to
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_VERTEX_BUFFER_EXT`
  * 
    If the `pTokens` array contains multiple tokens with `type`
    equal to `VK_INDIRECT_COMMANDS_TOKEN_TYPE_VERTEX_BUFFER_EXT`, then
    there must be no duplicate
    `VkIndirectCommandsVertexBufferTokenEXT`::`vertexBindingUnit`
    values
  * 
    For all `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT`,
`VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT`, `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`,
    and `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT` type tokens
    in `pTokens`, there must be no overlapping ranges between any
    specified push constant ranges
  * 
    The action command token must be the last token in the `pTokens`
    array
  * 
    If the `pTokens` array contains a
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` token, then this
    token must be the first token in the array
  * 
    For any element of `pTokens`, if `type` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT` and the
    [`dynamicGeneratedPipelineLayout`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-dynamicGeneratedPipelineLayout) feature is not enabled, then the
    `pipelineLayout` must not be dlink:VK_NULL_HANDLE
  * 
    For any element of `pTokens`, if `type` is either
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT` and
    `pipelineLayout` is dlink:VK_NULL_HANDLE, then the `pNext` chain
    must include a [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md) struct
  * 
    For any element of `pTokens`, the `offset` must be greater than
    or equal to the `offset` member of the previous tokens
  * 
    For any element of `pTokens`, if `type` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_INDEX_BUFFER_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_VERTEX_BUFFER_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_NV_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_NV_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_INDEXED_COUNT_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_INDEXED_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_COUNT_EXT`, or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_EXT`, then `shaderStages`
    must contain graphics stages
  * 
    For any element of `pTokens`, if `type` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DISPATCH_EXT`, then
    `shaderStages` must be `VK_SHADER_STAGE_COMPUTE_BIT`
  * 
    For any element of `pTokens`, if `type` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_EXT`, then
    `shaderStages` must contain `VK_SHADER_STAGE_MESH_BIT_EXT`
  * 
    For any element of `pTokens`, if `type` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_NV_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_NV_EXT`, then
    the `shaderStages` must contain `VK_SHADER_STAGE_MESH_BIT_NV`
  * 
    For any element of `pTokens`, if `type` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_TRACE_RAYS2_EXT`, then
    `shaderStages` must contain ray tracing stages
  * 
    If `shaderStages` contains graphics stages then the state tokens in
    `pTokens` must not include
`VK_INDIRECT_COMMANDS_TOKEN_TYPE_TRACE_RAYS2_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DISPATCH_EXT`
  * 
    If `shaderStages` is `VK_SHADER_STAGE_COMPUTE_BIT` then the
    state tokens in `pTokens` must only include
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DISPATCH_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT`,
`VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT`, `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`,
    or `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT`
  * 
    If `shaderStages` contains ray tracing stages then the state tokens
    in `pTokens` must only include
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_TRACE_RAYS2_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT`,
`VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT`, `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`,
    or `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT`
  * 
    The `shaderStages` must only contain stages from one of the
    following:
    * `VK_SHADER_STAGE_ALL` (if the [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap) feature is enabled)
    * graphics stages
    * `VK_SHADER_STAGE_COMPUTE_BIT`
    * mesh stages and `VK_SHADER_STAGE_FRAGMENT_BIT`
    * ray tracing stages
  * 
    If `shaderStages` contains `VK_SHADER_STAGE_FRAGMENT_BIT`, then
    `shaderStages` must also contain `VK_SHADER_STAGE_VERTEX_BIT`
    or `VK_SHADER_STAGE_MESH_BIT_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INDIRECT_COMMANDS_LAYOUT_CREATE_INFO_EXT`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkIndirectCommandsLayoutUsageFlagBitsEXT` values
*  `shaderStages` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  If `pipelineLayout` is not dlink:VK_NULL_HANDLE, `pipelineLayout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  `pTokens` must be a valid pointer to an array of `tokenCount` valid [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md) structures
*  `tokenCount` must be greater than `0`

## See Also

reflink:VK_EXT_device_generated_commands, [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md), tlink:VkIndirectCommandsLayoutUsageFlagsEXT, [VkPipelineLayout](VkPipelineLayout.md), tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md), [vkCreateIndirectCommandsLayoutEXT](vkCreateIndirectCommandsLayoutEXT.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectCommandsLayoutCreateInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPipelineLayoutCreateInfo](VkPipelineLayoutCreateInfo.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md), [vkCreateIndirectCommandsLayoutEXT](vkCreateIndirectCommandsLayoutEXT.md).

---
title: "VkIndirectCommandsLayoutCreateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectCommandsLayoutCreateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectCommandsLayoutCreateInfoNV - Structure specifying the parameters of a newly created indirect commands layout object

## C Specification

The `VkIndirectCommandsLayoutCreateInfoNV` structure is defined as:

```c
typedef struct VkIndirectCommandsLayoutCreateInfoNV {
    VkStructureType                           sType;
    const void*                               pNext;
    VkIndirectCommandsLayoutUsageFlagsNV      flags;
    VkPipelineBindPoint                       pipelineBindPoint;
    uint32_t                                  tokenCount;
    const VkIndirectCommandsLayoutTokenNV*    pTokens;
    uint32_t                                  streamCount;
    const uint32_t*                           pStreamStrides;
} VkIndirectCommandsLayoutCreateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pipelineBindPoint` is the `VkPipelineBindPoint` that this
    layout targets.
  * `flags` is a bitmask of
    [VkIndirectCommandsLayoutUsageFlagBitsNV](VkIndirectCommandsLayoutUsageFlagBitsNV.md) specifying usage hints of
    this layout.
  * `tokenCount` is the length of the individual command sequence.
  * `pTokens` is an array describing each command token in detail.
    See `VkIndirectCommandsTokenTypeNV` and
    [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md) below for details.
  * `streamCount` is the number of streams used to provide the token
    inputs.
  * `pStreamStrides` is an array defining the byte stride for each input
    stream.

## Description

The following code illustrates some of the flags:

```c
void cmdProcessAllSequences(cmd, pipeline, indirectCommandsLayout, pIndirectCommandsTokens, sequencesCount, indexbuffer, indexbufferOffset)
{
  for (s = 0; s < sequencesCount; s++)
  {
    sUsed = s;

    if (indirectCommandsLayout.flags & VK_INDIRECT_COMMANDS_LAYOUT_USAGE_INDEXED_SEQUENCES_BIT_NV) {
      sUsed = indexbuffer.load_uint32( sUsed * sizeof(uint32_t) + indexbufferOffset);
    }

    if (indirectCommandsLayout.flags & VK_INDIRECT_COMMANDS_LAYOUT_USAGE_UNORDERED_SEQUENCES_BIT_NV) {
      sUsed = incoherent_implementation_dependent_permutation[ sUsed ];
    }

    cmdProcessSequence( cmd, pipeline, indirectCommandsLayout, pIndirectCommandsTokens, sUsed );
  }
}
```

When tokens are consumed, an offset is computed based on token offset and
stream stride.
The resulting offset is required to be aligned.
The alignment for a specific token is equal to the scalar alignment of the
data type as defined in [Alignment
Requirements](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#interfaces-alignment-requirements), or
[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`minIndirectCommandsBufferOffsetAlignment`,
whichever is lower.

**NOTE**
A `minIndirectCommandsBufferOffsetAlignment` of 4 allows
`VkDeviceAddress` to be packed as `uvec2` with scalar layout
instead of `uint64_t` with 8 byte alignment.
This enables direct compatibility with D3D12 command signature layouts.

### Valid Usage
  * 
    The `pipelineBindPoint` must be
    `VK_PIPELINE_BIND_POINT_GRAPHICS`
    or `VK_PIPELINE_BIND_POINT_COMPUTE`
  * 
    `tokenCount` must be greater than `0` and less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxIndirectCommandsTokenCount`
  * 
    If `pTokens` contains an entry of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SHADER_GROUP_NV` it must be the
    first element of the array and there must be only a single element of
    such token type
  * 
    If `pTokens` contains an entry of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PIPELINE_NV` it must be the first
    element of the array and there must be only a single element of such
    token type
  * 
    If `pTokens` contains an entry of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_STATE_FLAGS_NV` there must be only
    a single element of such token type
  * 
    All state tokens in `pTokens` must occur before any action command
    tokens (`VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_NV`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_INDEXED_NV`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_TASKS_NV`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_NV`
    , `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DISPATCH_NV`
    )
  * 
    The content of `pTokens` must include one single action command
    token that is compatible with the `pipelineBindPoint`
  * 
    `streamCount` must be greater than `0` and less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxIndirectCommandsStreamCount`
  * 
    Each element of `pStreamStrides` must be greater than `0` and less
    than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxIndirectCommandsStreamStride`.
    Furthermore the alignment of each token input must be ensured
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_COMPUTE` then
    the [[VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedCompute`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedCompute)
    feature must be enabled
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_COMPUTE` then
    the state tokens in `pTokens` must only include
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DISPATCH_NV`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PIPELINE_NV`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_NV`,
    or `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`
  * 
    If `pipelineBindPoint` is `VK_PIPELINE_BIND_POINT_COMPUTE` and
    `pTokens` includes
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PIPELINE_NV`, then the
    [[VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md)::`deviceGeneratedComputePipelines`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceGeneratedComputePipelines)
    feature must be enabled

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INDIRECT_COMMANDS_LAYOUT_CREATE_INFO_NV`
*  `pNext` must be `NULL`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkIndirectCommandsLayoutUsageFlagBitsNV](VkIndirectCommandsLayoutUsageFlagBitsNV.md) values
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  `pTokens` must be a valid pointer to an array of `tokenCount` valid [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md) structures
*  `pStreamStrides` must be a valid pointer to an array of `streamCount` `uint32_t` values
*  `tokenCount` must be greater than `0`
*  `streamCount` must be greater than `0`

## See Also

reflink:VK_NV_device_generated_commands, [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), tlink:VkIndirectCommandsLayoutUsageFlagsNV, `VkPipelineBindPoint`, [VkStructureType](VkStructureType.md), [vkCreateIndirectCommandsLayoutNV](vkCreateIndirectCommandsLayoutNV.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectCommandsLayoutCreateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), [VkIndirectCommandsLayoutUsageFlagBitsNV](VkIndirectCommandsLayoutUsageFlagBitsNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV](VkPhysicalDeviceDeviceGeneratedCommandsComputeFeaturesNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md), [VkStructureType](VkStructureType.md), [vkCreateIndirectCommandsLayoutNV](vkCreateIndirectCommandsLayoutNV.md).

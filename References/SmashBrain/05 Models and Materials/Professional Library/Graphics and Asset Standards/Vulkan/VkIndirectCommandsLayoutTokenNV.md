---
title: "VkIndirectCommandsLayoutTokenNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectCommandsLayoutTokenNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectCommandsLayoutTokenNV - Struct specifying the details of an indirect command layout token

## C Specification

The `VkIndirectCommandsLayoutTokenNV` structure specifies details to the
function arguments that need to be known at layout creation time:

```c
typedef struct VkIndirectCommandsLayoutTokenNV {
    VkStructureType                  sType;
    const void*                      pNext;
    VkIndirectCommandsTokenTypeNV    tokenType;
    uint32_t                         stream;
    uint32_t                         offset;
    uint32_t                         vertexBindingUnit;
    VkBool32                         vertexDynamicStride;
    VkPipelineLayout                 pushconstantPipelineLayout;
    VkShaderStageFlags               pushconstantShaderStageFlags;
    uint32_t                         pushconstantOffset;
    uint32_t                         pushconstantSize;
    VkIndirectStateFlagsNV           indirectStateFlags;
    uint32_t                         indexTypeCount;
    const VkIndexType*               pIndexTypes;
    const uint32_t*                  pIndexTypeValues;
} VkIndirectCommandsLayoutTokenNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `tokenType` is a `VkIndirectCommandsTokenTypeNV` specifying the
    token command type.
  * `stream` is the index of the input stream containing the token
    argument data.
  * `offset` is a relative starting offset within the input stream
    memory for the token argument data.
  * `vertexBindingUnit` is used for the vertex buffer binding command.
  * `vertexDynamicStride` sets if the vertex buffer stride is provided
    by the binding command rather than the current bound graphics pipeline
    state.
  * `pushconstantPipelineLayout` is the [VkPipelineLayout](VkPipelineLayout.md) used for
    the push constant command.
  * `pushconstantShaderStageFlags` are the shader stage flags used for
    the push constant command.
  * `pushconstantOffset` is the offset used for the push constant
    command.
  * `pushconstantSize` is the size used for the push constant command.
  * `indirectStateFlags` is a tlink:VkIndirectStateFlagsNV bitfield
    indicating the active states for the state flag command.
  * `indexTypeCount` is the optional size of the `pIndexTypes` and
    `pIndexTypeValues` array pairings.
    If not zero, it allows to register a custom `uint32_t` value to be
    treated as specific `VkIndexType`.
  * `pIndexTypes` is the used `VkIndexType` for the corresponding
    `uint32_t` value entry in `pIndexTypeValues`.

## Description

### Valid Usage
  * 
    `stream` must be smaller than
    [VkIndirectCommandsLayoutCreateInfoNV](VkIndirectCommandsLayoutCreateInfoNV.md)::`streamCount`
  * 
    `offset` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxIndirectCommandsTokenOffset`
  * 
    `offset` must be aligned to the scalar alignment of `tokenType`
    or `minIndirectCommandsBufferOffsetAlignment`, whichever is lower
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_VERTEX_BUFFER_NV`,
    `vertexBindingUnit` must stay within device supported limits for
    the appropriate commands
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`,
    `pushconstantPipelineLayout` must be valid
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`,
    `pushconstantOffset` must be a multiple of `4`
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`,
    `pushconstantSize` must be a multiple of `4`
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`,
    `pushconstantOffset` must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPushConstantsSize`
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`,
    `pushconstantSize` must be less than or equal to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxPushConstantsSize` minus
    `pushconstantOffset`
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`, for each byte in
    the range specified by `pushconstantOffset` and
    `pushconstantSize` and for each shader stage in
    `pushconstantShaderStageFlags`, there must be a push constant range
    in `pushconstantPipelineLayout` that includes that byte and that
    stage
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`, for each byte in
    the range specified by `pushconstantOffset` and
    `pushconstantSize` and for each push constant range that overlaps
    that byte, `pushconstantShaderStageFlags` must include all stages
    in that push constant range's
    [VkPushConstantRange](VkPushConstantRange.md)::`stageFlags`
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_STATE_FLAGS_NV`,
    `indirectStateFlags` must not be `0`
  * 
    If `tokenType` is
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_NV`,
    [VkIndirectCommandsLayoutPushDataTokenNV](VkIndirectCommandsLayoutPushDataTokenNV.md)::`pushDataSize` must
    be greater than `0`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INDIRECT_COMMANDS_LAYOUT_TOKEN_NV`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkIndirectCommandsLayoutPushDataTokenNV](VkIndirectCommandsLayoutPushDataTokenNV.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `tokenType` must be a valid `VkIndirectCommandsTokenTypeNV` value
*  If `pushconstantPipelineLayout` is not dlink:VK_NULL_HANDLE, `pushconstantPipelineLayout` must be a valid [VkPipelineLayout](VkPipelineLayout.md) handle
*  If `pushconstantShaderStageFlags` is not `0`, `pushconstantShaderStageFlags` must be a valid combination of [VkShaderStageFlagBits](VkShaderStageFlagBits.md) values
*  If `indirectStateFlags` is not `0`, `indirectStateFlags` must be a valid combination of `VkIndirectStateFlagBitsNV` values
*  If `indexTypeCount` is not `0`, `pIndexTypes` must be a valid pointer to an array of `indexTypeCount` valid `VkIndexType` values
*  If `indexTypeCount` is not `0`, `pIndexTypeValues` must be a valid pointer to an array of `indexTypeCount` `uint32_t` values

## See Also

reflink:VK_NV_device_generated_commands, `VkBool32`, `VkIndexType`, [VkIndirectCommandsLayoutCreateInfoNV](VkIndirectCommandsLayoutCreateInfoNV.md), `VkIndirectCommandsTokenTypeNV`, tlink:VkIndirectStateFlagsNV, [VkPipelineLayout](VkPipelineLayout.md), tlink:VkShaderStageFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectCommandsLayoutTokenNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectCommandsLayoutCreateInfoNV](VkIndirectCommandsLayoutCreateInfoNV.md), [VkIndirectCommandsLayoutPushDataTokenNV](VkIndirectCommandsLayoutPushDataTokenNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPipelineLayout](VkPipelineLayout.md), [VkPushConstantRange](VkPushConstantRange.md), [VkShaderStageFlagBits](VkShaderStageFlagBits.md), [VkStructureType](VkStructureType.md).

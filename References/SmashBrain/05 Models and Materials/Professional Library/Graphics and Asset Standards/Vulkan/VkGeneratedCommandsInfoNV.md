---
title: "VkGeneratedCommandsInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkGeneratedCommandsInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkGeneratedCommandsInfoNV - Structure specifying parameters for the generation of commands

## C Specification

The `VkGeneratedCommandsInfoNV` structure is defined as:

```c
typedef struct VkGeneratedCommandsInfoNV {
    VkStructureType                      sType;
    const void*                          pNext;
    VkPipelineBindPoint                  pipelineBindPoint;
    VkPipeline                           pipeline;
    VkIndirectCommandsLayoutNV           indirectCommandsLayout;
    uint32_t                             streamCount;
    const VkIndirectCommandsStreamNV*    pStreams;
    uint32_t                             sequencesCount;
    VkBuffer                             preprocessBuffer;
    VkDeviceSize                         preprocessOffset;
    VkDeviceSize                         preprocessSize;
    VkBuffer                             sequencesCountBuffer;
    VkDeviceSize                         sequencesCountOffset;
    VkBuffer                             sequencesIndexBuffer;
    VkDeviceSize                         sequencesIndexOffset;
} VkGeneratedCommandsInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pipelineBindPoint` is the `VkPipelineBindPoint` used for the
    `pipeline`.
  * `pipeline` is the `VkPipeline` used in the generation and
    execution process.
  * `indirectCommandsLayout` is the `VkIndirectCommandsLayoutNV`
    that provides the command sequence to generate.
  * `streamCount` defines the number of input streams.
  * `pStreams` is a pointer to an array of `streamCount`
    `VkIndirectCommandsStreamNV` structures providing the input data for
    the tokens used in `indirectCommandsLayout`.
  * `sequencesCount` is the maximum number of sequences to reserve.
    If `sequencesCountBuffer` is dlink:VK_NULL_HANDLE, this is also the
    actual number of sequences generated.
  * `preprocessBuffer` is the `VkBuffer` that is used for
    preprocessing the input data for execution.
    If this structure is used with [vkCmdExecuteGeneratedCommandsNV](vkCmdExecuteGeneratedCommandsNV.md)
    with its `isPreprocessed` set to `VK_TRUE`, then the
    preprocessing step is skipped and data in this buffer will not be
    modified.
    The contents and the layout of this buffer are opaque to applications
    and must not be modified outside functions related to device-generated
    commands or copied to another buffer for reuse.
  * `preprocessOffset` is the byte offset into `preprocessBuffer`
    where the preprocessed data is stored.
  * `preprocessSize` is the maximum byte size within the
    `preprocessBuffer` after the `preprocessOffset` that is
    available for preprocessing.
  * `sequencesCountBuffer` is a `VkBuffer` in which the actual
    number of sequences is provided as single `uint32_t` value.
  * `sequencesCountOffset` is the byte offset into
    `sequencesCountBuffer` where the count value is stored.
  * `sequencesIndexBuffer` is a `VkBuffer` that encodes the used
    sequence indices as `uint32_t` array.
  * `sequencesIndexOffset` is the byte offset into
    `sequencesIndexBuffer` where the index values start.

## Description

### Valid Usage
  * 
    The provided `pipeline` must match the pipeline bound at execution
    time
  * 
    If the `indirectCommandsLayout` uses a token of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SHADER_GROUP_NV`, then the
    `pipeline` must have been created with multiple shader groups
  * 
    If the `indirectCommandsLayout` uses a token of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SHADER_GROUP_NV`, then the
    `pipeline` must have been created with
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV` set in
    [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md)::`flags`
  * 
    If the `indirectCommandsLayout` uses a token of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_NV`, then the
    `pipeline`'s [VkPipelineLayout](VkPipelineLayout.md) must match the
    [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md)::`pushconstantPipelineLayout`
  * 
    `streamCount` must match the `indirectCommandsLayout`'s
    `streamCount`
  * 
    If `pipelineBindPoint` is of type
    `VK_PIPELINE_BIND_POINT_COMPUTE`, then the `pipeline` must have
    been created with the flag
    `VK_PIPELINE_CREATE_INDIRECT_BINDABLE_BIT_NV`
  * 
    If `pipelineBindPoint` is of type
    `VK_PIPELINE_BIND_POINT_COMPUTE`, then the `pipeline` must have
    been created with a [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md)
    structure specifying a valid address where its metadata will be saved
  * 
    If `pipelineBindPoint` is of type
    `VK_PIPELINE_BIND_POINT_COMPUTE`, then
    [vkCmdUpdatePipelineIndirectBufferNV](vkCmdUpdatePipelineIndirectBufferNV.md) must have been called on that
    pipeline to save its metadata to a device address
  * 
    If `pipelineBindPoint` is of type
    `VK_PIPELINE_BIND_POINT_COMPUTE`, and if
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PIPELINE_NV` is used, then
    `pipeline` must be dlink:VK_NULL_HANDLE
  * 
    `sequencesCount` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`maxIndirectSequenceCount`
    and
    [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md)::`maxSequencesCount`
    that was used to determine the `preprocessSize`
  * 
    `preprocessBuffer` must have the
    `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` bit set in its usage flag
  * 
    `preprocessOffset` must be aligned to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`minIndirectCommandsBufferOffsetAlignment`
  * 
    If `preprocessBuffer` is non-sparse then it must be bound
    completely and contiguously to a single `VkDeviceMemory` object
  * 
    `preprocessSize` must be at least equal to the memory requirement's
    size returned by [vkGetGeneratedCommandsMemoryRequirementsNV](vkGetGeneratedCommandsMemoryRequirementsNV.md) using
    the matching inputs (`indirectCommandsLayout`, ...) as within this
    structure
  * 
    `sequencesCountBuffer` can be set if the actual used count of
    sequences is sourced from the provided buffer.
    In that case the `sequencesCount` serves as upper bound
  * 
    If `sequencesCountBuffer` is not dlink:VK_NULL_HANDLE, its usage
    flag must have the `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` bit set
  * 
    If `sequencesCountBuffer` is not dlink:VK_NULL_HANDLE,
    `sequencesCountOffset` must be aligned to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`minSequencesCountBufferOffsetAlignment`
  * 
    If `sequencesCountBuffer` is not dlink:VK_NULL_HANDLE and is
    non-sparse then it must be bound completely and contiguously to a
    single `VkDeviceMemory` object
  * 
    If `indirectCommandsLayout`'s
    `VK_INDIRECT_COMMANDS_LAYOUT_USAGE_INDEXED_SEQUENCES_BIT_NV` is set,
    `sequencesIndexBuffer` must be set otherwise it must be
    dlink:VK_NULL_HANDLE
  * 
    If `sequencesIndexBuffer` is not dlink:VK_NULL_HANDLE, its usage
    flag must have the `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` bit set
  * 
    If `sequencesIndexBuffer` is not dlink:VK_NULL_HANDLE,
    `sequencesIndexOffset` must be aligned to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md)::`minSequencesIndexBufferOffsetAlignment`
  * 
    If `sequencesIndexBuffer` is not dlink:VK_NULL_HANDLE and is
    non-sparse then it must be bound completely and contiguously to a
    single `VkDeviceMemory` object
  * 
    If the `indirectCommandsLayout` uses a token of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_TASKS_NV`, then the
    `pipeline` must contain a shader stage using the `MeshNV`
    {ExecutionModel}
  * 
    If the `indirectCommandsLayout` uses a token of
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_NV`, then the
    `pipeline` must contain a shader stage using the `MeshEXT`
    {ExecutionModel}

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_GENERATED_COMMANDS_INFO_NV`
*  `pNext` must be `NULL`
*  `pipelineBindPoint` must be a valid `VkPipelineBindPoint` value
*  If `pipeline` is not dlink:VK_NULL_HANDLE, `pipeline` must be a valid `VkPipeline` handle
*  `indirectCommandsLayout` must be a valid `VkIndirectCommandsLayoutNV` handle
*  `pStreams` must be a valid pointer to an array of `streamCount` valid `VkIndirectCommandsStreamNV` structures
*  `preprocessBuffer` must be a valid `VkBuffer` handle
*  If `sequencesCountBuffer` is not dlink:VK_NULL_HANDLE, `sequencesCountBuffer` must be a valid `VkBuffer` handle
*  If `sequencesIndexBuffer` is not dlink:VK_NULL_HANDLE, `sequencesIndexBuffer` must be a valid `VkBuffer` handle
*  `streamCount` must be greater than `0`
*  Each of `indirectCommandsLayout`, `pipeline`, `preprocessBuffer`, `sequencesCountBuffer`, and `sequencesIndexBuffer` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_NV_device_generated_commands, `VkBuffer`, `VkDeviceSize`, `VkIndirectCommandsLayoutNV`, `VkIndirectCommandsStreamNV`, `VkPipeline`, `VkPipelineBindPoint`, [VkStructureType](VkStructureType.md), [vkCmdExecuteGeneratedCommandsNV](vkCmdExecuteGeneratedCommandsNV.md), `vkCmdPreprocessGeneratedCommandsNV`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkGeneratedCommandsInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkComputePipelineIndirectBufferInfoNV](VkComputePipelineIndirectBufferInfoNV.md), [VkGeneratedCommandsMemoryRequirementsInfoNV](VkGeneratedCommandsMemoryRequirementsInfoNV.md), [VkGraphicsPipelineCreateInfo](VkGraphicsPipelineCreateInfo.md), [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesNV.md), [VkPipelineLayout](VkPipelineLayout.md), [VkStructureType](VkStructureType.md), [vkCmdExecuteGeneratedCommandsNV](vkCmdExecuteGeneratedCommandsNV.md), [vkCmdUpdatePipelineIndirectBufferNV](vkCmdUpdatePipelineIndirectBufferNV.md), [vkGetGeneratedCommandsMemoryRequirementsNV](vkGetGeneratedCommandsMemoryRequirementsNV.md).

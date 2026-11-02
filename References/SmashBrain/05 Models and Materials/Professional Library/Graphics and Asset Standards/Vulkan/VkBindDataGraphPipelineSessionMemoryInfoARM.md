---
title: "VkBindDataGraphPipelineSessionMemoryInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc"
license: "CC-BY-4.0"
---

# VkBindDataGraphPipelineSessionMemoryInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/VK_ARM_data_graph/graphs.adoc). Copyright 2022-2025 Arm Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBindDataGraphPipelineSessionMemoryInfoARM - Structure describing how to bind a data graph pipeline session to memory

## C Specification

The `VkBindDataGraphPipelineSessionMemoryInfoARM` structure is defined
as:

```c
typedef struct VkBindDataGraphPipelineSessionMemoryInfoARM {
    VkStructureType                           sType;
    const void*                               pNext;
    VkDataGraphPipelineSessionARM             session;
    VkDataGraphPipelineSessionBindPointARM    bindPoint;
    uint32_t                                  objectIndex;
    VkDeviceMemory                            memory;
    VkDeviceSize                              memoryOffset;
} VkBindDataGraphPipelineSessionMemoryInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `session` is the data graph pipeline session to be attached to
    memory.
  * `bindPoint` is the data graph pipeline session bind point to which
    `memory` is to be attached.
  * `objectIndex` is the index of the object for `bindPoint` at
    which `memory` is to be attached.
  * `memory` is a `VkDeviceMemory` object describing the device
    memory to attach.
  * `memoryOffset` is the start offset of the region of `memory`
    which is to be bound to the data graph pipeline session.

## Description

### Valid Usage
  * 
    `session` must not have been bound to a memory object for
    `bindPoint`
  * 
    `bindPoint` must have been returned as part of a
    `VkDataGraphPipelineSessionBindPointRequirementARM` whose
    `bindPointType` member is
    `VK_DATA_GRAPH_PIPELINE_SESSION_BIND_POINT_TYPE_MEMORY_ARM` by a
    prior call to [vkGetDataGraphPipelineSessionMemoryRequirementsARM](vkGetDataGraphPipelineSessionMemoryRequirementsARM.md)
    for `session`
  * 
    `memoryOffset` must be less than the size of `memory`
  * 
    `memory` must have been allocated using one of the memory types
    allowed in the `memoryTypeBits` member of the
    `VkMemoryRequirements` structure returned from a call to
    [vkGetDataGraphPipelineSessionMemoryRequirementsARM](vkGetDataGraphPipelineSessionMemoryRequirementsARM.md) with
    `session`
  * 
    `memoryOffset` must be an integer multiple of the `alignment`
    member of the `VkMemoryRequirements` structure returned from a call
    to [vkGetDataGraphPipelineSessionMemoryRequirementsARM](vkGetDataGraphPipelineSessionMemoryRequirementsARM.md) with
    `session`
  * 
    The `size` member of the `VkMemoryRequirements` structure
    returned from a call to
    [vkGetDataGraphPipelineSessionMemoryRequirementsARM](vkGetDataGraphPipelineSessionMemoryRequirementsARM.md) with
    `session` must be less than or equal to the size of `memory`
    minus `memoryOffset`
  * 
    If `session` was created with the
    `VK_DATA_GRAPH_PIPELINE_SESSION_CREATE_PROTECTED_BIT_ARM` bit set,
    the session must be bound to a memory object allocated with a memory
    type that reports `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If `session` was created with the
    `VK_DATA_GRAPH_PIPELINE_SESSION_CREATE_PROTECTED_BIT_ARM` bit not
    set, the session must not be bound to a memory object allocated with a
    memory type that reports `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    `objectIndex` must be less than the value of `numObjects`
    returned by [vkGetDataGraphPipelineSessionBindPointRequirementsARM](vkGetDataGraphPipelineSessionBindPointRequirementsARM.md)
    for `bindPoint`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_DATA_GRAPH_PIPELINE_SESSION_MEMORY_INFO_ARM`
*  `pNext` must be `NULL`
*  `session` must be a valid `VkDataGraphPipelineSessionARM` handle
*  `bindPoint` must be a valid `VkDataGraphPipelineSessionBindPointARM` value
*  `memory` must be a valid `VkDeviceMemory` handle
*  Both of `memory`, and `session` must have been created, allocated, or retrieved from the same `VkDevice`

## See Also

reflink:VK_ARM_data_graph, `VkDataGraphPipelineSessionARM`, `VkDataGraphPipelineSessionBindPointARM`, `VkDeviceMemory`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), `vkBindDataGraphPipelineSessionMemoryARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindDataGraphPipelineSessionMemoryInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkGetDataGraphPipelineSessionBindPointRequirementsARM](vkGetDataGraphPipelineSessionBindPointRequirementsARM.md), [vkGetDataGraphPipelineSessionMemoryRequirementsARM](vkGetDataGraphPipelineSessionMemoryRequirementsARM.md).

---
title: "VkIndirectCommandsLayoutTokenEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectCommandsLayoutTokenEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectCommandsLayoutTokenEXT - Struct specifying the details of an indirect command layout token

## C Specification

The `VkIndirectCommandsLayoutTokenEXT` structure specifies details to
the function arguments that need to be known at layout creation time:

```c
typedef struct VkIndirectCommandsLayoutTokenEXT {
    VkStructureType                   sType;
    const void*                       pNext;
    VkIndirectCommandsTokenTypeEXT    type;
    VkIndirectCommandsTokenDataEXT    data;
    uint32_t                          offset;
} VkIndirectCommandsLayoutTokenEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `type` specifies the `VkIndirectCommandsTokenTypeEXT` for
    `data`.
  * `data` specifies a [VkIndirectCommandsTokenDataEXT](VkIndirectCommandsTokenDataEXT.md) containing
    token-specific details for command execution.
    It is ignored if `type` does not match any member of the
    [VkIndirectCommandsTokenDataEXT](VkIndirectCommandsTokenDataEXT.md) union.
  * `offset` is the relative byte offset for the token within one
    sequence of the indirect buffer.
    The data stored at that offset is the command data for the token, e.g.
    `VkDispatchIndirectCommand`.

## Description

### Valid Usage
  * 
    `offset` must be less than or equal to
    [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`maxIndirectCommandsTokenOffset`
  * 
    `offset` must be aligned to `4`
  * 
    If [`meshShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-meshShader) or [`taskShader`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-taskShader) are not enabled, `type` must not be
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_EXT`,
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_NV_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_NV_EXT`
  * 
    If the [`rayTracingMaintenance1`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-rayTracingMaintenance1)
    feature is not enabled, `type` must not be
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_TRACE_RAYS2_EXT`
  * 
    If [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`deviceGeneratedCommandsMultiDrawIndirectCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-deviceGeneratedCommandsMultiDrawIndirectCount)
    is not supported, `type` must not be
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_INDEXED_COUNT_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_COUNT_EXT`
  * 
    If [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`deviceGeneratedCommandsMultiDrawIndirectCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-deviceGeneratedCommandsMultiDrawIndirectCount)
    is not supported, `type` must not be
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_EXT`
  * 
    If [[VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md)::`deviceGeneratedCommandsMultiDrawIndirectCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-deviceGeneratedCommandsMultiDrawIndirectCount)
    is not supported, `type` must not be
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_DRAW_MESH_TASKS_COUNT_NV_EXT`
  * 
    If the [`descriptorHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-descriptorHeap) feature is not
    enabled, `type` must not be
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`
  * 
    If `type` is `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT` or
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`
    `VkIndirectCommandsPushConstantTokenEXT`::`updateRange`.shaderStages
    must be `VK_SHADER_STAGE_ALL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INDIRECT_COMMANDS_LAYOUT_TOKEN_EXT`
*  `type` must be a valid `VkIndirectCommandsTokenTypeEXT` value
*  If `type` is `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT`, `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT`, `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT`, or `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`, the `pPushConstant` member of `data` must be a valid pointer to a valid `VkIndirectCommandsPushConstantTokenEXT` structure
*  If `type` is `VK_INDIRECT_COMMANDS_TOKEN_TYPE_VERTEX_BUFFER_EXT`, the `pVertexBuffer` member of `data` must be a valid pointer to a valid `VkIndirectCommandsVertexBufferTokenEXT` structure
*  If `type` is `VK_INDIRECT_COMMANDS_TOKEN_TYPE_INDEX_BUFFER_EXT`, the `pIndexBuffer` member of `data` must be a valid pointer to a valid `VkIndirectCommandsIndexBufferTokenEXT` structure
*  If `type` is `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT`, the `pExecutionSet` member of `data` must be a valid pointer to a valid `VkIndirectCommandsExecutionSetTokenEXT` structure

## See Also

reflink:VK_EXT_device_generated_commands, [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md), [VkIndirectCommandsTokenDataEXT](VkIndirectCommandsTokenDataEXT.md), `VkIndirectCommandsTokenTypeEXT`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectCommandsLayoutTokenEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectCommandsLayoutCreateInfoEXT](VkIndirectCommandsLayoutCreateInfoEXT.md), [VkIndirectCommandsTokenDataEXT](VkIndirectCommandsTokenDataEXT.md), [VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT](VkPhysicalDeviceDeviceGeneratedCommandsPropertiesEXT.md), [VkStructureType](VkStructureType.md).

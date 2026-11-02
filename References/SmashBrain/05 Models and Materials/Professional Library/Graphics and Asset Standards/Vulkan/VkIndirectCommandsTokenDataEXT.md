---
title: "VkIndirectCommandsTokenDataEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectCommandsTokenDataEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectCommandsTokenDataEXT - Union specifying the token-specific details of an indirect command layout token

## C Specification

The `VkIndirectCommandsTokenDataEXT` structure provides token-specific
details used to generate the indirect execution layout.

```c
typedef union VkIndirectCommandsTokenDataEXT {
    const VkIndirectCommandsPushConstantTokenEXT*    pPushConstant;
    const VkIndirectCommandsVertexBufferTokenEXT*    pVertexBuffer;
    const VkIndirectCommandsIndexBufferTokenEXT*     pIndexBuffer;
    const VkIndirectCommandsExecutionSetTokenEXT*    pExecutionSet;
} VkIndirectCommandsTokenDataEXT;
```

## Members

  * `pPushConstant` is a pointer to a
    `VkIndirectCommandsPushConstantTokenEXT` structure needed for
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_CONSTANT_EXT`,
`VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_EXT`, `VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_SEQUENCE_INDEX_EXT`,
    and `VK_INDIRECT_COMMANDS_TOKEN_TYPE_SEQUENCE_INDEX_EXT` tokens
  * `pVertexBuffer` is a pointer to a
    `VkIndirectCommandsVertexBufferTokenEXT` structure needed for
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_VERTEX_BUFFER_EXT` tokens
  * `pIndexBuffer` is a pointer to a
    `VkIndirectCommandsIndexBufferTokenEXT` structure needed for
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_INDEX_BUFFER_EXT` tokens
  * `pExecutionSet` is a pointer to a
    `VkIndirectCommandsExecutionSetTokenEXT` structure needed for
    `VK_INDIRECT_COMMANDS_TOKEN_TYPE_EXECUTION_SET_EXT` tokens

## Description

The appropriate member of the union must be set for each token.

The following code provides detailed information on how an individual
sequence is processed.
For valid usage, all restrictions from the regular commands apply.

## See Also

reflink:VK_EXT_device_generated_commands, `VkIndirectCommandsExecutionSetTokenEXT`, `VkIndirectCommandsIndexBufferTokenEXT`, [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md), `VkIndirectCommandsPushConstantTokenEXT`, `VkIndirectCommandsVertexBufferTokenEXT`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectCommandsTokenDataEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectCommandsLayoutTokenEXT](VkIndirectCommandsLayoutTokenEXT.md).

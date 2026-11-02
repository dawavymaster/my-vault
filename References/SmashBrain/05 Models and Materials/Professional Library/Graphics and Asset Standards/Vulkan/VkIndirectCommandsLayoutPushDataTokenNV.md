---
title: "VkIndirectCommandsLayoutPushDataTokenNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc"
license: "CC-BY-4.0"
---

# VkIndirectCommandsLayoutPushDataTokenNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/device_generated_commands/generatedcommands.adoc). Copyright (c) 2019-2020 NVIDIA Corporation Copyright (c) 2024 VALVE Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkIndirectCommandsLayoutPushDataTokenNV - Struct specifying the details of an indirect push data command layout token

## C Specification

The `VkIndirectCommandsLayoutPushDataTokenNV` structure specifies
details to the function arguments that need to be known at layout creation
time:

```c
typedef struct VkIndirectCommandsLayoutPushDataTokenNV {
    VkStructureType    sType;
    const void*        pNext;
    uint32_t           pushDataOffset;
    uint32_t           pushDataSize;
} VkIndirectCommandsLayoutPushDataTokenNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pushDataOffset` is the offset used for the push data command.
  * `pushDataSize` is the size used for the push data command.

## Description

If this structure is in the `pNext` chain of
[VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), and
[VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md)::`tokenType` is set to
`VK_INDIRECT_COMMANDS_TOKEN_TYPE_PUSH_DATA_NV`, this structure defines a
push data command layout token.

If this structure is not provided, it is equivalent to setting
`pushDataOffset` and `pushDataSize` to 0.

### Valid Usage
  * 
    The sum of `pushDataOffset` and `pushDataSize` must be less
    than [`maxPushDataSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxPushDataSize)
  * 
    `pushDataOffset` must be a multiple of 4
  * 
    `pushDataSize` must be a multiple of 4

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_INDIRECT_COMMANDS_LAYOUT_PUSH_DATA_TOKEN_NV`

### Structure Chaining
Extends the structure::
  * [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md)

## See Also

reflink:VK_EXT_descriptor_heap, reflink:VK_NV_device_generated_commands, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkIndirectCommandsLayoutPushDataTokenNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkIndirectCommandsLayoutTokenNV](VkIndirectCommandsLayoutTokenNV.md), [VkStructureType](VkStructureType.md).

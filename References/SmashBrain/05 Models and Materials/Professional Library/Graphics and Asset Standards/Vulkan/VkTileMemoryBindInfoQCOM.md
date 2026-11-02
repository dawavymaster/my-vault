---
title: "VkTileMemoryBindInfoQCOM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkTileMemoryBindInfoQCOM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkTileMemoryBindInfoQCOM - Structure specifying tile memory to bind

## C Specification

The `VkTileMemoryBindInfoQCOM` structure is defined as:

```c
typedef struct VkTileMemoryBindInfoQCOM {
    VkStructureType    sType;
    const void*        pNext;
    VkDeviceMemory     memory;
} VkTileMemoryBindInfoQCOM;
```

## Members

  * `memory` is the tile memory object to be bound.

## Description

`memory` is used to bind this memory object to tile memory for all
subsequent commands in the `commandBuffer`.
Tile memory contents for ranges in the heap outside the bound `memory`
are discarded and become undefined: for the [active
_tile memory scope_](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-tile-heaps) if an action command is executed.

For secondary command buffers executing within a render pass instance, the
active bound tile memory object is provided with this structure included in
the `pNext` chain of [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md).

If this structure was not specified since recording started for
`commandBuffer`, no tile memory is bound to the command buffer and all
contents become undefined: for the _tile memory scope_ if an action command
is executed.

### Valid Usage
  * 
    `memory` must have been allocated from a `VkMemoryHeap` with
    the `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_TILE_MEMORY_BIND_INFO_QCOM`
*  `memory` must be a valid `VkDeviceMemory` handle

### Structure Chaining
Extends the structure::
  * [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md)

## See Also

reflink:VK_QCOM_tile_memory_heap, `VkDeviceMemory`, [VkStructureType](VkStructureType.md), `vkCmdBindTileMemoryQCOM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkTileMemoryBindInfoQCOM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkCommandBufferInheritanceInfo](VkCommandBufferInheritanceInfo.md), [VkStructureType](VkStructureType.md).

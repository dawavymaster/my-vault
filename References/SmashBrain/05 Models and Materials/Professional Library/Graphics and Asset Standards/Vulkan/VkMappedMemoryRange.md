---
title: "VkMappedMemoryRange"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMappedMemoryRange

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMappedMemoryRange - Structure specifying a mapped memory range

## C Specification

The `VkMappedMemoryRange` structure is defined as:

```c
typedef struct VkMappedMemoryRange {
    VkStructureType    sType;
    const void*        pNext;
    VkDeviceMemory     memory;
    VkDeviceSize       offset;
    VkDeviceSize       size;
} VkMappedMemoryRange;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `memory` is the memory object to which this range belongs.
  * `offset` is the zero-based byte offset from the beginning of the
    memory object.
  * `size` is either the size of the range, or `VK_WHOLE_SIZE` to
    affect the range from `offset` to the end of the current mapping of
    the allocation.

## Description

### Valid Usage
  * 
    `memory` must be currently host mapped
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `offset` and
    `size` must specify a range contained within the currently mapped
    range of `memory`
  * 
    If `size` is equal to `VK_WHOLE_SIZE`, `offset` must be
    within the currently mapped range of `memory`
  * 
    `offset` must be a multiple of
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`nonCoherentAtomSize`
  * 
    If `size` is equal to `VK_WHOLE_SIZE`, the end of the current
    mapping of `memory` must either be a multiple of
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`nonCoherentAtomSize` bytes from the
    beginning of the memory object, or be equal to the end of the memory
    object
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must
    either be a multiple of
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`nonCoherentAtomSize`, or `offset`
    plus `size` must equal the size of `memory`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MAPPED_MEMORY_RANGE`
*  `pNext` must be `NULL`
*  `memory` must be a valid `VkDeviceMemory` handle

## See Also

reflink:VK_VERSION_1_0, `VkDeviceMemory`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkFlushMappedMemoryRanges](vkFlushMappedMemoryRanges.md), [vkInvalidateMappedMemoryRanges](vkInvalidateMappedMemoryRanges.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMappedMemoryRange).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkStructureType](VkStructureType.md), [vkFlushMappedMemoryRanges](vkFlushMappedMemoryRanges.md), [vkInvalidateMappedMemoryRanges](vkInvalidateMappedMemoryRanges.md).

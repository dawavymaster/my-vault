---
title: "VkMemoryMapInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryMapInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkMemoryMapInfo - Structure containing parameters of a memory map operation

## C Specification

The `VkMemoryMapInfo` structure is defined as:

```c
typedef struct VkMemoryMapInfo {
    VkStructureType     sType;
    const void*         pNext;
    VkMemoryMapFlags    flags;
    VkDeviceMemory      memory;
    VkDeviceSize        offset;
    VkDeviceSize        size;
} VkMemoryMapInfo;
```

```c
typedef VkMemoryMapInfo VkMemoryMapInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of `VkMemoryMapFlagBits` specifying
    additional parameters of the memory map operation.
  * `memory` is the `VkDeviceMemory` object to be mapped.
  * `offset` is a zero-based byte offset from the beginning of the
    memory object.
  * `size` is the size of the memory range to map, or
    `VK_WHOLE_SIZE` to map from `offset` to the end of the
    allocation.

## Description

### Valid Usage
  * 
    `memory` must not be currently host mapped
  * 
    `offset` must be less than the size of `memory`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    greater than `0`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    less than or equal to the size of the `memory` minus `offset`
  * 
    `memory` must have been created with a memory type that reports
    `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT`
  * 
    `memory` must not have been allocated with multiple instances
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags`, the
    [`memoryMapPlaced`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-memoryMapPlaced) feature must be
    enabled
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags`, the
    `pNext` chain must include a [VkMemoryMapPlacedInfoEXT](VkMemoryMapPlacedInfoEXT.md)
    structure and [VkMemoryMapPlacedInfoEXT](VkMemoryMapPlacedInfoEXT.md)::`pPlacedAddress` must
    not be `NULL`
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags` and the
    [`memoryMapRangePlaced`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-memoryMapRangePlaced) feature is
    not enabled, `offset` must be zero
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags` and the
    [`memoryMapRangePlaced`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-memoryMapRangePlaced) feature is
    not enabled, `size` must be `VK_WHOLE_SIZE` or
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`allocationSize`
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags` and the
    [`memoryMapRangePlaced`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-memoryMapRangePlaced) feature is
    enabled, `offset` must be aligned to an integer multiple of
    `VkPhysicalDeviceMapMemoryPlacedPropertiesEXT`::`minPlacedMemoryMapAlignment`
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags` and
    `size` is not `VK_WHOLE_SIZE`, `size` must be aligned to an
    integer multiple of
    `VkPhysicalDeviceMapMemoryPlacedPropertiesEXT`::`minPlacedMemoryMapAlignment`
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags` and
    `size` is `VK_WHOLE_SIZE`,
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`allocationSize` must be aligned to an
    integer multiple of
    `VkPhysicalDeviceMapMemoryPlacedPropertiesEXT`::`minPlacedMemoryMapAlignment`
  * 
    If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in `flags`, the memory
    object must not have been imported from a handle type of
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_ALLOCATION_BIT_EXT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_MAPPED_FOREIGN_MEMORY_BIT_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_MAP_INFO`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkMemoryMapPlacedInfoEXT](VkMemoryMapPlacedInfoEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  If `flags` is not `0`, `flags` must be a valid combination of `VkMemoryMapFlagBits` values
*  `memory` must be a valid `VkDeviceMemory` handle

### {externsynctitle}
* {externsyncprefix} `memory` must be externally synchronized

## See Also

reflink:VK_KHR_map_memory2, reflink:VK_VERSION_1_4, `VkDeviceMemory`, `VkDeviceSize`, tlink:VkMemoryMapFlags, [VkStructureType](VkStructureType.md), [vkMapMemory2](vkMapMemory2.md), [vkMapMemory2](vkMapMemory2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryMapInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkMemoryMapPlacedInfoEXT](VkMemoryMapPlacedInfoEXT.md), [VkStructureType](VkStructureType.md), [vkMapMemory2](vkMapMemory2.md).

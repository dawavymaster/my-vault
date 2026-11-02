---
title: "VkMemoryMapPlacedInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryMapPlacedInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryMapPlacedInfoEXT - Structure containing memory map placement parameters

## C Specification

If `VK_MEMORY_MAP_PLACED_BIT_EXT` is set in
[VkMemoryMapInfo](VkMemoryMapInfo.md)::`flags` and the `pNext` chain of
[VkMemoryMapInfo](VkMemoryMapInfo.md) includes a `VkMemoryMapPlacedInfoEXT` structure,
then that structure specifies the placement address of the memory map.
The implementation will place the memory map at the specified address,
replacing any existing maps in the specified memory range.
Replacing memory maps in this way does not implicitly unmap Vulkan memory
objects.
Instead, the application must ensure no other Vulkan memory objects are
mapped anywhere in the specified virtual address range.
If successful, `ppData` will be set to the same value as
`VkMemoryMapPlacedInfoEXT`::`pPlacedAddress` and [vkMapMemory2](vkMapMemory2.md)
will return `VK_SUCCESS`.
If it cannot place the map at the requested address for any reason, the
memory object is left unmapped and [vkMapMemory2](vkMapMemory2.md) will return
`VK_ERROR_MEMORY_MAP_FAILED`.

The `VkMemoryMapPlacedInfoEXT` structure is defined as:

```c
typedef struct VkMemoryMapPlacedInfoEXT {
    VkStructureType    sType;
    const void*        pNext;
    void*              pPlacedAddress;
} VkMemoryMapPlacedInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pPlacedAddress` is the virtual address at which to place the
    address.
    If [VkMemoryMapInfo](VkMemoryMapInfo.md)::`flags` does not contain
    `VK_MEMORY_MAP_PLACED_BIT_EXT`, this value is ignored.

## Description

### Valid Usage
  * 
    `pPlacedAddress` must be aligned to an integer multiple of
    `VkPhysicalDeviceMapMemoryPlacedPropertiesEXT`::`minPlacedMemoryMapAlignment`
  * 
    The address range specified by `pPlacedAddress` and
    [VkMemoryMapInfo](VkMemoryMapInfo.md)::`size` must not overlap any existing Vulkan
    memory object mapping

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_MAP_PLACED_INFO_EXT`

### Structure Chaining
Extends the structure::
  * [VkMemoryMapInfo](VkMemoryMapInfo.md)

## See Also

reflink:VK_EXT_map_memory_placed, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryMapPlacedInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryMapInfo](VkMemoryMapInfo.md), [VkStructureType](VkStructureType.md), [vkMapMemory2](vkMapMemory2.md).

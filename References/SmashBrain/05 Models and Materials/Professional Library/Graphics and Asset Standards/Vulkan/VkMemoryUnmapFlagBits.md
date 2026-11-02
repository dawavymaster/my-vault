---
title: "VkMemoryUnmapFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryUnmapFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkMemoryUnmapFlagBits - Bitmask specifying additional parameters of a memory unmap

## C Specification

Bits which can be set in `VkMemoryUnmapInfo`::`flags`, specifying
additional properties of a memory unmap, are:

```c
typedef enum VkMemoryUnmapFlagBits {
  // Provided by VK_EXT_map_memory_placed
    VK_MEMORY_UNMAP_RESERVE_BIT_EXT = 0x00000001,
} VkMemoryUnmapFlagBits;
```

```c
typedef VkMemoryUnmapFlagBits VkMemoryUnmapFlagBitsKHR;

```

## Description

  * `VK_MEMORY_UNMAP_RESERVE_BIT_EXT` requests that the virtual address
    range currently occupied by the memory map remain reserved after the
    `vkUnmapMemory2` call completes.
    Future system memory map operations or calls to [vkMapMemory](vkMapMemory.md) or
    [vkMapMemory2](vkMapMemory2.md) will not return addresses in that range unless the
    range has since been unreserved by the client or the mapping is
    explicitly placed in that range by calling [vkMapMemory2](vkMapMemory2.md) with
    `VK_MEMORY_MAP_PLACED_BIT_EXT`, or doing the system memory map
    equivalent.
    When `VK_MEMORY_UNMAP_RESERVE_BIT_EXT` is set, the memory unmap
    operation may fail, in which case the memory object will remain host
    mapped and `vkUnmapMemory2` will return
    `VK_ERROR_MEMORY_MAP_FAILED`.

## See Also

reflink:VK_KHR_map_memory2, reflink:VK_VERSION_1_4, tlink:VkMemoryUnmapFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryUnmapFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkMapMemory](vkMapMemory.md), [vkMapMemory2](vkMapMemory2.md).

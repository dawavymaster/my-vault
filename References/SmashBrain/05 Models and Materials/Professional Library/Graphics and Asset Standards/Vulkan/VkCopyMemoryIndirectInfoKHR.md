---
title: "VkCopyMemoryIndirectInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc"
license: "CC-BY-4.0"
---

# VkCopyMemoryIndirectInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/copies.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2020 Qualcomm Technologies Incorporated Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkCopyMemoryIndirectInfoKHR - Parameters describing indirect copy parameters

## C Specification

The `VkCopyMemoryIndirectInfoKHR` structure is defined as:

```c
typedef struct VkCopyMemoryIndirectInfoKHR {
    VkStructureType                   sType;
    const void*                       pNext;
    VkAddressCopyFlagsKHR             srcCopyFlags;
    VkAddressCopyFlagsKHR             dstCopyFlags;
    uint32_t                          copyCount;
    VkStridedDeviceAddressRangeKHR    copyAddressRange;
} VkCopyMemoryIndirectInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcCopyFlags` is a tlink:VkAddressCopyFlagsKHR value defining the
    copy flags for the source address range.
  * `dstCopyFlags` is a tlink:VkAddressCopyFlagsKHR value defining the
    copy flags for the destination address range.
  * `copyCount` is the number of copies to execute, and can be zero.
  * `copyAddressRange` is a memory region specifying the copy
    parameters.
    It is laid out as an array of `VkCopyMemoryIndirectCommandKHR`
    structures.

## Description

### Valid Usage
  * 
    If `srcCopyFlags` contains `VK_ADDRESS_COPY_SPARSE_BIT_KHR`, the
    source memory regions accessed must be [bound to
    memory](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory)
  * 
    If `dstCopyFlags` contains `VK_ADDRESS_COPY_SPARSE_BIT_KHR`, the
    destination memory regions accessed must be [bound to
    memory](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#sparsememory)
  * 
    `srcCopyFlags` must not contain
    `VK_ADDRESS_COPY_PROTECTED_BIT_KHR`
  * 
    `dstCopyFlags` must not contain
    `VK_ADDRESS_COPY_PROTECTED_BIT_KHR`
  * 
    `copyAddressRange`.address must be 4 byte aligned
  * 
    `copyAddressRange`.stride must be a multiple of `4` and must be
    greater than or equal to sizeof(`VkCopyMemoryIndirectCommandKHR`)
  * 
    `copyCount` must be less than or equal to
    $`copyAddressRange`.size / `copyAddressRange`.stride$
  * 
    Each memory location accessed by this command must not be accessed by
    both a source region and a destination region, and must not be accessed
    by more than one destination region, as specified in
    `copyAddressRange`
  * 
    `copyAddressRange` must be a device address range allocated to the
    application from a buffer created with the
    `VK_BUFFER_USAGE_INDIRECT_BUFFER_BIT` usage flag set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_COPY_MEMORY_INDIRECT_INFO_KHR`
*  `pNext` must be `NULL`
*  If `srcCopyFlags` is not `0`, `srcCopyFlags` must be a valid combination of `VkAddressCopyFlagBitsKHR` values
*  If `dstCopyFlags` is not `0`, `dstCopyFlags` must be a valid combination of `VkAddressCopyFlagBitsKHR` values

## See Also

reflink:VK_KHR_copy_memory_indirect, tlink:VkAddressCopyFlagsKHR, `VkStridedDeviceAddressRangeKHR`, [VkStructureType](VkStructureType.md), [vkCmdCopyMemoryIndirectKHR](vkCmdCopyMemoryIndirectKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkCopyMemoryIndirectInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkStructureType](VkStructureType.md), [vkCmdCopyMemoryIndirectKHR](vkCmdCopyMemoryIndirectKHR.md).

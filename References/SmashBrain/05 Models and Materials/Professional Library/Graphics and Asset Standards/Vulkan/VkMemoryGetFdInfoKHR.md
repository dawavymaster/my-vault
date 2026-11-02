---
title: "VkMemoryGetFdInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryGetFdInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryGetFdInfoKHR - Structure describing a POSIX FD memory export operation

## C Specification

The `VkMemoryGetFdInfoKHR` structure is defined as:

```c
typedef struct VkMemoryGetFdInfoKHR {
    VkStructureType                       sType;
    const void*                           pNext;
    VkDeviceMemory                        memory;
    VkExternalMemoryHandleTypeFlagBits    handleType;
} VkMemoryGetFdInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `memory` is the memory object from which the handle will be
    exported.
  * `handleType` is a [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value
    specifying the type of handle requested.

## Description

The properties of the file descriptor exported depend on the value of
`handleType`.
See [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) for a description of the
properties of the defined external memory handle types.

**NOTE**
The size of the exported file may be larger than the size requested by
[VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`allocationSize`.
If `handleType` is `VK_EXTERNAL_MEMORY_HANDLE_TYPE_DMA_BUF_BIT_EXT`,
then the application can query the file's actual size with
[`lseek`](https://man7.org/linux/man-pages/man2/lseek.2.html).

### Valid Usage
  * 
    `handleType` must have been included in
    [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` when `memory`
    was created
  * 
    `handleType` must be
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_FD_BIT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_DMA_BUF_BIT_EXT`
  * 
    If `handleType` is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_DMA_BUF_BIT_EXT`, `memory` must
    not have been allocated with multiple instances

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_GET_FD_INFO_KHR`
*  `pNext` must be `NULL`
*  `memory` must be a valid `VkDeviceMemory` handle
*  `handleType` must be a valid [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value

## See Also

reflink:VK_KHR_external_memory_fd, `VkDeviceMemory`, [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkStructureType](VkStructureType.md), [vkGetMemoryFdKHR](vkGetMemoryFdKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryGetFdInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md), [vkGetMemoryFdKHR](vkGetMemoryFdKHR.md).

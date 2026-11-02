---
title: "VkImportMemoryFdInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkImportMemoryFdInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportMemoryFdInfoKHR - Import memory created on the same physical device from a file descriptor

## C Specification

To import memory from a POSIX file descriptor handle, add a
`VkImportMemoryFdInfoKHR` structure to the `pNext` chain of the
[VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure.
The `VkImportMemoryFdInfoKHR` structure is defined as:

```c
typedef struct VkImportMemoryFdInfoKHR {
    VkStructureType                       sType;
    const void*                           pNext;
    VkExternalMemoryHandleTypeFlagBits    handleType;
    int                                   fd;
} VkImportMemoryFdInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `handleType` is a [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value
    specifying the handle type of `fd`.
  * `fd` is the external handle to import.

## Description

Importing memory from a file descriptor transfers ownership of the file
descriptor from the application to the Vulkan implementation.
The application must not perform any operations on the file descriptor
after a successful import.
The imported memory object holds a reference to its payload.

Applications can import the same payload into multiple instances of Vulkan,
into the same instance from which it was exported, and multiple times into a
given Vulkan instance.
In all cases, each import operation must create a distinct
`VkDeviceMemory` object.

### Valid Usage
  * 
    If `handleType` is not `0`, it must be supported for import, as
    reported by
`VkExternalTensorPropertiesARM`,
    `VkExternalImageFormatProperties` or
    `VkExternalBufferProperties`
  * 
    The memory from which `fd` was exported must have been created on
    the same underlying physical device as `device`
  * 
    If `handleType` is not `0`, it must be
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_FD_BIT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_DMA_BUF_BIT_EXT`
  * 
    If `handleType` is not `0`, `fd` must be a valid handle of the
    type specified by `handleType`
  * 
    The memory represented by `fd` must have been created from a
    physical device and driver that is compatible with `device` and
    `handleType`, as described in
    [external memory handle
    types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-memory-handle-types-compatibility)
  * 
    `fd` must obey any requirements listed for `handleType` in
    [external memory handle
    types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-memory-handle-types-compatibility)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_MEMORY_FD_INFO_KHR`
*  If `handleType` is not `0`, `handleType` must be a valid [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_KHR_external_memory_fd, [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportMemoryFdInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md).

---
title: "VkImportMemoryMetalHandleInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkImportMemoryMetalHandleInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportMemoryMetalHandleInfoEXT - Import Metal memory created on the same physical device

## C Specification

To import memory from a Metal handle, add a
`VkImportMemoryMetalHandleInfoEXT` structure to the `pNext` chain of
the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure.

The `VkImportMemoryMetalHandleInfoEXT` structure is defined as:

```c
typedef struct VkImportMemoryMetalHandleInfoEXT {
    VkStructureType                       sType;
    const void*                           pNext;
    VkExternalMemoryHandleTypeFlagBits    handleType;
    void*                                 handle;
} VkImportMemoryMetalHandleInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `handleType` is a [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value
    specifying the type of `handle`.
  * `handle` is `NULL` or the external handle to import.

## Description

Importing memory object payloads from Metal handles shares the ownership of
the handle to the Vulkan implementation.

Applications can import the same payload into multiple instances of Vulkan,
into the same instance from which it was exported, and multiple times into a
given Vulkan instance.
In all cases, each import operation must create a distinct
`VkDeviceMemory` object.

### Valid Usage
  * 
    If `handleType` is not `0`, it must be supported for import, as
    reported by `VkExternalImageFormatProperties` or
    `VkExternalBufferProperties`
  * 
    The memory from which `handle` was exported must have been created
    on the same underlying physical device as `device`
  * 
    If `handleType` is not `0`, it must be
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLBUFFER_BIT_EXT`,
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLTEXTURE_BIT_EXT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLHEAP_BIT_EXT`
  * 
    If `handleType` is not `0`, `handle` must be a valid non-NULL
    handle of the type specified by `handleType`
  * 
    `handle` must obey any requirements listed for `handleType` in
    [external memory handle
    types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-memory-handle-types-compatibility)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_MEMORY_METAL_HANDLE_INFO_EXT`
*  If `handleType` is not `0`, `handleType` must be a valid [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_EXT_external_memory_metal, [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportMemoryMetalHandleInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md).

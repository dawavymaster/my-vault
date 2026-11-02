---
title: "VkImportMemoryWin32HandleInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkImportMemoryWin32HandleInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportMemoryWin32HandleInfoKHR - Import Win32 memory created on the same physical device

## C Specification

To import memory from a Windows handle, add a
`VkImportMemoryWin32HandleInfoKHR` structure to the `pNext` chain of
the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure.

The `VkImportMemoryWin32HandleInfoKHR` structure is defined as:

```c
typedef struct VkImportMemoryWin32HandleInfoKHR {
    VkStructureType                       sType;
    const void*                           pNext;
    VkExternalMemoryHandleTypeFlagBits    handleType;
    HANDLE                                handle;
    LPCWSTR                               name;
} VkImportMemoryWin32HandleInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `handleType` is a [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value
    specifying the type of `handle` or `name`.
  * `handle` is `NULL` or the external handle to import.
  * `name` is `NULL` or a null-terminated UTF-16 string naming the
    payload to import.

## Description

Importing memory object payloads from Windows handles does not transfer
ownership of the handle to the Vulkan implementation.
For handle types defined as NT handles, the application must release handle
ownership using the `CloseHandle` system call when the handle is no
longer needed.
For handle types defined as NT handles, the imported memory object holds a
reference to its payload.

**NOTE**
Non-NT handle import operations do not add a reference to their associated
payload.
If the original object owning the payload is destroyed, all resources and
handles sharing that payload will become invalid.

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
    `VkExternalImageFormatProperties`, or
    `VkExternalBufferProperties`
  * 
    The memory from which `handle` was exported, or the memory named by
    `name` must have been created on the same underlying physical
    device as `device`
  * 
    If `handleType` is not `0`, it must be defined as an NT handle or a
    global share handle
  * 
    If `handleType` is not
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_WIN32_BIT`,
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_BIT`,
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D12_HEAP_BIT`, or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D12_RESOURCE_BIT`, `name`
    must be `NULL`
  * 
    If `handleType` is not `0` and `handle` is `NULL`, `name`
    must name a valid memory resource of the type specified by
    `handleType`
  * 
    If `handleType` is not `0` and `name` is `NULL`, `handle`
    must be a valid handle of the type specified by `handleType`
  * 
    If `handle` is not `NULL`, `name` must be `NULL`
  * 
    If `handle` is not `NULL`, it must obey any requirements listed for
    `handleType` in [external memory handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-memory-handle-types-compatibility)
  * 
    If `name` is not `NULL`, it must obey any requirements listed for
    `handleType` in [external memory handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-memory-handle-types-compatibility)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_MEMORY_WIN32_HANDLE_INFO_KHR`
*  If `handleType` is not `0`, `handleType` must be a valid [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_KHR_external_memory_win32, [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportMemoryWin32HandleInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md).

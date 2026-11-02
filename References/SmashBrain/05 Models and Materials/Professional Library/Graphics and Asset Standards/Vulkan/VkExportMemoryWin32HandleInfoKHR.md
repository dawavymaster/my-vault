---
title: "VkExportMemoryWin32HandleInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkExportMemoryWin32HandleInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExportMemoryWin32HandleInfoKHR - Structure specifying additional attributes of Windows handles exported from a memory

## C Specification

To specify additional attributes of NT handles exported from a memory
object, add a `VkExportMemoryWin32HandleInfoKHR` structure to the
`pNext` chain of the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure.
The `VkExportMemoryWin32HandleInfoKHR` structure is defined as:

```c
typedef struct VkExportMemoryWin32HandleInfoKHR {
    VkStructureType               sType;
    const void*                   pNext;
    const SECURITY_ATTRIBUTES*    pAttributes;
    DWORD                         dwAccess;
    LPCWSTR                       name;
} VkExportMemoryWin32HandleInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pAttributes` is a pointer to a Windows `SECURITY_ATTRIBUTES`
    structure specifying security attributes of the handle.
  * `dwAccess` is a `DWORD` specifying access rights of the handle.
  * `name` is a null-terminated UTF-16 string to associate with the
    payload referenced by NT handles exported from the created memory.

## Description

If [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md) is not included in the same `pNext`
chain, this structure is ignored.

If [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md) is included in the `pNext` chain of
[VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) with a Windows `handleType`, but either
`VkExportMemoryWin32HandleInfoKHR` is not included in the `pNext`
chain, or it is included but `pAttributes` is set to `NULL`, default
security descriptor values will be used, and child processes created by the
application will not inherit the handle, as described in the MSDN
documentation for "`Synchronization Object Security and Access Rights`"^1^.
Further, if the structure is not present, the access rights used depend on
the handle type.

For handles of the following types:

  * `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_WIN32_BIT`

The implementation must ensure the access rights allow read and write
access to the memory.

1::
    https://docs.microsoft.com/en-us/windows/win32/sync/synchronization-object-security-and-access-rights

### Valid Usage
  * 
    If [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` does not include
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_OPAQUE_WIN32_BIT`, a
    `VkExportMemoryWin32HandleInfoKHR` structure must not be included
    in the `pNext` chain of [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXPORT_MEMORY_WIN32_HANDLE_INFO_KHR`
*  If `pAttributes` is not `NULL`, `pAttributes` must be a valid pointer to a valid `SECURITY_ATTRIBUTES` value

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_KHR_external_memory_win32, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExportMemoryWin32HandleInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md).

---
title: "VkImportSemaphoreFdInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkImportSemaphoreFdInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportSemaphoreFdInfoKHR - Structure specifying POSIX file descriptor to import to a semaphore

## C Specification

The `VkImportSemaphoreFdInfoKHR` structure is defined as:

```c
typedef struct VkImportSemaphoreFdInfoKHR {
    VkStructureType                          sType;
    const void*                              pNext;
    VkSemaphore                              semaphore;
    VkSemaphoreImportFlags                   flags;
    VkExternalSemaphoreHandleTypeFlagBits    handleType;
    int                                      fd;
} VkImportSemaphoreFdInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `semaphore` is the semaphore into which the payload will be
    imported.
  * `flags` is a bitmask of `VkSemaphoreImportFlagBits` specifying
    additional parameters for the semaphore payload import operation.
  * `handleType` is a [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) value
    specifying the type of `fd`.
  * `fd` is the external handle to import.

## Description

The handle types supported by `handleType` are:

### Handle Types Supported by `VkImportSemaphoreFdInfoKHR`
```text
| Handle Type                                               | Transference | Permanence Supported
| `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_FD_BIT` | Reference    | Temporary,Permanent
| `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_SYNC_FD_BIT`   | Copy         | Temporary
```

### Valid Usage
  * 
    `handleType` must be a value included in the
    [Handle Types Supported by
    `VkImportSemaphoreFdInfoKHR`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphore-handletypes-fd) table
  * 
    `fd` must obey any requirements listed for `handleType` in
    [external semaphore
    handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-semaphore-handle-types-compatibility)
  * 
    If `handleType` is
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_FD_BIT`, the
    `VkSemaphoreCreateInfo`::`flags` field must match that of the
    semaphore from which `fd` was exported
  * 
    If `handleType` refers to a handle type with copy payload
    transference semantics, `flags` must contain
    `VK_SEMAPHORE_IMPORT_TEMPORARY_BIT`
  * 
    If `handleType` is
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_FD_BIT`, the
    [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md)::`semaphoreType` field must match
    that of the semaphore from which `fd` was exported
  * 
    If `flags` contains `VK_SEMAPHORE_IMPORT_TEMPORARY_BIT`, the
    [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md)::`semaphoreType` field of the
    semaphore from which `fd` was exported must not be
    `VK_SEMAPHORE_TYPE_TIMELINE`

If `handleType` is `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_SYNC_FD_BIT`,
the special value `-1` for `fd` is treated like a valid sync file
descriptor referring to an object that has already signaled.
The import operation will succeed and the [VkSemaphore](VkSemaphore.md) will have a
temporarily imported payload as if a valid file descriptor had been
provided.

**NOTE**
This special behavior for importing an invalid sync file descriptor allows
easier interoperability with other system APIs which use the convention that
an invalid sync file descriptor represents work that has already completed
and does not need to be waited for.
It is consistent with the option for implementations to return a `-1` file
descriptor when exporting a
`VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_SYNC_FD_BIT` from a [VkSemaphore](VkSemaphore.md)
which is signaled.

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_SEMAPHORE_FD_INFO_KHR`
*  `pNext` must be `NULL`
*  `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkSemaphoreImportFlagBits` values
*  `handleType` must be a valid [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md) value

### {externsynctitle}
* {externsyncprefix} `semaphore` must be externally synchronized

## See Also

reflink:VK_KHR_external_semaphore_fd, [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkSemaphore](VkSemaphore.md), tlink:VkSemaphoreImportFlags, [VkStructureType](VkStructureType.md), [vkImportSemaphoreFdKHR](vkImportSemaphoreFdKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportSemaphoreFdInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkSemaphore](VkSemaphore.md), [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md), [VkStructureType](VkStructureType.md), [vkImportSemaphoreFdKHR](vkImportSemaphoreFdKHR.md).

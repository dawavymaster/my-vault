---
title: "VkImportSemaphoreWin32HandleInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkImportSemaphoreWin32HandleInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportSemaphoreWin32HandleInfoKHR - Structure specifying Windows handle to import to a semaphore

## C Specification

The `VkImportSemaphoreWin32HandleInfoKHR` structure is defined as:

```c
typedef struct VkImportSemaphoreWin32HandleInfoKHR {
    VkStructureType                          sType;
    const void*                              pNext;
    VkSemaphore                              semaphore;
    VkSemaphoreImportFlags                   flags;
    VkExternalSemaphoreHandleTypeFlagBits    handleType;
    HANDLE                                   handle;
    LPCWSTR                                  name;
} VkImportSemaphoreWin32HandleInfoKHR;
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
    specifying the type of `handle`.
  * `handle` is `NULL` or the external handle to import.
  * `name` is `NULL` or a null-terminated UTF-16 string naming the
    underlying synchronization primitive to import.

## Description

The handle types supported by `handleType` are:

### Handle Types Supported by `VkImportSemaphoreWin32HandleInfoKHR`
```text
| Handle Type                                                      | Transference | Permanence Supported
| `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_WIN32_BIT`     | Reference    | Temporary,Permanent
| `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT` | Reference    | Temporary,Permanent
| `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_D3D12_FENCE_BIT`      | Reference    | Temporary,Permanent
```

### Valid Usage
  * 
    `handleType` must be a value included in the
    [Handle Types Supported by
    `VkImportSemaphoreWin32HandleInfoKHR`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-semaphore-handletypes-win32) table
  * 
    If `handleType` is not
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_WIN32_BIT` or
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_D3D12_FENCE_BIT`, `name`
    must be `NULL`
  * 
    If `handle` is `NULL`, `name` must name a valid synchronization
    primitive of the type specified by `handleType`
  * 
    If `name` is `NULL`, `handle` must be a valid handle of the
    type specified by `handleType`
  * 
    If `handle` is not `NULL`, `name` must be `NULL`
  * 
    If `handle` is not `NULL`, it must obey any requirements listed for
    `handleType` in [external semaphore handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-semaphore-handle-types-compatibility)
  * 
    If `name` is not `NULL`, it must obey any requirements listed for
    `handleType` in [external semaphore handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-semaphore-handle-types-compatibility)
  * 
    If `handleType` is
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_WIN32_BIT` or
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT`, the
    `VkSemaphoreCreateInfo`::`flags` field must match that of the
    semaphore from which `handle` or `name` was exported
  * 
    If `handleType` is
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_WIN32_BIT` or
    `VK_EXTERNAL_SEMAPHORE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT`, the
    [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md)::`semaphoreType` field must match
    that of the semaphore from which `handle` or `name` was exported
  * 
    If `flags` contains `VK_SEMAPHORE_IMPORT_TEMPORARY_BIT`, the
    [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md)::`semaphoreType` field of the
    semaphore from which `handle` or `name` was exported must not
    be `VK_SEMAPHORE_TYPE_TIMELINE`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_SEMAPHORE_WIN32_HANDLE_INFO_KHR`
*  `pNext` must be `NULL`
*  `semaphore` must be a valid [VkSemaphore](VkSemaphore.md) handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkSemaphoreImportFlagBits` values

### {externsynctitle}
* {externsyncprefix} `semaphore` must be externally synchronized

## See Also

reflink:VK_KHR_external_semaphore_win32, [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkSemaphore](VkSemaphore.md), tlink:VkSemaphoreImportFlags, [VkStructureType](VkStructureType.md), [vkImportSemaphoreWin32HandleKHR](vkImportSemaphoreWin32HandleKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportSemaphoreWin32HandleInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalSemaphoreHandleTypeFlagBits](VkExternalSemaphoreHandleTypeFlagBits.md), [VkSemaphore](VkSemaphore.md), [VkSemaphoreTypeCreateInfo](VkSemaphoreTypeCreateInfo.md), [VkStructureType](VkStructureType.md), [vkImportSemaphoreWin32HandleKHR](vkImportSemaphoreWin32HandleKHR.md).

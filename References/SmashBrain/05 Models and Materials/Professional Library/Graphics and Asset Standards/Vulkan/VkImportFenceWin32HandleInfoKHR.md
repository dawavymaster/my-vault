---
title: "VkImportFenceWin32HandleInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkImportFenceWin32HandleInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportFenceWin32HandleInfoKHR - (None)

## C Specification

The `VkImportFenceWin32HandleInfoKHR` structure is defined as:

```c
typedef struct VkImportFenceWin32HandleInfoKHR {
    VkStructureType                      sType;
    const void*                          pNext;
    VkFence                              fence;
    VkFenceImportFlags                   flags;
    VkExternalFenceHandleTypeFlagBits    handleType;
    HANDLE                               handle;
    LPCWSTR                              name;
} VkImportFenceWin32HandleInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `fence` is the fence into which the state will be imported.
  * `flags` is a bitmask of `VkFenceImportFlagBits` specifying
    additional parameters for the fence payload import operation.
  * `handleType` is a [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md) value
    specifying the type of `handle`.
  * `handle` is `NULL` or the external handle to import.
  * `name` is `NULL` or a null-terminated UTF-16 string naming the
    underlying synchronization primitive to import.

## Description

The handle types supported by `handleType` are:

### Handle Types Supported by `VkImportFenceWin32HandleInfoKHR`
```text
| Handle Type                                                  | Transference | Permanence Supported
| `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT`     | Reference    | Temporary,Permanent
| `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT` | Reference    | Temporary,Permanent
```

### Valid Usage
  * 
    `handleType` must be a value included in the
    [Handle Types Supported by
    `VkImportFenceWin32HandleInfoKHR`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-fence-handletypes-win32) table
  * 
    If `handleType` is not
    `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT`, `name` must
    be `NULL`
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
    `handleType` in [external fence handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-fence-handle-types-compatibility)
  * 
    If `name` is not `NULL`, it must obey any requirements listed for
    `handleType` in [external fence handle types compatibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#external-fence-handle-types-compatibility)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_FENCE_WIN32_HANDLE_INFO_KHR`
*  `pNext` must be `NULL`
*  `fence` must be a valid [VkFence](VkFence.md) handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkFenceImportFlagBits` values

### {externsynctitle}
* {externsyncprefix} `fence` must be externally synchronized

## See Also

reflink:VK_KHR_external_fence_win32, [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md), [VkFence](VkFence.md), tlink:VkFenceImportFlags, [VkStructureType](VkStructureType.md), [vkImportFenceWin32HandleKHR](vkImportFenceWin32HandleKHR.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportFenceWin32HandleInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalFenceHandleTypeFlagBits](VkExternalFenceHandleTypeFlagBits.md), [VkFence](VkFence.md), [VkStructureType](VkStructureType.md), [vkImportFenceWin32HandleKHR](vkImportFenceWin32HandleKHR.md).

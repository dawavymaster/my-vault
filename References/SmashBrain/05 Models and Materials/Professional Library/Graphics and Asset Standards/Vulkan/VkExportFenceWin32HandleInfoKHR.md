---
title: "VkExportFenceWin32HandleInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkExportFenceWin32HandleInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExportFenceWin32HandleInfoKHR - Structure specifying additional attributes of Windows handles exported from a fence

## C Specification

To specify additional attributes of NT handles exported from a fence, add a
`VkExportFenceWin32HandleInfoKHR` structure to the `pNext` chain of
the `VkFenceCreateInfo` structure.
The `VkExportFenceWin32HandleInfoKHR` structure is defined as:

```c
typedef struct VkExportFenceWin32HandleInfoKHR {
    VkStructureType               sType;
    const void*                   pNext;
    const SECURITY_ATTRIBUTES*    pAttributes;
    DWORD                         dwAccess;
    LPCWSTR                       name;
} VkExportFenceWin32HandleInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `pAttributes` is a pointer to a Windows `SECURITY_ATTRIBUTES`
    structure specifying security attributes of the handle.
  * `dwAccess` is a `DWORD` specifying access rights of the handle.
  * `name` is a null-terminated UTF-16 string to associate with the
    underlying synchronization primitive referenced by NT handles exported
    from the created fence.

## Description

If [VkExportFenceCreateInfo](VkExportFenceCreateInfo.md) is not included in the same `pNext`
chain, this structure is ignored.

If [VkExportFenceCreateInfo](VkExportFenceCreateInfo.md) is included in the `pNext` chain of
`VkFenceCreateInfo` with a Windows `handleType`, but either
`VkExportFenceWin32HandleInfoKHR` is not included in the `pNext`
chain, or it is included but `pAttributes` is `NULL`, default security
descriptor values will be used, and child processes created by the
application will not inherit the handle, as described in the MSDN
documentation for "`Synchronization Object Security and Access Rights`"^1^.
Further, if the structure is not present, the access rights will be

`DXGI_SHARED_RESOURCE_READ` | `DXGI_SHARED_RESOURCE_WRITE`

for handles of the following types:

`VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT`

1::
    https://docs.microsoft.com/en-us/windows/win32/sync/synchronization-object-security-and-access-rights

### Valid Usage
  * 
    If [VkExportFenceCreateInfo](VkExportFenceCreateInfo.md)::`handleTypes` does not include
    `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT`, a
    `VkExportFenceWin32HandleInfoKHR` structure must not be included in
    the `pNext` chain of `VkFenceCreateInfo`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXPORT_FENCE_WIN32_HANDLE_INFO_KHR`
*  If `pAttributes` is not `NULL`, `pAttributes` must be a valid pointer to a valid `SECURITY_ATTRIBUTES` value

### Structure Chaining
Extends the structure::
  * `VkFenceCreateInfo`

## See Also

reflink:VK_KHR_external_fence_win32, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExportFenceWin32HandleInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportFenceCreateInfo](VkExportFenceCreateInfo.md), [VkStructureType](VkStructureType.md).

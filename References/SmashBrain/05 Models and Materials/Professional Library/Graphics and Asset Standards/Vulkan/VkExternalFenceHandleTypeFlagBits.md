---
title: "VkExternalFenceHandleTypeFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc"
license: "CC-BY-4.0"
---

# VkExternalFenceHandleTypeFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/capabilities.adoc). Copyright 2014-2026 The Khronos Group Inc. Copyright (c) 2014-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkExternalFenceHandleTypeFlagBits - Bitmask of valid external fence handle types

## C Specification

Bits which may be set in

  * [VkPhysicalDeviceExternalFenceInfo](VkPhysicalDeviceExternalFenceInfo.md)::`handleType`
  * `VkExternalFenceProperties`::`exportFromImportedHandleTypes`
  * `VkExternalFenceProperties`::`compatibleHandleTypes`

indicate external fence handle types, and are:

```c
typedef enum VkExternalFenceHandleTypeFlagBits {
    VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_FD_BIT = 0x00000001,
    VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT = 0x00000002,
    VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT = 0x00000004,
    VK_EXTERNAL_FENCE_HANDLE_TYPE_SYNC_FD_BIT = 0x00000008,
  // Provided by VK_KHR_external_fence_capabilities
    VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_FD_BIT_KHR = VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_FD_BIT,
  // Provided by VK_KHR_external_fence_capabilities
    VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT_KHR = VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT,
  // Provided by VK_KHR_external_fence_capabilities
    VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT_KHR = VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT,
  // Provided by VK_KHR_external_fence_capabilities
    VK_EXTERNAL_FENCE_HANDLE_TYPE_SYNC_FD_BIT_KHR = VK_EXTERNAL_FENCE_HANDLE_TYPE_SYNC_FD_BIT,
} VkExternalFenceHandleTypeFlagBits;
```

```c
typedef VkExternalFenceHandleTypeFlagBits VkExternalFenceHandleTypeFlagBitsKHR;

```

## Description

  * `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_FD_BIT` specifies a POSIX file
    descriptor handle that has only limited valid usage outside of Vulkan
    and other compatible APIs.
    It must be compatible with the POSIX system calls `dup`, `dup2`,
    `close`, and the non-standard system call `dup3`.
    Additionally, it must be transportable over a socket using an
    `SCM_RIGHTS` control message.
    It owns a reference to the underlying synchronization primitive
    represented by its Vulkan fence object.
  * `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT` specifies an NT
    handle that has only limited valid usage outside of Vulkan and other
    compatible APIs.
    It must be compatible with the functions `DuplicateHandle`,
    `CloseHandle`, `CompareObjectHandles`, `GetHandleInformation`,
    and `SetHandleInformation`.
    It owns a reference to the underlying synchronization primitive
    represented by its Vulkan fence object.
  * `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT` specifies a
    global share handle that has only limited valid usage outside of Vulkan
    and other compatible APIs.
    It is not compatible with any native APIs.
    It does not own a reference to the underlying synchronization primitive
    represented by its Vulkan fence object, and will therefore become
    invalid when all Vulkan fence objects associated with it are destroyed.
  * `VK_EXTERNAL_FENCE_HANDLE_TYPE_SYNC_FD_BIT` specifies a POSIX file
    descriptor handle to a Linux Sync File or Android Fence.
    It can be used with any native API accepting a valid sync file or fence
    as input.
    It owns a reference to the underlying synchronization primitive
    associated with the file descriptor.
    Implementations which support importing this handle type must accept
    any type of sync or fence FD supported by the native system they are
    running on.

<<<

Some external fence handle types can only be shared within the same
underlying physical device and/or the same driver version, as defined in the
following table:

### External Fence Handle Types Compatibility
```text
| Handle type | [VkPhysicalDeviceIDProperties](VkPhysicalDeviceIDProperties.md){wbro}::`driverUUID` | [VkPhysicalDeviceIDProperties](VkPhysicalDeviceIDProperties.md){wbro}::`deviceUUID`
| `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_FD_BIT` | Must match | Must match
| `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_BIT` | Must match | Must match
| `VK_EXTERNAL_FENCE_HANDLE_TYPE_OPAQUE_WIN32_KMT_BIT` | Must match | Must match
| `VK_EXTERNAL_FENCE_HANDLE_TYPE_SYNC_FD_BIT` | No restriction | No restriction
```

## See Also

reflink:VK_KHR_external_fence_capabilities, reflink:VK_VERSION_1_1, tlink:VkExternalFenceHandleTypeFlags, [VkFenceGetFdInfoKHR](VkFenceGetFdInfoKHR.md), [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md), [VkImportFenceFdInfoKHR](VkImportFenceFdInfoKHR.md), [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md), [VkPhysicalDeviceExternalFenceInfo](VkPhysicalDeviceExternalFenceInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExternalFenceHandleTypeFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkFenceGetFdInfoKHR](VkFenceGetFdInfoKHR.md), [VkFenceGetWin32HandleInfoKHR](VkFenceGetWin32HandleInfoKHR.md), [VkImportFenceFdInfoKHR](VkImportFenceFdInfoKHR.md), [VkImportFenceWin32HandleInfoKHR](VkImportFenceWin32HandleInfoKHR.md), [VkPhysicalDeviceExternalFenceInfo](VkPhysicalDeviceExternalFenceInfo.md), [VkPhysicalDeviceIDProperties](VkPhysicalDeviceIDProperties.md).

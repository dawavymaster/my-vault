---
title: "VkWin32KeyedMutexAcquireReleaseInfoKHR"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc"
license: "CC-BY-4.0"
---

# VkWin32KeyedMutexAcquireReleaseInfoKHR

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/cmdbuffers.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2018-2020 NVIDIA Corporation Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkWin32KeyedMutexAcquireReleaseInfoKHR - Use the Windows keyed mutex mechanism to synchronize work

## C Specification

When submitting work that operates on memory imported from a Direct3D 11
resource to a queue, the keyed mutex mechanism may be used in addition to
Vulkan semaphores to synchronize the work.
Keyed mutexes are a property of a properly created shareable Direct3D 11
resource.
They can only be used if the imported resource was created with the
etext:D3D11_RESOURCE_MISC_SHARED_KEYEDMUTEX flag.

To acquire keyed mutexes before submitted work and/or release them after,
add a `VkWin32KeyedMutexAcquireReleaseInfoKHR` structure to the
`pNext` chain of the [VkSubmitInfo](VkSubmitInfo.md) structure.

The `VkWin32KeyedMutexAcquireReleaseInfoKHR` structure is defined as:

```c
typedef struct VkWin32KeyedMutexAcquireReleaseInfoKHR {
    VkStructureType          sType;
    const void*              pNext;
    uint32_t                 acquireCount;
    const VkDeviceMemory*    pAcquireSyncs;
    const uint64_t*          pAcquireKeys;
    const uint32_t*          pAcquireTimeouts;
    uint32_t                 releaseCount;
    const VkDeviceMemory*    pReleaseSyncs;
    const uint64_t*          pReleaseKeys;
} VkWin32KeyedMutexAcquireReleaseInfoKHR;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `acquireCount` is the number of entries in the `pAcquireSyncs`,
    `pAcquireKeys`, and `pAcquireTimeouts` arrays.
  * `pAcquireSyncs` is a pointer to an array of `VkDeviceMemory`
    objects which were imported from Direct3D 11 resources.
  * `pAcquireKeys` is a pointer to an array of mutex key values to wait
    for prior to beginning the submitted work.
    Entries refer to the keyed mutex associated with the corresponding
    entries in `pAcquireSyncs`.
  * `pAcquireTimeouts` is a pointer to an array of timeout values, in
    millisecond units, for each acquire specified in `pAcquireKeys`.
  * `releaseCount` is the number of entries in the `pReleaseSyncs`
    and `pReleaseKeys` arrays.
  * `pReleaseSyncs` is a pointer to an array of `VkDeviceMemory`
    objects which were imported from Direct3D 11 resources.
  * `pReleaseKeys` is a pointer to an array of mutex key values to set
    when the submitted work has completed.
    Entries refer to the keyed mutex associated with the corresponding
    entries in `pReleaseSyncs`.

## Description

### Valid Usage
  * 
    Each member of `pAcquireSyncs` and `pReleaseSyncs` must be a
    device memory object imported by setting
    [VkImportMemoryWin32HandleInfoKHR](VkImportMemoryWin32HandleInfoKHR.md)::`handleType` to
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_BIT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_D3D11_TEXTURE_KMT_BIT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_WIN32_KEYED_MUTEX_ACQUIRE_RELEASE_INFO_KHR`
*  If `acquireCount` is not `0`, `pAcquireSyncs` must be a valid pointer to an array of `acquireCount` valid `VkDeviceMemory` handles
*  If `acquireCount` is not `0`, `pAcquireKeys` must be a valid pointer to an array of `acquireCount` `uint64_t` values
*  If `acquireCount` is not `0`, `pAcquireTimeouts` must be a valid pointer to an array of `acquireCount` `uint32_t` values
*  If `releaseCount` is not `0`, `pReleaseSyncs` must be a valid pointer to an array of `releaseCount` valid `VkDeviceMemory` handles
*  If `releaseCount` is not `0`, `pReleaseKeys` must be a valid pointer to an array of `releaseCount` `uint64_t` values
*  Both of the elements of `pAcquireSyncs`, and the elements of `pReleaseSyncs` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structures::
  * [VkSubmitInfo](VkSubmitInfo.md)
  * [VkSubmitInfo2](VkSubmitInfo2.md)

## See Also

reflink:VK_KHR_win32_keyed_mutex, `VkDeviceMemory`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkWin32KeyedMutexAcquireReleaseInfoKHR).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkImportMemoryWin32HandleInfoKHR](VkImportMemoryWin32HandleInfoKHR.md), [VkStructureType](VkStructureType.md), [VkSubmitInfo](VkSubmitInfo.md), [VkSubmitInfo2](VkSubmitInfo2.md).

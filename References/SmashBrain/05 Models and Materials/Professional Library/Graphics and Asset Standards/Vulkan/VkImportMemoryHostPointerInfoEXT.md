---
title: "VkImportMemoryHostPointerInfoEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkImportMemoryHostPointerInfoEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkImportMemoryHostPointerInfoEXT - Import memory from a host pointer

## C Specification

To import memory from a host pointer, add a
`VkImportMemoryHostPointerInfoEXT` structure to the `pNext` chain of
the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure.
The `VkImportMemoryHostPointerInfoEXT` structure is defined as:

```c
typedef struct VkImportMemoryHostPointerInfoEXT {
    VkStructureType                       sType;
    const void*                           pNext;
    VkExternalMemoryHandleTypeFlagBits    handleType;
    void*                                 pHostPointer;
} VkImportMemoryHostPointerInfoEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `handleType` is a [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value
    specifying the handle type.
  * `pHostPointer` is the host pointer to import from.

## Description

Importing memory from a host pointer shares ownership of the memory between
the host and the Vulkan implementation.
The application can continue to access the memory through the host pointer
but it is the application's responsibility to synchronize device and
non-device access to the payload as defined in
[Host Access to Device Memory Objects](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-device-hostaccess).

Applications can import the same payload into multiple instances of Vulkan
and multiple times into a given Vulkan instance.
However, implementations may fail to import the same payload multiple times
into a given physical device due to platform constraints.

Importing memory from a particular host pointer may not be possible due to
additional platform-specific restrictions beyond the scope of this
specification in which case the implementation must fail the memory import
operation with the error code `VK_ERROR_INVALID_EXTERNAL_HANDLE_KHR`.

Whether device memory objects imported from a host pointer hold a reference
to their payload is undefined:.
As such, the application must ensure that the imported memory range remains
valid and accessible for the lifetime of the imported memory object.

Implementations may support importing host pointers for memory types which
are not host-visible.
In this case, after a successful call to [vkAllocateMemory](vkAllocateMemory.md), the memory
range imported from `pHostPointer` must not be accessed by the
application until the `VkDeviceMemory` has been destroyed.
Memory contents for the host memory become undefined: on import, and are
left undefined: after the `VkDeviceMemory` has been destroyed.
Applications must also not access host memory which is mapped to the same
physical memory as `pHostPointer`, but mapped to a different host
pointer while the `VkDeviceMemory` handle is valid.
Implementations running on general-purpose operating systems should not
support importing host pointers for memory types which are not host-visible.

**NOTE**
Using host pointers to back non-host visible allocations is a
platform-specific use case, and applications should not attempt to do this
unless instructed by the platform.

### Valid Usage
  * 
    If `handleType` is not `0`, it must be supported for import, as
    reported in [VkExternalMemoryProperties](VkExternalMemoryProperties.md)
  * 
    If `handleType` is not `0`, it must be
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_ALLOCATION_BIT_EXT` or
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_MAPPED_FOREIGN_MEMORY_BIT_EXT`
  * 
    `pHostPointer` must be a pointer aligned to an integer multiple of
    [VkPhysicalDeviceExternalMemoryHostPropertiesEXT](VkPhysicalDeviceExternalMemoryHostPropertiesEXT.md)::`minImportedHostPointerAlignment`
  * 
    If `handleType` is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_ALLOCATION_BIT_EXT`,
    `pHostPointer` must be a pointer to `allocationSize` number of
    bytes of host memory, where `allocationSize` is the member of the
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure this structure is chained to
  * 
    If `handleType` is
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_HOST_MAPPED_FOREIGN_MEMORY_BIT_EXT`,
    `pHostPointer` must be a pointer to `allocationSize` number of
    bytes of host mapped foreign memory, where `allocationSize` is the
    member of the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure this structure is
    chained to

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_IMPORT_MEMORY_HOST_POINTER_INFO_EXT`
*  `handleType` must be a valid [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md) value
*  `pHostPointer` must be a pointer value

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_EXT_external_memory_host, [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkImportMemoryHostPointerInfoEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExternalMemoryHandleTypeFlagBits](VkExternalMemoryHandleTypeFlagBits.md), [VkExternalMemoryProperties](VkExternalMemoryProperties.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkPhysicalDeviceExternalMemoryHostPropertiesEXT](VkPhysicalDeviceExternalMemoryHostPropertiesEXT.md), [VkStructureType](VkStructureType.md), [vkAllocateMemory](vkAllocateMemory.md).

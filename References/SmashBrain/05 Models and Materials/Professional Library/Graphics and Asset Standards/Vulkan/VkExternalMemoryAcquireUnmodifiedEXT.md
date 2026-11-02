---
title: "VkExternalMemoryAcquireUnmodifiedEXT"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkExternalMemoryAcquireUnmodifiedEXT

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkExternalMemoryAcquireUnmodifiedEXT - Structure specifying that external memory has remained unmodified since releasing ownership

## C Specification

An _acquire operation_ may have a performance penalty when acquiring
ownership of a subresource range from one of the special queue families
reserved for external memory ownership transfers described above.
The application can reduce the performance penalty in some cases by adding
a `VkExternalMemoryAcquireUnmodifiedEXT` structure to the `pNext`
chain of the _acquire operation_'s memory barrier structure.

The `VkExternalMemoryAcquireUnmodifiedEXT` structure is defined as:

```c
typedef struct VkExternalMemoryAcquireUnmodifiedEXT {
    VkStructureType    sType;
    const void*        pNext;
    VkBool32           acquireUnmodifiedMemory;
} VkExternalMemoryAcquireUnmodifiedEXT;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `acquireUnmodifiedMemory` specifies, if `VK_TRUE`, that no range
    of `VkDeviceMemory` bound to the resource of the memory barrier's
    subresource range was modified at any time since the resource's most
    recent release of ownership to the queue family specified by the memory
    barrier's `srcQueueFamilyIndex`.
    If `VK_FALSE`, it specifies nothing.

## Description

If the application releases ownership of the subresource range to one of the
special queue families reserved for external memory ownership transfers with
a memory barrier structure, and later re-acquires ownership from the same
queue family with a memory barrier structure, and if no range of
`VkDeviceMemory` bound to the resource was modified at any time between
the _release operation_ and the _acquire operation_, then the application
should add a `VkExternalMemoryAcquireUnmodifiedEXT` structure to the
`pNext` chain of the _acquire operation_'s memory barrier structure
because this may reduce the performance penalty.

This structure is ignored if `acquireUnmodifiedMemory` is
`VK_FALSE`.
In particular, `VK_FALSE` does _not_ specify that memory was modified.

This structure is ignored if the memory barrier's `srcQueueFamilyIndex`
is not a special queue family reserved for external memory ownership
transfers.

**NOTE**
The method by which the application determines whether memory was modified
between the _release operation_ and _acquire operation_ is outside the scope
of Vulkan.

For any Vulkan operation that accesses a resource, the application must not
assume the implementation accesses the resource's memory as read-only, even
for _apparently_ read-only operations such as transfer commands and shader
reads.

The validity of
`VkExternalMemoryAcquireUnmodifiedEXT`::`acquireUnmodifiedMemory` is
independent of memory ranges outside the ranges of `VkDeviceMemory`
bound to the resource.
In particular, it is independent of any implementation-private memory
associated with the resource.

### Valid Usage
  * 
    If `acquireUnmodifiedMemory` is `VK_TRUE`, and the memory
    barrier's `srcQueueFamilyIndex` is a special queue family reserved
    for external memory ownership transfers (as described in
    [https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers)), then each range of
    `VkDeviceMemory` bound to the resource must have remained
    unmodified during all time since the resource's most recent release of
    ownership to the queue family

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_EXTERNAL_MEMORY_ACQUIRE_UNMODIFIED_EXT`

### Structure Chaining
Extends the structures::
  * [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md)
  * [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md)
  * [VkImageMemoryBarrier](VkImageMemoryBarrier.md)
  * [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md)

## See Also

reflink:VK_EXT_external_memory_acquire_unmodified, `VkBool32`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkExternalMemoryAcquireUnmodifiedEXT).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferMemoryBarrier](VkBufferMemoryBarrier.md), [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md), [VkImageMemoryBarrier](VkImageMemoryBarrier.md), [VkImageMemoryBarrier2](VkImageMemoryBarrier2.md), [VkStructureType](VkStructureType.md).

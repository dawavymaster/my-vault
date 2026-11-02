---
title: "vkAllocateMemory"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkAllocateMemory

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkAllocateMemory - Allocate device memory

## C Specification

To allocate memory objects, call:

```c
VkResult vkAllocateMemory(
    VkDevice                                    device,
    const VkMemoryAllocateInfo*                 pAllocateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkDeviceMemory*                             pMemory);
```

## Parameters

  * `device` is the logical device that owns the memory.
  * `pAllocateInfo` is a pointer to a [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)
    structure describing parameters of the allocation.
    A successfully returned allocation must use the requested parameters --
    no substitution is permitted by the implementation.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pMemory` is a pointer to a `VkDeviceMemory` handle in which
    information about the allocated memory is returned.

## Description

Allocations returned by `vkAllocateMemory` are guaranteed to meet any
alignment requirement of the implementation.
For example, if an implementation requires 128 byte alignment for images and
64 byte alignment for buffers, the device memory returned through this
mechanism would be 128-byte aligned.
This ensures that applications can correctly suballocate objects of
different types (with potentially different alignment requirements) in the
same memory object.
If [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md) is included in the
`pNext` chain of `pAllocateInfo`, the allocation requirements can
be further increased to meet alignment requirements which are beyond the
requirements imposed by the implementation.
This increased alignment can only be observed through addresses returned by
[vkGetBufferDeviceAddress](vkGetBufferDeviceAddress.md).
Acceleration structure alignment is outside the scope of this alignment.
Such alignment can be enforced by [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md)
which inherits the device address verbatim.
If the parameters define an [import](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-import-operation) operation,
and the same memory object is imported into multiple `VkDeviceMemory`
handles,
[VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md)::`alignment` may
be ignored, and the implementation may use the alignment of an existing
import of the same handle.

When memory is allocated, its contents are undefined: with the following
constraint:

  * The contents of unprotected memory must not be a function of the
    contents of data protected memory objects, even if those memory objects
    were previously freed.

**NOTE**
The contents of memory allocated by one application should not be a
function of data from protected memory objects of another application, even
if those memory objects were previously freed.

The maximum number of valid memory allocations that can exist
simultaneously within a `VkDevice` may be restricted by implementation-
or platform-dependent limits.
The [`maxMemoryAllocationCount`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxMemoryAllocationCount)
feature describes the number of allocations that can exist simultaneously
before encountering these internal limits.

**NOTE**
For historical reasons, if `maxMemoryAllocationCount` is exceeded, some
implementations may return `VK_ERROR_TOO_MANY_OBJECTS`.
Exceeding this limit will result in undefined: behavior, and an application
should not rely on the use of the returned error code in order to identify
when the limit is reached.

**NOTE**
Many protected memory implementations involve complex hardware and system
software support, and often have additional and much lower limits on the
number of simultaneous protected memory allocations (from memory types with
the `VK_MEMORY_PROPERTY_PROTECTED_BIT` property) than for non-protected
memory allocations.
These limits can be system-wide, and depend on a variety of factors outside
of the Vulkan implementation, so they cannot be queried in Vulkan.
Applications should use as few allocations as possible from such memory
types by suballocating aggressively, and be prepared for allocation failure
even when there is apparently plenty of capacity remaining in the memory
heap.
As a guideline, the Vulkan conformance test suite requires that at least 80
minimum-size allocations can exist concurrently when no other uses of
protected memory are active in the system.

Some platforms may have a limit on the maximum size of a single allocation.
For example, certain systems may fail to create allocations with a size
greater than or equal to 4GB.
Such a limit is implementation-dependent, and if such a failure occurs then
the error `VK_ERROR_OUT_OF_DEVICE_MEMORY` must be returned.
This limit is advertised in
[VkPhysicalDeviceMaintenance3Properties](VkPhysicalDeviceMaintenance3Properties.md)::`maxMemoryAllocationSize`.

The cumulative memory size allocated to a heap can be limited by the size
of the specified heap.
In such cases, allocated memory is tracked on a per-device and per-heap
basis.
Some platforms allow overallocation into other heaps.
The overallocation behavior can be specified through the
``VK_AMD_memory_overallocation_behavior`` extension.

If the `memoryTypeIndex` belongs to a heap with the
`VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` bit included in its properties,
this allocation is backed by tile memory, which is an on device cache.
Unlike other heaps, allocations out of the tile memory will always have a
starting address at the start of the heap and its contents are aliased with
all other `VkDeviceMemory` objects bound to the same range while
executing within the same [_tile memory scope_](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-tile-heaps).

If the
`VkPhysicalDevicePageableDeviceLocalMemoryFeaturesEXT`::`pageableDeviceLocalMemory`
feature is enabled, memory allocations made from a heap that includes
`VK_MEMORY_HEAP_DEVICE_LOCAL_BIT` in `VkMemoryHeap`::`flags`
may be transparently moved to host-local memory allowing multiple
applications to share device-local memory.
If there is no space left in device-local memory when this new allocation is
made, other allocations may be moved out transparently to make room.
The operating system will determine which allocations to move to
device-local memory or host-local memory based on platform-specific
criteria.
To help the operating system make good choices, the application should set
the appropriate memory priority with [VkMemoryPriorityAllocateInfoEXT](VkMemoryPriorityAllocateInfoEXT.md)
and adjust it as necessary with [vkSetDeviceMemoryPriorityEXT](vkSetDeviceMemoryPriorityEXT.md).
Higher priority allocations will be moved to device-local memory first.

Memory allocations made on heaps without the
`VK_MEMORY_HEAP_DEVICE_LOCAL_BIT` property will not be transparently
promoted to device-local memory by the operating system.

### Valid Usage
  * 
    `pAllocateInfo`->allocationSize must be less than or equal to
    [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md)::`memoryHeaps`[memindex].`size`
    where `memindex` =
    [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md)::`memoryTypes`[`pAllocateInfo`->memoryTypeIndex].`heapIndex`
    as returned by `vkGetPhysicalDeviceMemoryProperties` for the
    [VkPhysicalDevice](VkPhysicalDevice.md) that `device` was created from
  * 
    `pAllocateInfo`->memoryTypeIndex must be less than
    [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md)::`memoryTypeCount` as
    returned by `vkGetPhysicalDeviceMemoryProperties` for the
    [VkPhysicalDevice](VkPhysicalDevice.md) that `device` was created from
  * 
    If the [`deviceCoherentMemory`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-deviceCoherentMemory)
    feature is not enabled, `pAllocateInfo`->memoryTypeIndex must not
    identify a memory type supporting
    `VK_MEMORY_PROPERTY_DEVICE_COHERENT_BIT_AMD`
  * 
    There must be less than
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`maxMemoryAllocationCount` device
    memory allocations currently allocated on the device
  * 
    If the [`tileMemoryHeap`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-tileMemoryHeap) feature is not
    enabled, `pAllocateInfo`->memoryTypeIndex must not identify a
    memory type that corresponds to a `VkMemoryHeap` with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pAllocateInfo` must be a valid pointer to a valid [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pMemory` must be a valid pointer to a `VkDeviceMemory` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_EXTERNAL_HANDLE`
* `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkDevice`, `VkDeviceMemory`, [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkAllocateMemory).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkBufferDeviceAddressAlignmentAllocateInfoVALVE](VkBufferDeviceAddressAlignmentAllocateInfoVALVE.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkMemoryPriorityAllocateInfoEXT](VkMemoryPriorityAllocateInfoEXT.md), [VkPhysicalDevice](VkPhysicalDevice.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkPhysicalDeviceMaintenance3Properties](VkPhysicalDeviceMaintenance3Properties.md), [VkPhysicalDeviceMemoryProperties](VkPhysicalDeviceMemoryProperties.md), [VkResult](VkResult.md), [vkCreateAccelerationStructure2KHR](vkCreateAccelerationStructure2KHR.md), [vkGetBufferDeviceAddress](vkGetBufferDeviceAddress.md), [vkSetDeviceMemoryPriorityEXT](vkSetDeviceMemoryPriorityEXT.md).

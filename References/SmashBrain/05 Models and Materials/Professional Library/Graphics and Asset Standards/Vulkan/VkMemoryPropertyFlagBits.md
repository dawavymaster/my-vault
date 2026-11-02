---
title: "VkMemoryPropertyFlagBits"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryPropertyFlagBits

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkMemoryPropertyFlagBits - Bitmask specifying properties for a memory type

## C Specification

Bits which may be set in `VkMemoryType`::`propertyFlags`,
indicating properties of a memory type, are:

```c
typedef enum VkMemoryPropertyFlagBits {
    VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT = 0x00000001,
    VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT = 0x00000002,
    VK_MEMORY_PROPERTY_HOST_COHERENT_BIT = 0x00000004,
    VK_MEMORY_PROPERTY_HOST_CACHED_BIT = 0x00000008,
    VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT = 0x00000010,
  // Provided by VK_VERSION_1_1
    VK_MEMORY_PROPERTY_PROTECTED_BIT = 0x00000020,
  // Provided by VK_AMD_device_coherent_memory
    VK_MEMORY_PROPERTY_DEVICE_COHERENT_BIT_AMD = 0x00000040,
  // Provided by VK_AMD_device_coherent_memory
    VK_MEMORY_PROPERTY_DEVICE_UNCACHED_BIT_AMD = 0x00000080,
  // Provided by VK_NV_external_memory_rdma
    VK_MEMORY_PROPERTY_RDMA_CAPABLE_BIT_NV = 0x00000100,
} VkMemoryPropertyFlagBits;
```

## Description

  * `VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT` bit specifies that memory
    allocated with this type is the most efficient for device access.
    This property will be set if and only if the memory type belongs to a
    heap with the `VK_MEMORY_HEAP_DEVICE_LOCAL_BIT` set.
  * `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT` bit specifies that memory
    allocated with this type can be mapped for host access using
    [vkMapMemory](vkMapMemory.md).
  *  `VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` bit
    specifies that the host cache management commands
    [vkFlushMappedMemoryRanges](vkFlushMappedMemoryRanges.md) and [vkInvalidateMappedMemoryRanges](vkInvalidateMappedMemoryRanges.md)
    are not needed to manage
    [availability and
    visibility](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) on the host.
  * `VK_MEMORY_PROPERTY_HOST_CACHED_BIT` bit specifies that memory
    allocated with this type is cached on the host.
    Host memory read accesses to uncached memory are slower than to cached
    memory, however uncached memory is always host coherent.
  * `VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT` bit specifies that the
    memory type only allows device access to the memory.
    Memory types must not have both
    `VK_MEMORY_PROPERTY_LAZILY_ALLOCATED_BIT` and
    `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT` set.
    Additionally, the object's backing memory may be provided by the
    implementation lazily as specified in [Lazily Allocated Memory](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-device-lazy_allocation).
  * `VK_MEMORY_PROPERTY_PROTECTED_BIT` bit specifies that the memory
    type only allows device access to the memory, and allows protected queue
    operations to access the memory.
    Memory types must not have `VK_MEMORY_PROPERTY_PROTECTED_BIT` set
    and any of `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT` set, or
    `VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` set, or
    `VK_MEMORY_PROPERTY_HOST_CACHED_BIT` set.
  * `VK_MEMORY_PROPERTY_DEVICE_COHERENT_BIT_AMD` bit specifies that
    device accesses to allocations of this memory type are automatically
    made [available and
    visible](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) on the device.
    If paired with `VK_MEMORY_PROPERTY_HOST_COHERENT_BIT`,
    [memory domain
    operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) are also performed automatically between host and device.
  * `VK_MEMORY_PROPERTY_DEVICE_UNCACHED_BIT_AMD` bit specifies that
    memory allocated with this type is not cached on the device.
    Uncached device memory is always device coherent.
  * `VK_MEMORY_PROPERTY_RDMA_CAPABLE_BIT_NV` bit specifies that external
    devices can access this memory directly.

For any memory allocated with both the
`VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` and the
`VK_MEMORY_PROPERTY_DEVICE_COHERENT_BIT_AMD`, host or device accesses
also perform automatic memory domain transfer operations, such that writes
are always automatically available and visible to both host and device
memory domains.

**NOTE**
Device coherence is a useful property for certain debugging use cases (e.g.
crash analysis, where performing separate coherence actions could mean
values are not reported correctly).
However, device coherent accesses may be slower than equivalent accesses
without device coherence, particularly if they are also device uncached.
For device uncached memory in particular, repeated accesses to the same or
neighboring memory locations over a short time period (e.g. within a frame)
may be slower than it would be for the equivalent cached memory type.
As such, it is generally inadvisable to use device coherent or device
uncached memory except when really needed.

**NOTE**
Between the memory types which support
`VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT` on any particular implementation,
there may be different properties which cater to different memory access
patterns.

`VK_MEMORY_PROPERTY_HOST_CACHED_BIT` is expected to be used when the
host performs any read or read-modify-write operations on the memory.
The typical scenario for this is when data flows from device to host.
A typical implementation of this is normal `malloc`-like memory.

`VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` without
`VK_MEMORY_PROPERTY_HOST_CACHED_BIT` is expected for upload operations
where data flows from host to device, for purposes of initializing resources
or similar.
A typical implementation of this memory type is write-combined memory which
avoids polluting caches on the host, but has severe performance penalties if
it is read from.
The host is also expected to write complete cache lines for maximum
performance.

Some implementations may not support uncached memory types.
The expectation is that applications will end up using a memory type that
supports `VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` and
`VK_MEMORY_PROPERTY_HOST_CACHED_BIT` together.
Either way, applications are expected to look for the first memory type
which supports `VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` and use that.
On `VK_PHYSICAL_DEVICE_TYPE_INTEGRATED_GPU` with a unified memory
architecture, `VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT` is less of a concern
since all memory is effectively device-local, but on
`VK_PHYSICAL_DEVICE_TYPE_DISCRETE_GPU`, there may be a distinction
between a `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT` memory type which is
additionally `VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT` or not.

On discrete GPUs, using `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT`,
`VK_MEMORY_PROPERTY_HOST_COHERENT_BIT`, and
`VK_MEMORY_PROPERTY_DEVICE_LOCAL_BIT` together is intended for small
uploads to device memory which is optimized for fast device access without
the need to go through a separate copy operation.
Also known as BAR on PCI-e platforms.
Peak write performance may be lower than system memory, and is not
recommended for large uploads to the device.
Common use cases for this type may be
updating descriptors in a descriptor heap with
[vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md) and [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md),
updating descriptors in a descriptor buffer with [vkGetDescriptorEXT](vkGetDescriptorEXT.md),
or
writing uniform buffer data.

Some implementations may support host visible types which are
`VK_MEMORY_PROPERTY_HOST_CACHED_BIT`, where some types support
`VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` alongside CACHED, and some types
which do not support `VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` in
combination with CACHED.
Unless coherency is required by the application's usage patterns, the
`VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` supporting type is likely to be
less optimal.
If an application only looks for the CACHED property, it must come before
the CACHED | COHERENT memory type in the memory types list, so this
suggestion will be followed by default.

## See Also

reflink:VK_VERSION_1_0, tlink:VkMemoryPropertyFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryPropertyFlagBits).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [vkFlushMappedMemoryRanges](vkFlushMappedMemoryRanges.md), [vkGetDescriptorEXT](vkGetDescriptorEXT.md), [vkInvalidateMappedMemoryRanges](vkInvalidateMappedMemoryRanges.md), [vkMapMemory](vkMapMemory.md), [vkWriteResourceDescriptorsEXT](vkWriteResourceDescriptorsEXT.md), [vkWriteSamplerDescriptorsEXT](vkWriteSamplerDescriptorsEXT.md).

---
title: "vkFlushMappedMemoryRanges"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkFlushMappedMemoryRanges

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkFlushMappedMemoryRanges - Flush mapped memory ranges

## C Specification

To flush ranges of non-coherent memory from the host caches, call:

```c
VkResult vkFlushMappedMemoryRanges(
    VkDevice                                    device,
    uint32_t                                    memoryRangeCount,
    const VkMappedMemoryRange*                  pMemoryRanges);
```

## Parameters

  * `device` is the logical device that owns the memory ranges.
  * `memoryRangeCount` is the length of the `pMemoryRanges` array.
  * `pMemoryRanges` is a pointer to an array of
    [VkMappedMemoryRange](VkMappedMemoryRange.md) structures describing the memory ranges to
    flush.

## Description

`vkFlushMappedMemoryRanges` guarantees that host writes to the memory
ranges described by `pMemoryRanges` are made available to the host
memory domain, such that they can be made available to the device memory
domain via [memory
domain operations](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) using the `VK_ACCESS_HOST_WRITE_BIT`
[access type](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-types).

The first [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes)
includes all host operations that happened-before it, as defined by the host
memory model.

**NOTE**
Some systems allow writes that do not directly integrate with the host
memory model; these have to be synchronized by the application manually.
One example of this is non-temporal store instructions on x86; to ensure
these happen-before submission, applications should call `_mm_sfence()`.

The second [synchronization scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-scopes) is
empty.

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes)
includes host writes to the specified memory ranges.

**NOTE**
When a host write to a memory location is made available in this way, each
whole aligned set of [`nonCoherentAtomSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-nonCoherentAtomSize) bytes that the memory location exists in will
also be made available as if they were written by the host.
For example, with a `nonCoherentAtomSize` of 128, if an application
writes to the first byte of a memory object via a host mapping, the first
128 bytes of the memory object will be made available by this command.
While the value of the following 127 bytes will be unchanged, this does
count as an access for the purpose of synchronization, so care must be taken
to avoid data races.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
empty.

Unmapping non-coherent memory does not implicitly flush the host mapped
memory, and host writes that have not been flushed may not ever be visible
to the device.
However, implementations must ensure that writes that have not been flushed
do not become visible to any other memory.

**NOTE**
The above guarantee avoids a potential memory corruption in scenarios where
host writes to a mapped memory object have not been flushed before the
memory is unmapped (or freed), and the virtual address range is subsequently
reused for a different mapping (or memory allocation).

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pMemoryRanges` must be a valid pointer to an array of `memoryRangeCount` valid [VkMappedMemoryRange](VkMappedMemoryRange.md) structures
*  `memoryRangeCount` must be greater than `0`

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, [VkMappedMemoryRange](VkMappedMemoryRange.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkFlushMappedMemoryRanges).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMappedMemoryRange](VkMappedMemoryRange.md), [VkResult](VkResult.md).

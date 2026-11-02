---
title: "vkMapMemory"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# vkMapMemory

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkMapMemory - Map a memory object into application address space

## C Specification

To retrieve a host virtual address pointer to a region of a mappable memory
object, call:

```c
VkResult vkMapMemory(
    VkDevice                                    device,
    VkDeviceMemory                              memory,
    VkDeviceSize                                offset,
    VkDeviceSize                                size,
    VkMemoryMapFlags                            flags,
    void**                                      ppData);
```

## Parameters

  * `device` is the logical device that owns the memory.
  * `memory` is the `VkDeviceMemory` object to be mapped.
  * `offset` is a zero-based byte offset from the beginning of the
    memory object.
  * `size` is the size of the memory range to map, or
    `VK_WHOLE_SIZE` to map from `offset` to the end of the
    allocation.
  * `flags` is a bitmask of `VkMemoryMapFlagBits` specifying
    additional parameters of the memory map operation.
  * `ppData` is a pointer to a `void`* variable in which a
    host-accessible pointer to the beginning of the mapped range is
    returned.
    The value of the returned pointer minus `offset` must be aligned to
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`minMemoryMapAlignment`.

## Description

After a successful call to `vkMapMemory` the memory object `memory`
is considered to be currently _host mapped_.

**NOTE**
It is an application error to call `vkMapMemory` on a memory object that
is already _host mapped_.

**NOTE**
`vkMapMemory` will fail if the implementation is unable to allocate an
appropriately sized contiguous virtual address range, e.g. due to virtual
address space fragmentation or platform limits.
In such cases, `vkMapMemory` must return
`VK_ERROR_MEMORY_MAP_FAILED`.
The application can improve the likelihood of success by reducing the size
of the mapped range and/or removing unneeded mappings using
`vkUnmapMemory`.

`vkMapMemory` does not check whether the device memory is currently in
use before returning the host-accessible pointer.
The application must guarantee that any previously submitted command that
writes to this range has completed before the host reads from or writes to
that range, and that any previously submitted command that reads from that
range has completed before the host writes to that region (see
[here](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-submission-host-writes) for details on fulfilling
such a guarantee).
If the device memory was allocated without the
`VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` set, these guarantees must be
made for an extended range: the application must round down the start of
the range to the nearest multiple of
[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`nonCoherentAtomSize`, and round the end
of the range up to the nearest multiple of
[VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`nonCoherentAtomSize`.

While a range of device memory is host mapped, the application is
responsible for synchronizing both device and host access to that memory
range.

**NOTE**
It is important for the application developer to become meticulously
familiar with all of the mechanisms described in the chapter on
[Synchronization and Cache Control](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization) as they are crucial
to maintaining memory access ordering.

Calling `vkMapMemory` is equivalent to calling [vkMapMemory2](vkMapMemory2.md) with
an empty `pNext` chain.

### Valid Usage
  * 
    `memory` must not be currently host mapped
  * 
    `offset` must be less than the size of `memory`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    greater than `0`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    less than or equal to the size of the `memory` minus `offset`
  * 
    `memory` must have been created with a memory type that reports
    `VK_MEMORY_PROPERTY_HOST_VISIBLE_BIT`
  * 
    `memory` must not have been allocated with multiple instances
  * 
    `VK_MEMORY_MAP_PLACED_BIT_EXT` must not be set in `flags`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `memory` must be a valid `VkDeviceMemory` handle
*  If `flags` is not `0`, `flags` must be a valid combination of `VkMemoryMapFlagBits` values
*  `ppData` must be a valid pointer to a pointer value
*  `memory` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `memory` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_MEMORY_MAP_FAILED`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkDeviceMemory`, `VkDeviceSize`, tlink:VkMemoryMapFlags

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkMapMemory).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkResult](VkResult.md), [vkMapMemory2](vkMapMemory2.md).

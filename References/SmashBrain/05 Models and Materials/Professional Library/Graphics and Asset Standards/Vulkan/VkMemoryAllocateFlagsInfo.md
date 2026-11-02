---
title: "VkMemoryAllocateFlagsInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkMemoryAllocateFlagsInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkMemoryAllocateFlagsInfo - Structure controlling how many instances of memory will be allocated

## C Specification

If the `pNext` chain of [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) includes a
`VkMemoryAllocateFlagsInfo` structure, then that structure includes
flags and a device mask controlling how many instances of the memory will be
allocated.

The `VkMemoryAllocateFlagsInfo` structure is defined as:

```c
typedef struct VkMemoryAllocateFlagsInfo {
    VkStructureType          sType;
    const void*              pNext;
    VkMemoryAllocateFlags    flags;
    uint32_t                 deviceMask;
} VkMemoryAllocateFlagsInfo;
```

```c
typedef VkMemoryAllocateFlagsInfo VkMemoryAllocateFlagsInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `flags` is a bitmask of [VkMemoryAllocateFlagBits](VkMemoryAllocateFlagBits.md) controlling
    the allocation.
  * `deviceMask` is a mask of physical devices in the logical device,
    indicating that memory must be allocated on each device in the mask, if
    `VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT` is set in `flags`.

## Description

If `VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT` is not set, the number of
instances allocated depends on whether
`VK_MEMORY_HEAP_MULTI_INSTANCE_BIT` is set in the memory heap.
If `VK_MEMORY_HEAP_MULTI_INSTANCE_BIT` is set, then memory is allocated
for every physical device in the logical device (as if `deviceMask` has
bits set for all device indices).
If `VK_MEMORY_HEAP_MULTI_INSTANCE_BIT` is not set, then a single
instance of memory is allocated (as if `deviceMask` is set to one).

On some implementations, allocations from a multi-instance heap may consume
memory on all physical devices even if the `deviceMask` excludes some
devices.
If [VkPhysicalDeviceGroupProperties](VkPhysicalDeviceGroupProperties.md)::`subsetAllocation` is
`VK_TRUE`, then memory is only consumed for the devices in the device
mask.

**NOTE**
In practice, most allocations on a multi-instance heap will be allocated
across all physical devices.
Unicast allocation support is an optional optimization for a minority of
allocations.

### Valid Usage
  * 
    If `VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT` is set, `deviceMask`
    must be a valid device mask
  * 
    If `VK_MEMORY_ALLOCATE_DEVICE_MASK_BIT` is set, `deviceMask`
    must not be zero
  * 
    If the allocation is performing a memory import operation, then
    `flags` must not contain
    `VK_MEMORY_ALLOCATE_ZERO_INITIALIZE_BIT_EXT`
  * 
    If the allocation uses protected memory, then `flags` must not
    contain `VK_MEMORY_ALLOCATE_ZERO_INITIALIZE_BIT_EXT`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_MEMORY_ALLOCATE_FLAGS_INFO`
*  If `flags` is not `0`, `flags` must be a valid combination of [VkMemoryAllocateFlagBits](VkMemoryAllocateFlagBits.md) values

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_KHR_device_group, reflink:VK_VERSION_1_1, tlink:VkMemoryAllocateFlags, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkMemoryAllocateFlagsInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkMemoryAllocateFlagBits](VkMemoryAllocateFlagBits.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkPhysicalDeviceGroupProperties](VkPhysicalDeviceGroupProperties.md), [VkStructureType](VkStructureType.md).

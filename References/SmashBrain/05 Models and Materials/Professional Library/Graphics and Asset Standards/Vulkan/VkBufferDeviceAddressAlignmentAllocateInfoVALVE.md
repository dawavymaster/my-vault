---
title: "VkBufferDeviceAddressAlignmentAllocateInfoVALVE"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkBufferDeviceAddressAlignmentAllocateInfoVALVE

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferDeviceAddressAlignmentAllocateInfoVALVE - Specify minimum buffer device address alignment

## C Specification

The `VkBufferDeviceAddressAlignmentAllocateInfoVALVE` structure is
defined as:

```c
typedef struct VkBufferDeviceAddressAlignmentAllocateInfoVALVE {
    VkStructureType    sType;
    void*              pNext;
    uint32_t           alignment;
} VkBufferDeviceAddressAlignmentAllocateInfoVALVE;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `alignment` is the minimum alignment that the implementation must
    allocate for any buffer device addresses.

## Description

If this struct is not present in a `pNext` chain, `alignment` is
assumed to be 0.
If `alignment` is 0, this alignment request is ignored.

### Valid Usage
  * 
    If `alignment` is not 0, it must be a power-of-two
  * 
    If `alignment` is not 0,
    [`bufferDeviceAddressAllocationAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-bufferDeviceAddressAllocationAlignment)
    must be enabled
  * 
    `alignment` must be less-than or equal-to
    [`maxBufferDeviceAddressAllocationAlignment`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxBufferDeviceAddressAllocationAlignment)

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_DEVICE_ADDRESS_ALIGNMENT_ALLOCATE_INFO_VALVE`

### Structure Chaining
Extends the structures::
  * [VkBufferCreateInfo](VkBufferCreateInfo.md)
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_VALVE_buffer_device_address_allocation_alignment, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferDeviceAddressAlignmentAllocateInfoVALVE).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md).

---
title: "VkDedicatedAllocationMemoryAllocateInfoNV"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc"
license: "CC-BY-4.0"
---

# VkDedicatedAllocationMemoryAllocateInfoNV

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/memory.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2021-2022 The Brenwill Workshop Ltd. Copyright (c) 2021 Google Inc. Copyright (c) 2018-2020 NVIDIA Corporation Copyright 2023 QNX Software Systems Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkDedicatedAllocationMemoryAllocateInfoNV - Specify a dedicated memory allocation resource

## C Specification

If the `pNext` chain includes a
`VkDedicatedAllocationMemoryAllocateInfoNV` structure, then that
structure includes a handle of the sole buffer or image resource that the
memory can be bound to.

The `VkDedicatedAllocationMemoryAllocateInfoNV` structure is defined as:

```c
typedef struct VkDedicatedAllocationMemoryAllocateInfoNV {
    VkStructureType    sType;
    const void*        pNext;
    VkImage            image;
    VkBuffer           buffer;
} VkDedicatedAllocationMemoryAllocateInfoNV;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `image` is dlink:VK_NULL_HANDLE or a handle of an image which this
    memory will be bound to.
  * `buffer` is dlink:VK_NULL_HANDLE or a handle of a buffer which this
    memory will be bound to.

## Description

### Valid Usage
  * 
    At least one of `image` and `buffer` must be
    dlink:VK_NULL_HANDLE
  * 
    If `image` is not dlink:VK_NULL_HANDLE, the image must have been
    created with
    [VkDedicatedAllocationImageCreateInfoNV](VkDedicatedAllocationImageCreateInfoNV.md)::`dedicatedAllocation`
    equal to `VK_TRUE`
  * 
    If `buffer` is not dlink:VK_NULL_HANDLE, the buffer must have been
    created with
    `VkDedicatedAllocationBufferCreateInfoNV`::`dedicatedAllocation`
    equal to `VK_TRUE`
  * 
    If `image` is not dlink:VK_NULL_HANDLE,
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`allocationSize` must equal the
    `VkMemoryRequirements`::`size` of the image
  * 
    If `buffer` is not dlink:VK_NULL_HANDLE,
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`allocationSize` must equal the
    `VkMemoryRequirements`::`size` of the buffer
  * 
    If `image` is not dlink:VK_NULL_HANDLE and
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) defines a memory import operation, the memory
    being imported must also be a dedicated image allocation and
    `image` must be identical to the image associated with the imported
    memory
  * 
    If `buffer` is not dlink:VK_NULL_HANDLE and
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) defines a memory import operation, the memory
    being imported must also be a dedicated buffer allocation and
    `buffer` must be identical to the buffer associated with the
    imported memory

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_DEDICATED_ALLOCATION_MEMORY_ALLOCATE_INFO_NV`
*  If `image` is not dlink:VK_NULL_HANDLE, `image` must be a valid `VkImage` handle
*  If `buffer` is not dlink:VK_NULL_HANDLE, `buffer` must be a valid `VkBuffer` handle
*  Both of `buffer`, and `image` that are valid handles of non-ignored parameters must have been created, allocated, or retrieved from the same `VkDevice`

### Structure Chaining
Extends the structure::
  * [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)

## See Also

reflink:VK_NV_dedicated_allocation, `VkBuffer`, `VkImage`, [VkStructureType](VkStructureType.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkDedicatedAllocationMemoryAllocateInfoNV).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkDedicatedAllocationImageCreateInfoNV](VkDedicatedAllocationImageCreateInfoNV.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkStructureType](VkStructureType.md).

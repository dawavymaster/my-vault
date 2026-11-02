---
title: "VkBindTensorMemoryInfoARM"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBindTensorMemoryInfoARM

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBindTensorMemoryInfoARM - Structure specifying how to bind a tensor to memory

## C Specification

The `VkBindTensorMemoryInfoARM` structure is defined as:

```c
typedef struct VkBindTensorMemoryInfoARM {
    VkStructureType    sType;
    const void*        pNext;
    VkTensorARM        tensor;
    VkDeviceMemory     memory;
    VkDeviceSize       memoryOffset;
} VkBindTensorMemoryInfoARM;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `tensor` is the tensor to be attached to memory.
  * `memory` is a `VkDeviceMemory` object describing the device
    memory to attach.
  * `memoryOffset` is the start offset of the region of `memory`
    which is to be bound to the tensor.
    The number of bytes returned in the
    `VkMemoryRequirements`::`size` member in `memory`, starting
    from `memoryOffset` bytes, will be bound to the specified tensor.

## Description

### Valid Usage
  * 
    `tensor` must not already be backed by a memory object
  * 
    `memoryOffset` must be less than the size of `memory`
  * 
    `memory` must have been allocated using one of the memory types
    allowed in the `memoryTypeBits` member of the
    `VkMemoryRequirements` structure returned from a call to
    `vkGetTensorMemoryRequirementsARM` with `tensor`
  * 
    `memoryOffset` must be an integer multiple of the `alignment`
    member of the `VkMemoryRequirements` structure returned from a call
    to `vkGetTensorMemoryRequirementsARM` with `tensor`
  * 
    The `size` member of the `VkMemoryRequirements` structure
    returned from a call to `vkGetTensorMemoryRequirementsARM` with
    `tensor` must be less than or equal to the size of `memory`
    minus `memoryOffset`
  * 
    If `tensor` requires a dedicated allocation (as reported by
    `vkGetTensorMemoryRequirementsARM` in
    [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md)::`requiresDedicatedAllocation`
    for `tensor`), `memory` must have been created with
    [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md)::`tensor` equal to
    `tensor`
  * 
    If the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) provided when `memory` was
    allocated included a [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md)
    structure in its `pNext` chain, and
    [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md)::`tensor` was not
    dlink:VK_NULL_HANDLE, then `tensor` must equal
    [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md)::`tensor`, and
    `memoryOffset` must be zero
  * 
    If the value of [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` used
    to allocate `memory` is not `0`, it must include at least one of
    the handles set in
    [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md)::`handleTypes` when
    `tensor` was created
  * 
    If `memory` was allocated by a memory import operation,
    that is not [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md) with a
    non-`NULL` `buffer` value,
    the external handle type of the imported memory must also have been set
    in [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md)::`handleTypes` when
    `tensor` was created
  * 
    If `memory` was allocated with the
    [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md) memory import operation
    with a non-`NULL` `buffer` value,
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    must also have been set in
    [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md)::`handleTypes` when
    `tensor` was created
  * 
    If `tensor` was created with the
    `VK_TENSOR_CREATE_PROTECTED_BIT_ARM` bit set, the tensor must be
    bound to a memory object allocated with a memory type that reports
    `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If `tensor` was created with the
    `VK_TENSOR_CREATE_PROTECTED_BIT_ARM` bit not set, the tensor must
    not be bound to a memory object allocated with a memory type that
    reports `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If `tensor` was created with the
    `VK_TENSOR_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_ARM` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` bit set
  * 
    If `tensor` was created with the
    `VK_TENSOR_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_ARM` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` bit set
  * 
    If `tensor` was created with the
    `VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` bit set
  * 
    If `tensor` was created with the
    `VK_TENSOR_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_ARM` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` bit set

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_TENSOR_MEMORY_INFO_ARM`
*  `pNext` must be `NULL`
*  `tensor` must be a valid `VkTensorARM` handle
*  `memory` must be a valid `VkDeviceMemory` handle
*  Both of `memory`, and `tensor` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `tensor` must be externally synchronized

## See Also

reflink:VK_ARM_tensors, `VkDeviceMemory`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), `VkTensorARM`, `vkBindTensorMemoryARM`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindTensorMemoryInfoARM).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkExternalMemoryTensorCreateInfoARM](VkExternalMemoryTensorCreateInfoARM.md), [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkMemoryDedicatedAllocateInfoTensorARM](VkMemoryDedicatedAllocateInfoTensorARM.md), [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md), [VkStructureType](VkStructureType.md).

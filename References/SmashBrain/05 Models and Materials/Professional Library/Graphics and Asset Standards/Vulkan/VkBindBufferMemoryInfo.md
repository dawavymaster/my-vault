---
title: "VkBindBufferMemoryInfo"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# VkBindBufferMemoryInfo

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

:refpage-alias-path:

## Name
VkBindBufferMemoryInfo - Structure specifying how to bind a buffer to memory

## C Specification

`VkBindBufferMemoryInfo` contains members corresponding to the
parameters of [vkBindBufferMemory](vkBindBufferMemory.md).

The `VkBindBufferMemoryInfo` structure is defined as:

```c
typedef struct VkBindBufferMemoryInfo {
    VkStructureType    sType;
    const void*        pNext;
    VkBuffer           buffer;
    VkDeviceMemory     memory;
    VkDeviceSize       memoryOffset;
} VkBindBufferMemoryInfo;
```

```c
typedef VkBindBufferMemoryInfo VkBindBufferMemoryInfoKHR;

```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `buffer` is the buffer to be attached to memory.
  * `memory` is a `VkDeviceMemory` object describing the device
    memory to attach.
  * `memoryOffset` is the start offset of the region of `memory`
    which is to be bound to the buffer.
    The number of bytes returned in the
    `VkMemoryRequirements`::`size` member in `memory`, starting
    from `memoryOffset` bytes, will be bound to the specified buffer.

## Description

### Valid Usage

  * 
    `buffer` must not have been bound to a memory object
  * 
    `buffer` must not have been created with any sparse memory binding
    flags
  * 
    `memoryOffset` must be less than the size of `memory`
  * 
    `memory` must have been allocated using one of the memory types
    allowed in the `memoryTypeBits` member of the
    `VkMemoryRequirements` structure returned from a call to
    `vkGetBufferMemoryRequirements` with `buffer`
  * 
    If `memory` was not allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set,
    `memoryOffset` must be an integer multiple of the `alignment`
    member of the `VkMemoryRequirements` structure returned from a call
    to `vkGetBufferMemoryRequirements` with `buffer`
  * 
    If `memory` was allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set,
    `memoryOffset` must be an integer multiple of the `alignment`
    member of the [VkTileMemoryRequirementsQCOM](VkTileMemoryRequirementsQCOM.md) structure returned from
    a call to `vkGetBufferMemoryRequirements` with `buffer`
  * 
    If `memory` was not allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set,
    the `size` member of the `VkMemoryRequirements` structure
    returned from a call to `vkGetBufferMemoryRequirements` with
    `buffer` must be less than or equal to the size of `memory`
    minus `memoryOffset`
  * 
    If `memory` was allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set, the `size`
    member of the [VkTileMemoryRequirementsQCOM](VkTileMemoryRequirementsQCOM.md) structure returned from
    a call to `vkGetBufferMemoryRequirements` with `buffer` must be
    less than or equal to the size of `memory` minus `memoryOffset`
  * 
    If `buffer` requires a dedicated allocation (as reported by
    `vkGetBufferMemoryRequirements2` in
    [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md)::`requiresDedicatedAllocation`
    for `buffer`), `memory` must have been allocated with
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`buffer` equal to `buffer`
  * 
    If the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) provided when `memory` was
    allocated included a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure in
    its `pNext` chain, and
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`buffer` was not
    dlink:VK_NULL_HANDLE, then `buffer` must equal
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`buffer`, and
    `memoryOffset` must be zero
  * 
    If the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) provided when `memory` was
    allocated included a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure in
    its `pNext` chain, [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image`
    must have been dlink:VK_NULL_HANDLE
  * 
    If `buffer` was created with the
    `VK_BUFFER_CREATE_PROTECTED_BIT` bit set, the buffer must be bound
    to a memory object allocated with a memory type that reports
    `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If `buffer` was created with the
    `VK_BUFFER_CREATE_PROTECTED_BIT` bit not set, the buffer must not
    be bound to a memory object allocated with a memory type that reports
    `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If `buffer` was created with
    `VkDedicatedAllocationBufferCreateInfoNV`::`dedicatedAllocation`
    equal to `VK_TRUE`, `memory` must have been allocated with
    [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md)::`buffer` equal to a
    buffer handle created with identical creation parameters to `buffer`
    and `memoryOffset` must be zero
  * 
    If
    the `VK_KHR_dedicated_allocation` extension is not enabled,
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
and
    `buffer` was not created with
    `VkDedicatedAllocationBufferCreateInfoNV`::`dedicatedAllocation`
    equal to `VK_TRUE`, `memory` must not have been allocated
    dedicated for a specific buffer or image
  * 
    If the value of [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` used
    to allocate `memory` is not `0`, it must include at least one of
    the handles set in
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md)::`handleTypes` when
    `buffer` was created
  * 
    If `memory` was allocated by a memory import operation,
    that is not [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md) with a
    non-`NULL` `buffer` value,
    the external handle type of the imported memory must also have been set
    in [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md)::`handleTypes` when
    `buffer` was created
  * 
    If `memory` was allocated with the
    [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md) memory import operation
    with a non-`NULL` `buffer` value,
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    must also have been set in
    [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md)::`handleTypes` when
    `buffer` was created
  * 
    If the
    [VkPhysicalDeviceBufferDeviceAddressFeatures](VkPhysicalDeviceBufferDeviceAddressFeatures.md)::`bufferDeviceAddress`
    feature is enabled and `buffer` was created with the
    `VK_BUFFER_USAGE_SHADER_DEVICE_ADDRESS_BIT` usage flag set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` bit set
  * 
    If the
    [VkPhysicalDeviceBufferDeviceAddressFeatures](VkPhysicalDeviceBufferDeviceAddressFeatures.md)::`bufferDeviceAddressCaptureReplay`
    feature is enabled and `buffer` was created with the
    `VK_BUFFER_CREATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` bit set
  * 
    If `buffer` was created with
    `VkBufferCollectionBufferCreateInfoFUCHSIA` chained to
    [VkBufferCreateInfo](VkBufferCreateInfo.md)::`pNext`, `memory` must be allocated
    with a `VkImportMemoryBufferCollectionFUCHSIA` chained to
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`pNext`
  * 
    If the `buffer` was created with the
    `VK_BUFFER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` bit set
  * 
    If the `buffer` was created with the
    `VK_BUFFER_CREATE_DESCRIPTOR_BUFFER_CAPTURE_REPLAY_BIT_EXT` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` bit set
  * 
    If the `buffer` was created with the
    `VK_BUFFER_USAGE_DESCRIPTOR_HEAP_BIT_EXT` or
    `VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT` bit set, `memory`
    must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` bit set
  * 
    If the `pNext` chain includes a
    [VkBindBufferMemoryDeviceGroupInfo](VkBindBufferMemoryDeviceGroupInfo.md) structure, all instances of
    `memory` specified by
    [VkBindBufferMemoryDeviceGroupInfo](VkBindBufferMemoryDeviceGroupInfo.md)::`pDeviceIndices` must have
    been allocated

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BIND_BUFFER_MEMORY_INFO`
*  Each `pNext` member of any structure (including this one) in the `pNext` chain must be either `NULL` or a pointer to a valid instance of [VkBindBufferMemoryDeviceGroupInfo](VkBindBufferMemoryDeviceGroupInfo.md) or `VkBindMemoryStatus`
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `buffer` must be a valid `VkBuffer` handle
*  `memory` must be a valid `VkDeviceMemory` handle
*  Both of `buffer`, and `memory` must have been created, allocated, or retrieved from the same `VkDevice`

### {externsynctitle}
* {externsyncprefix} `buffer` must be externally synchronized

## See Also

reflink:VK_KHR_bind_memory2, reflink:VK_VERSION_1_1, `VkBuffer`, `VkDeviceMemory`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkBindBufferMemory2](vkBindBufferMemory2.md), [vkBindBufferMemory2](vkBindBufferMemory2.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBindBufferMemoryInfo).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindBufferMemoryDeviceGroupInfo](VkBindBufferMemoryDeviceGroupInfo.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkExternalMemoryBufferCreateInfo](VkExternalMemoryBufferCreateInfo.md), [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md), [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md), [VkPhysicalDeviceBufferDeviceAddressFeatures](VkPhysicalDeviceBufferDeviceAddressFeatures.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkStructureType](VkStructureType.md), [VkTileMemoryRequirementsQCOM](VkTileMemoryRequirementsQCOM.md), [vkBindBufferMemory](vkBindBufferMemory.md), [vkBindBufferMemory2](vkBindBufferMemory2.md).

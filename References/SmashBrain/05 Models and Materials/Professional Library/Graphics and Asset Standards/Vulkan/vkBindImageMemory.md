---
title: "vkBindImageMemory"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkBindImageMemory

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkBindImageMemory - Bind device memory to an image object

## C Specification

To attach memory to a `VkImage` object created without the
`VK_IMAGE_CREATE_DISJOINT_BIT` set, call:

```c
VkResult vkBindImageMemory(
    VkDevice                                    device,
    VkImage                                     image,
    VkDeviceMemory                              memory,
    VkDeviceSize                                memoryOffset);
```

## Parameters

  * `device` is the logical device that owns the image and memory.
  * `image` is the image.
  * `memory` is the `VkDeviceMemory` object describing the device
    memory to attach.
  * `memoryOffset` is the start offset of the region of `memory`
    which is to be bound to the image.
    The number of bytes returned in the
    `VkMemoryRequirements`::`size` member in `memory`, starting
    from `memoryOffset` bytes, will be bound to the specified image.

## Description

`vkBindImageMemory` is equivalent to passing the same parameters through
[VkBindImageMemoryInfo](VkBindImageMemoryInfo.md) to [vkBindImageMemory2](vkBindImageMemory2.md).

### Valid Usage

  * 
    `image` must not have been bound to a memory object
  * 
    `image` must not have been created with any sparse memory binding
    flags
  * 
    `memoryOffset` must be less than the size of `memory`
  * 
    If `image` requires a dedicated allocation (as reported by
    `vkGetImageMemoryRequirements2` in
    [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md)::`requiresDedicatedAllocation`
    for `image`), `memory` must have been created with
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image` equal to `image`
  * 
    If
    the `dedicatedAllocationImageAliasing` feature is not enabled, and
    the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) provided when `memory` was allocated
    included a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure in its
    `pNext` chain, and [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image`
    was not dlink:VK_NULL_HANDLE, then `image` must equal
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image` and `memoryOffset`
    must be zero
  * 
    If the `dedicatedAllocationImageAliasing` feature is enabled, and the
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) provided when `memory` was allocated
    included a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure in its
    `pNext` chain, and [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image`
    was not dlink:VK_NULL_HANDLE, then `memoryOffset` must be zero, and
    `image` must be either equal to
    [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`image` or an image that was
    created using the same parameters in [VkImageCreateInfo](VkImageCreateInfo.md), with the
    exception that `extent` and `arrayLayers` may differ subject to
    the following restrictions: every dimension in the `extent`
    parameter of the image being bound must be less than or equal to the
    original image for which the allocation was created; and the
    `arrayLayers` parameter of the image being bound must be less than
    or equal to the original image for which the allocation was created
  * 
    If the [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md) provided when `memory` was
    allocated included a [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md) structure in
    its `pNext` chain, [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md)::`buffer`
    must have been dlink:VK_NULL_HANDLE
  * 
    If image was created with the `VK_IMAGE_CREATE_PROTECTED_BIT` bit
    set, the image must be bound to a memory object allocated with a memory
    type that reports `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If image was created with the `VK_IMAGE_CREATE_PROTECTED_BIT` bit
    not set, the image must not be bound to a memory object created with a
    memory type that reports `VK_MEMORY_PROPERTY_PROTECTED_BIT`
  * 
    If `image` was created with
    [VkDedicatedAllocationImageCreateInfoNV](VkDedicatedAllocationImageCreateInfoNV.md)::`dedicatedAllocation`
    equal to `VK_TRUE`, `memory` must have been created with
    [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md)::`image` equal to an
    image handle created with identical creation parameters to `image`
    and `memoryOffset` must be zero
  * 
    If
    the `VK_KHR_dedicated_allocation` extension is not enabled,
    [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md)::`apiVersion` is less than Vulkan
    1.1,
and
    `image` was not created with
    [VkDedicatedAllocationImageCreateInfoNV](VkDedicatedAllocationImageCreateInfoNV.md)::`dedicatedAllocation`
    equal to `VK_TRUE`, `memory` must not have been allocated
    dedicated for a specific buffer or image
  * 
    If the value of [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md)::`handleTypes` used
    to allocate `memory` is not `0`, it must include at least one of
    the handles set in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` when
    `image` was created
  * 
    If `memory` was created by a memory import operation,
    that is not [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md) with a
    non-`NULL` `buffer` value,
    the external handle type of the imported memory must also have been set
    in [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` when
    `image` was created
  * 
    If `memory` was created with the
    [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md) memory import operation
    with a non-`NULL` `buffer` value,
    `VK_EXTERNAL_MEMORY_HANDLE_TYPE_ANDROID_HARDWARE_BUFFER_BIT_ANDROID`
    must also have been set in
    [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md)::`handleTypes` when
    `image` was created
  * 
    If the `image` was created with the
    `VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_BIT` bit set
  * 
    If the `image` was created with the
    `VK_IMAGE_CREATE_DESCRIPTOR_HEAP_CAPTURE_REPLAY_BIT_EXT` bit set,
    `memory` must have been allocated with the
    `VK_MEMORY_ALLOCATE_DEVICE_ADDRESS_CAPTURE_REPLAY_BIT` bit set
  * 
    `image` must not have been created with the
    `VK_IMAGE_CREATE_DISJOINT_BIT` set
  * 
    `memory` must have been allocated using one of the memory types
    allowed in the `memoryTypeBits` member of the
    `VkMemoryRequirements` structure returned from a call to
    [vkGetImageMemoryRequirements](vkGetImageMemoryRequirements.md) with `image`
  * 
    If `memory` was not allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set,
    `memoryOffset` must be an integer multiple of the `alignment`
    member of the `VkMemoryRequirements` structure returned from a call
    to [vkGetImageMemoryRequirements](vkGetImageMemoryRequirements.md) with `image`
  * 
    If `memory` was allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set,
    `memoryOffset` must be an integer multiple of the `alignment`
    member of the [VkTileMemoryRequirementsQCOM](VkTileMemoryRequirementsQCOM.md) structure returned from
    a call to `vkGetImageMemoryRequirements2` with `image`
  * 
    If `memory` was not allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set,
    `size` member of the `VkMemoryRequirements` structure returned
    from a call to [vkGetImageMemoryRequirements](vkGetImageMemoryRequirements.md) with `image` must
    be less than or equal to the size of `memory` minus
    `memoryOffset`
  * 
    If `memory` was allocated from a memory heap with the
    `VK_MEMORY_HEAP_TILE_MEMORY_BIT_QCOM` property set, `size`
    member of the [VkTileMemoryRequirementsQCOM](VkTileMemoryRequirementsQCOM.md) structure returned from
    a call to `vkGetImageMemoryRequirements2` with `image` must be
    less than or equal to the size of `memory` minus `memoryOffset`
  * 
    If `image` was created with
    `VkBufferCollectionImageCreateInfoFUCHSIA` chained to
    [VkImageCreateInfo](VkImageCreateInfo.md)::`pNext`, `memory` must be allocated
    with a `VkImportMemoryBufferCollectionFUCHSIA` chained to
    [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md)::`pNext`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `image` must be a valid `VkImage` handle
*  `memory` must be a valid `VkDeviceMemory` handle
*  `image` must have been created, allocated, or retrieved from `device`
*  `memory` must have been created, allocated, or retrieved from `device`

### {externsynctitle}
* {externsyncprefix} `image` must be externally synchronized

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, `VkDevice`, `VkDeviceMemory`, `VkDeviceSize`, `VkImage`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkBindImageMemory).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkBindImageMemoryInfo](VkBindImageMemoryInfo.md), [VkDedicatedAllocationImageCreateInfoNV](VkDedicatedAllocationImageCreateInfoNV.md), [VkDedicatedAllocationMemoryAllocateInfoNV](VkDedicatedAllocationMemoryAllocateInfoNV.md), [VkExportMemoryAllocateInfo](VkExportMemoryAllocateInfo.md), [VkExternalMemoryImageCreateInfo](VkExternalMemoryImageCreateInfo.md), [VkImageCreateInfo](VkImageCreateInfo.md), [VkImportAndroidHardwareBufferInfoANDROID](VkImportAndroidHardwareBufferInfoANDROID.md), [VkMemoryAllocateInfo](VkMemoryAllocateInfo.md), [VkMemoryDedicatedAllocateInfo](VkMemoryDedicatedAllocateInfo.md), [VkMemoryDedicatedRequirements](VkMemoryDedicatedRequirements.md), [VkPhysicalDeviceProperties](VkPhysicalDeviceProperties.md), [VkResult](VkResult.md), [VkTileMemoryRequirementsQCOM](VkTileMemoryRequirementsQCOM.md), [vkBindImageMemory2](vkBindImageMemory2.md), [vkGetImageMemoryRequirements](vkGetImageMemoryRequirements.md).

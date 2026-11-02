---
title: "vkCreateBuffer"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc"
license: "CC-BY-4.0"
---

# vkCreateBuffer

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/resources.adoc). Copyright 2015-2026 The Khronos Group Inc. Copyright (c) 2020-2025 Huawei Technologies Co. Ltd. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
vkCreateBuffer - Create a new buffer object

## C Specification

To create buffers, call:

```c
VkResult vkCreateBuffer(
    VkDevice                                    device,
    const VkBufferCreateInfo*                   pCreateInfo,
    const VkAllocationCallbacks*                pAllocator,
    VkBuffer*                                   pBuffer);
```

## Parameters

  * `device` is the logical device that creates the buffer object.
  * `pCreateInfo` is a pointer to a [VkBufferCreateInfo](VkBufferCreateInfo.md) structure
    containing parameters affecting creation of the buffer.
  * `pAllocator` controls host memory allocation as described in the
    [Memory Allocation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#memory-allocation) chapter.
  * `pBuffer` is a pointer to a `VkBuffer` handle in which the
    resulting buffer object is returned.

## Description

Implementations may fail to create a buffer if the
[effective usage](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#resources-effective-buffer-usage) includes the
`VK_BUFFER_USAGE_2_DESCRIPTOR_HEAP_BIT_EXT` flag, and `size` is
greater than the maximum of
[`maxResourceHeapSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxResourceHeapSize) and
[`maxSamplerHeapSize`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#limits-maxSamplerHeapSize).
If this happens, `VK_ERROR_OUT_OF_DEVICE_MEMORY` will be returned.

**NOTE**
This is an issue identified with `VK_EXT_descriptor_heap`, which we
plan to tighten up for the KHR version.
Applications using `VK_EXT_descriptor_heap` may wish to avoid
suballocating heaps from the same buffer, instead creating one buffer per
heap, to avoid situations where this causes issues.

### Valid Usage
  * 
    `device` must support at least one queue family with one of the
    `VK_QUEUE_VIDEO_ENCODE_BIT_KHR`,
    `VK_QUEUE_VIDEO_DECODE_BIT_KHR`,
`VK_QUEUE_SPARSE_BINDING_BIT`,
    `VK_QUEUE_TRANSFER_BIT`, `VK_QUEUE_COMPUTE_BIT`, or
    `VK_QUEUE_GRAPHICS_BIT` capabilities
  * 
    If the `flags` member of `pCreateInfo` includes
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`,
    and the [`extendedSparseAddressSpace`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedSparseAddressSpace) feature is not enabled,
    creating this `VkBuffer` must not cause the total required sparse
    memory for all currently valid sparse resources on the device to exceed
    [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`sparseAddressSpaceSize`
  * 
    If the `flags` member of `pCreateInfo` includes
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT`, the
    [`extendedSparseAddressSpace`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedSparseAddressSpace) feature is enabled, and the
    `usage` member of `pCreateInfo` contains bits not in
    [VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV](VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV.md)::`extendedSparseBufferUsageFlags`,
    creating this `VkBuffer` must not cause the total required sparse
    memory for all currently valid sparse resources on the device, excluding
    `VkBuffer` created with `usage` member of `pCreateInfo`
    containing bits in
    [VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV](VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV.md)::`extendedSparseBufferUsageFlags`
    and `VkImage` created with `usage` member of `pCreateInfo`
    containing bits in
    [VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV](VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV.md)::`extendedSparseImageUsageFlags`,
    to exceed [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md)::`sparseAddressSpaceSize`
  * 
    If the `flags` member of `pCreateInfo` includes
    `VK_BUFFER_CREATE_SPARSE_BINDING_BIT` and the
    [`extendedSparseAddressSpace`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-extendedSparseAddressSpace) feature is enabled, creating this
    `VkBuffer` must not cause the total required sparse memory for all
    currently valid sparse resources on the device to exceed
    [VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV](VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV.md)::`extendedSparseAddressSpaceSize`

  * 
    If using the `VkBuffer` for an import operation from a
    `VkBufferCollectionFUCHSIA` where a
    `VkBufferCollectionBufferCreateInfoFUCHSIA` has been chained to
    `pNext`, `pCreateInfo` must match the
    [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md)::`createInfo` used when setting
    the constraints on the buffer collection with
    `vkSetBufferCollectionBufferConstraintsFUCHSIA`

### Valid Usage (Implicit)
*  `device` must be a valid `VkDevice` handle
*  `pCreateInfo` must be a valid pointer to a valid [VkBufferCreateInfo](VkBufferCreateInfo.md) structure
*  If `pAllocator` is not `NULL`, `pAllocator` must be a valid pointer to a valid [VkAllocationCallbacks](VkAllocationCallbacks.md) structure
*  `pBuffer` must be a valid pointer to a `VkBuffer` handle
*  The device must have been created with at least `1` queue

### Return Codes
Success::
* `VK_SUCCESS`
Failure::
* `VK_ERROR_INVALID_OPAQUE_CAPTURE_ADDRESS_KHR`
* `VK_ERROR_OUT_OF_DEVICE_MEMORY`
* `VK_ERROR_OUT_OF_HOST_MEMORY`
* `VK_ERROR_UNKNOWN`
* `VK_ERROR_VALIDATION_FAILED`

## See Also

reflink:VK_VERSION_1_0, [VkAllocationCallbacks](VkAllocationCallbacks.md), `VkBuffer`, [VkBufferCreateInfo](VkBufferCreateInfo.md), `VkDevice`

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#vkCreateBuffer).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkAllocationCallbacks](VkAllocationCallbacks.md), [VkBufferConstraintsInfoFUCHSIA](VkBufferConstraintsInfoFUCHSIA.md), [VkBufferCreateInfo](VkBufferCreateInfo.md), [VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV](VkPhysicalDeviceExtendedSparseAddressSpacePropertiesNV.md), [VkPhysicalDeviceLimits](VkPhysicalDeviceLimits.md), [VkResult](VkResult.md).

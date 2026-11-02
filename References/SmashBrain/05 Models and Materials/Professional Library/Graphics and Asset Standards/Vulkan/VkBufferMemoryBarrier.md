---
title: "VkBufferMemoryBarrier"
tags: ["graphics-reference", "vulkan", "comparative-engineering"]
date: "2026-10-24"
type: "licensed-reference"
review_status: "automated-conversion-not-individually-reviewed"
implementation_tested: false
source_url: "https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc"
license: "CC-BY-4.0"
---

# VkBufferMemoryBarrier

> **Applicability:** Comparative renderer/engine engineering. These native graphics APIs are NOT callable from ordinary Roblox Luau, Eclipse Animator or VFX Forge.

Source: [pinned upstream entry](https://github.com/KhronosGroup/Vulkan-Docs/blob/a8b088a3fae12c8575407ea90c7c09bd653db923/chapters/synchronization.adoc). Copyright 2015-2026 The Khronos Group Inc. Converted from generated reference source; generated declarations and validity are included. All documented Vulkan extensions were selected for documentation, not asserted as supported on any device.

Adapted for SmashBrain by Codex on 2026-10-24: markup conversion, local navigation, source scope filtering and an applicability notice were added. This is not endorsed by Khronos. Automated conversion; not individually reviewed or implemented. [License and conversion details](../LICENSES%20AND%20PROVENANCE.md).

## Name
VkBufferMemoryBarrier - Structure specifying a buffer memory barrier

## C Specification

The `VkBufferMemoryBarrier` structure is defined as:

WARNING: This functionality is superseded by VkBufferMemoryBarrier2. See Legacy Functionality for more information.

```c
typedef struct VkBufferMemoryBarrier {
    VkStructureType    sType;
    const void*        pNext;
    VkAccessFlags      srcAccessMask;
    VkAccessFlags      dstAccessMask;
    uint32_t           srcQueueFamilyIndex;
    uint32_t           dstQueueFamilyIndex;
    VkBuffer           buffer;
    VkDeviceSize       offset;
    VkDeviceSize       size;
} VkBufferMemoryBarrier;
```

## Members

  * `sType` is a [VkStructureType](VkStructureType.md) value identifying this structure.
  * `pNext` is `NULL` or a pointer to a structure extending this
    structure.
  * `srcAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [source access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).
  * `dstAccessMask` is a bitmask of `VkAccessFlagBits` specifying a
    [destination access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks).
  * `srcQueueFamilyIndex` is the source queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `dstQueueFamilyIndex` is the destination queue family for a
    [queue family ownership transfer](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers).
  * `buffer` is a handle to the buffer whose backing memory is affected
    by the barrier.
  * `offset` is an offset in bytes into the backing memory for
    `buffer`; this is relative to the base offset as bound to the buffer
    (see [vkBindBufferMemory](vkBindBufferMemory.md)).
  * `size` is a size in bytes of the affected area of backing memory for
    `buffer`, or `VK_WHOLE_SIZE` to use the range from `offset`
    to the end of the buffer.

## Description

The first [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to access to memory through the specified buffer range, via access
types in the [source access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks) specified
by
`srcAccessMask` and, if a [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md) is passed
in `pNext`, `srcAccessMask3`.
If the source access mask includes `VK_ACCESS_HOST_WRITE_BIT`, a
[memory domain
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) is performed where available memory in the host domain is also
made available to the device domain.

The second [access scope](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-access-scopes) is
limited to access to memory through the specified buffer range, via access
types in the [destination access mask](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-access-masks)
specified by
`dstAccessMask` and, if a [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md) is passed
in `pNext`, `dstAccessMask3`.
If the destination access mask includes `VK_ACCESS_HOST_WRITE_BIT` or
`VK_ACCESS_HOST_READ_BIT`, a
[memory domain
operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-dependencies-available-and-visible) is performed where available memory in the device domain is also
made available to the host domain.

**NOTE**
Host writes to device memory that was allocated without
`VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` have to be flushed with
[vkFlushMappedMemoryRanges](vkFlushMappedMemoryRanges.md) before they can be accessed safely on the
device.
Similarly, device writes to such memory have to be invalidated with
[vkInvalidateMappedMemoryRanges](vkInvalidateMappedMemoryRanges.md) before they can be accessed safely on
the host.

Memory allocated with `VK_MEMORY_PROPERTY_HOST_COHERENT_BIT` does not
need to have these additional operations performed.

If `srcQueueFamilyIndex` is not equal to `dstQueueFamilyIndex`, and
`srcQueueFamilyIndex` is equal to the current queue family, then the
memory barrier defines a [queue
family release operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-release) for the specified buffer range, and
if `dependencyFlags` did not include
`VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
the second synchronization scope of the calling command does not apply to
this operation.

If `dstQueueFamilyIndex` is not equal to `srcQueueFamilyIndex`, and
`dstQueueFamilyIndex` is equal to the current queue family, then the
memory barrier defines a [queue
family acquire operation](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#synchronization-queue-transfers-acquire) for the specified buffer range, and
if `dependencyFlags` did not include
`VK_DEPENDENCY_QUEUE_FAMILY_OWNERSHIP_TRANSFER_USE_ALL_STAGES_BIT_KHR`,
the first synchronization scope of the calling command does not apply to
this operation.

### Valid Usage

  * 
    `offset` must be less than the size of `buffer`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    greater than `0`
  * 
    If `size` is not equal to `VK_WHOLE_SIZE`, `size` must be
    less than or equal to the size of `buffer` minus `offset`
  * 
    If `buffer` is non-sparse then it must be bound completely and
    contiguously to a single `VkDeviceMemory` object
  * 
    If `buffer` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not equal, `srcQueueFamilyIndex` must
    be
    `VK_QUEUE_FAMILY_EXTERNAL`,
    `VK_QUEUE_FAMILY_FOREIGN_EXT`,
    or
    a valid queue family
  * 
    If `buffer` was created with a sharing mode of
    `VK_SHARING_MODE_EXCLUSIVE`, and `srcQueueFamilyIndex` and
    `dstQueueFamilyIndex` are not equal, `dstQueueFamilyIndex` must
    be
    `VK_QUEUE_FAMILY_EXTERNAL`,
    `VK_QUEUE_FAMILY_FOREIGN_EXT`,
    or
    a valid queue family

  * 
    {empty}
If
    the `VK_KHR_external_memory` extension is not enabled,
and
    the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
    the `VkInstance` is not greater than or equal to Version 1.1,
    `srcQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    {empty}
If
    the `VK_KHR_external_memory` extension is not enabled,
and
    the value of [VkApplicationInfo](VkApplicationInfo.md)::`apiVersion` used to create
    the `VkInstance` is not greater than or equal to Version 1.1,
    `dstQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    If the `VK_EXT_queue_family_foreign` extension is not enabled,
    `srcQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_FOREIGN_EXT`
  * 
    If the `VK_EXT_queue_family_foreign` extension is not enabled,
    `dstQueueFamilyIndex` must not be `VK_QUEUE_FAMILY_FOREIGN_EXT`
  * 
    If
    the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is not
    enabled, and
    `buffer` was created with a sharing mode of
    `VK_SHARING_MODE_CONCURRENT`, at least one of
    `srcQueueFamilyIndex` and `dstQueueFamilyIndex` must be
    `VK_QUEUE_FAMILY_IGNORED`
  * 
    If
    the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is not
    enabled, and
    `buffer` was created with a sharing mode of
    `VK_SHARING_MODE_CONCURRENT`, `srcQueueFamilyIndex` must be
    `VK_QUEUE_FAMILY_IGNORED`
    or `VK_QUEUE_FAMILY_EXTERNAL`
  * 
    If
    the [`synchronization2`](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#features-synchronization2) feature is not
    enabled, and
    `buffer` was created with a sharing mode of
    `VK_SHARING_MODE_CONCURRENT`, `dstQueueFamilyIndex` must be
    `VK_QUEUE_FAMILY_IGNORED`
    or `VK_QUEUE_FAMILY_EXTERNAL`

### Valid Usage (Implicit)
*  `sType` must be `VK_STRUCTURE_TYPE_BUFFER_MEMORY_BARRIER`
*  `pNext` must be `NULL` or a pointer to a valid instance of [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md)
*  The `sType` value of each structure in the `pNext` chain must be unique
*  `buffer` must be a valid `VkBuffer` handle

## See Also

reflink:VK_VERSION_1_0, tlink:VkAccessFlags, `VkBuffer`, `VkDeviceSize`, [VkStructureType](VkStructureType.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md), [vkCmdWaitEvents](vkCmdWaitEvents.md)

## Document Notes

For more information, see the [Vulkan Specification](https://registry.khronos.org/vulkan/specs/latest/html/vkspec.html#VkBufferMemoryBarrier).

This page is extracted from the Vulkan Specification. 
Fixes and changes should be made to the Specification, not directly.

<<<

Related: [Family index](INDEX.md), [Library guide](../INDEX.md), [VkApplicationInfo](VkApplicationInfo.md), [VkBufferMemoryBarrier2](VkBufferMemoryBarrier2.md), [VkExternalMemoryAcquireUnmodifiedEXT](VkExternalMemoryAcquireUnmodifiedEXT.md), [VkMemoryBarrierAccessFlags3KHR](VkMemoryBarrierAccessFlags3KHR.md), [VkStructureType](VkStructureType.md), [vkBindBufferMemory](vkBindBufferMemory.md), [vkCmdPipelineBarrier](vkCmdPipelineBarrier.md), [vkCmdWaitEvents](vkCmdWaitEvents.md), [vkFlushMappedMemoryRanges](vkFlushMappedMemoryRanges.md), [vkInvalidateMappedMemoryRanges](vkInvalidateMappedMemoryRanges.md).
